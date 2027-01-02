"""Autopilot trigger: the Pet Risk Radar without a human.

Three kinds of events (contract of autopilot/watch.py:
events(config, fixtures, today) -> list of {"id", "title", "template",
"fields", "data", "angle", "card"}):

- recall:   a pet food or animal drug item in the FDA Recalls RSS, published
            in the last RECALL_MAX_AGE_DAYS days (not after `today`). The post
            quotes the FDA title and summary exactly and links the notice.
- heat/cold: an NWS heat or cold alert whose zones include one of the
            clinic's `nws_zones`. One event per kind, zone and local day, so
            the three updates NWS issues for one advisory make one draft.
- parasite: the month's row of references/seasonal-risks.json for the
            clinic's `parasite_region`, on days 1..PARASITE_UNTIL_DAY.

With `fixtures`, every `fda-recalls*.xml` and the NWS fixture in that folder
are read instead of the network.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.feeds import fda_recalls, nws_alerts  # noqa: E402

RECALL_MAX_AGE_DAYS = 3
PARASITE_UNTIL_DAY = 7
NWS_FIXTURE = "nws-alerts-heat.json"
SEASONAL = ROOT / "references" / "seasonal-risks.json"
HEAT = {"heat advisory", "excessive heat warning", "excessive heat watch", "extreme heat warning",
        "extreme heat watch"}
COLD = {"extreme cold warning", "extreme cold watch", "cold weather advisory", "wind chill warning",
        "wind chill advisory", "wind chill watch", "hard freeze warning", "freeze warning"}
REGIONS = {"north": "cold-winter areas", "south": "mild-winter areas", "tropical": "our island climate"}


def _note(line: str) -> None:
    print(line)
    path = os.getenv("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")


def _pretty(iso: str) -> str:
    d = dt.date.fromisoformat(iso[:10])
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def _zones(profile: dict) -> list[str]:
    return [z.strip().upper() for z in re.split(r"[,\s]+", str(profile.get("nws_zones", ""))) if z.strip()]


def _full_sentences(text: str) -> str:
    """FDA cuts RSS summaries mid-word. Keep only complete sentences, so a
    quote never ends in 'an expirat'."""
    text = text.strip()
    if re.search(r"[.!?)\"”]$", text):
        return text
    cut = max(text.rfind(". "), text.rfind("! "), text.rfind("? "))
    return text[: cut + 1].strip() if cut > 0 else ""


def _company(title: str) -> str:
    m = re.match(r"(.+?)\s+(Issues|Recalls|Voluntarily|Expands|Announces|is Recalling|Initiat)", title)
    return m.group(1).strip().rstrip(",") if m else ""


# ------------------------------------------------------------------ recalls
def recall_items(fixtures: Path | None) -> list[dict]:
    if fixtures:
        items: list[dict] = []
        for f in sorted(Path(fixtures).glob("fda-recalls*.xml")):
            items += fda_recalls.parse(f.read_bytes())
    else:
        items = fda_recalls.parse(fda_recalls.fetch())
        problems = fda_recalls.check(items)
        if problems:
            raise RuntimeError("FDA recalls feed: " + "; ".join(problems))
    seen, out = set(), []
    for it in fda_recalls.filter_items(items, fda_recalls.PET, fda_recalls.EXCLUDE_PET):
        key = it["guid"] or it["link"]
        if key not in seen:
            seen.add(key)
            out.append(it)
    return out


def recall_events(items: list[dict], today: dt.date) -> list[dict]:
    events = []
    for it in items:
        try:
            day = dt.date.fromisoformat(it["date"])
        except ValueError:
            continue
        age = (today - day).days
        if age == RECALL_MAX_AGE_DAYS + 1:
            # It left the window today. If the daily limit held it back, it was
            # never drafted: say so in the job summary so a person posts it by hand.
            _note(f"Note: FDA recall \"{it['title'][:100]}\" ({it['date']}) is now older than "
                  f"{RECALL_MAX_AGE_DAYS} days and will not be drafted automatically. If it was not "
                  f"drafted yet (daily limit), post it by hand: {it['link']}")
            continue
        if not (0 <= age <= RECALL_MAX_AGE_DAYS):
            continue
        quote = _full_sentences(it["summary"])
        link = it["link"].replace("http://", "https://", 1)
        data = {"title": it["title"], "summary_quote": quote, "link": link, "date": it["date"],
                "company": _company(it["title"]), "source": fda_recalls.SOURCE}
        fields = {**data, "date_label": _pretty(it["date"]),
                  "quote_block": f"From the notice: \"{quote}\"\n\n" if quote else ""}
        events.append({
            "id": "fda-" + hashlib.sha1((it["guid"] or link).encode()).hexdigest()[:12],
            "title": f"FDA recall: {it['title'][:90]}",
            "template": "recall",
            "fields": fields,
            "data": data,
            "angle": ("A pet food or animal drug recall the FDA posted. Quote the company, product, lots and reason "
                      "exactly as the notice states them, link the notice, say what an owner should do (stop feeding, "
                      "check the lot on the notice, call the vet if the pet is sick). Name no other brand, do not widen "
                      "the recall, no diagnosis, no dosing."),
            "card": {"kind": "checklist", "title": "Pet food recall: check your bag",
                     "items": [it["title"][:120], "Check the lot on the FDA notice", "Stop feeding it until you know",
                               "Pet sick? Call your veterinarian"]},
        })
    return events


# ------------------------------------------------------------------ weather
def weather_events(raw: bytes, zones: list[str], today: dt.date) -> list[dict]:
    if not zones:
        return []
    events, seen = [], set()
    for a in nws_alerts.parse(raw):
        name = (a["event"] or "").lower()
        kind = "heat" if name in HEAT else "cold" if name in COLD else ""
        if not kind:
            continue
        hit = [z for z in zones if z in a["zones"]]
        if not hit or not a["onset"] or a["message_type"] == "Cancel":
            continue
        onset_day = dt.date.fromisoformat(a["onset"][:10])
        ends = a["ends"] or a["onset"]
        if not (onset_day <= today <= dt.date.fromisoformat(ends[:10])):
            continue
        eid = f"{kind}-{hit[0]}-{onset_day.isoformat()}"
        if eid in seen:
            continue
        seen.add(eid)
        end_t = dt.datetime.fromisoformat(ends)
        until = end_t.strftime("%I:%M %p").lstrip("0") + f" on {end_t.strftime('%b')} {end_t.day}"
        data = {"event": a["event"], "headline": a["headline"], "sender": a["sender"], "zone": hit[0],
                "onset": a["onset"], "ends": ends, "link": a["link"], "source": nws_alerts.SOURCE}
        fields = {**data, "until": until, "source_url": "https://www.weather.gov"}
        if kind == "heat":
            card = {"kind": "checklist", "title": f"{a['event']}: walking your dog today",
                    "items": ["Walk early or late", "Back of your hand on the pavement: too hot for you, too hot for paws",
                              "Never leave a pet in a parked car", "Shade and fresh water all day"]}
            angle = ("An NWS heat alert for the clinic's area today. Practical: walk times, the back-of-hand pavement "
                     "check, no pets in parked cars, water and shade, heat stress signs that mean call the vet now. "
                     "No temperatures or numbers not in the alert.")
        else:
            card = {"kind": "checklist", "title": f"{a['event']}: pets today",
                    "items": ["Bring pets inside", "Wipe paws after walks (ice melt)", "Short walks for short coats",
                              "Antifreeze spills: clean them up"]}
            angle = ("An NWS cold alert for the clinic's area. Practical: shorter walks, paws and ice melt, antifreeze, "
                     "pets indoors, signs of hypothermia that mean call the vet now. No numbers not in the alert.")
        events.append({"id": eid, "title": f"NWS {a['event']} for {hit[0]}", "template": kind,
                       "fields": fields, "data": data, "angle": angle, "card": card})
    return events


# ------------------------------------------------------------------ parasites
def parasite_events(profile: dict, today: dt.date, until_day: int = PARASITE_UNTIL_DAY) -> list[dict]:
    region = str(profile.get("parasite_region", "")).strip().lower()
    if region not in REGIONS or today.day > until_day:
        return []
    table = json.loads(SEASONAL.read_text(encoding="utf-8"))
    row = table["months"][str(today.month)]
    items = row[region]
    theme = row.get(f"theme_{region}", row["theme"])
    data = {"month": today.strftime("%B"), "region": region, "theme": theme, "items": items,
            "year_round": table["year_round"]}
    fields = {**data, "region_label": REGIONS[region], "item_lines": "\n".join(f"- {i}" for i in items)}
    return [{
        "id": f"parasite-{today.strftime('%Y-%m')}-{region}",
        "title": f"{data['month']} pet risks ({region})",
        "template": "parasite",
        "fields": fields,
        "data": data,
        "angle": ("This month's pet risks from the clinic's seasonal table. Remind, do not frighten; no prevalence "
                  "numbers; invite owners to ask which prevention plan fits their pet."),
        "card": {"kind": "checklist", "title": f"{data['month']}: {theme}", "items": items},
    }]


def local_today(profile: dict, today: str = "") -> dt.date:
    """The clinic's date, not the runner's. watch.py passes the UTC date unless
    --today overrides it; a UTC date equal to the runner's UTC today is
    replaced by the date in the profile's timezone."""
    utc_today = dt.datetime.now(dt.timezone.utc).date()
    if today and dt.date.fromisoformat(today) != utc_today:
        return dt.date.fromisoformat(today)
    tz = str(profile.get("timezone", "")).strip()
    if tz:
        try:
            from zoneinfo import ZoneInfo
            return dt.datetime.now(ZoneInfo(tz)).date()
        except Exception:  # unknown zone name or no tz database: fall back to UTC
            pass
    return dt.date.fromisoformat(today) if today else utc_today


_check_recall = None


def extra_check(event: dict, text: str) -> list[str]:
    """watch.py hook: a recall draft may name no company or brand the FDA
    notice does not name, and must link the notice."""
    global _check_recall
    if event.get("template") != "recall":
        return []
    if _check_recall is None:
        spec = importlib.util.spec_from_file_location("check_recall", ROOT / "scripts" / "check_recall.py")
        _check_recall = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_check_recall)
    data = event["data"]
    problems = [f"name not in the FDA notice: {n}" for n in
                _check_recall.unnamed(text, f"{data['title']} {data['summary_quote']}", event.get("profile", {}))]
    if data["link"] not in text:
        problems.append("the FDA notice link is missing")
    return problems


def events(config: dict, fixtures: Path | None = None, today: str = "") -> list[dict]:
    profile = config.get("profile", {})
    today_d = local_today(profile, today)
    out = recall_events(recall_items(fixtures), today_d)
    zones = _zones(profile)
    if zones:
        if fixtures:
            raw = (Path(fixtures) / NWS_FIXTURE).read_bytes()
        else:
            raw = nws_alerts.fetch(zone=",".join(zones))
            problems = nws_alerts.check_raw(raw)
            if problems:
                raise RuntimeError("NWS alerts: " + "; ".join(problems))
        out += weather_events(raw, zones, today_d)
    out += parasite_events(profile, today_d, int(config.get("parasite_until_day", PARASITE_UNTIL_DAY)))
    # Recalls come first in the list (they age out; the season post does not).
    for e in out:  # extra_check needs the clinic's own names (advice line, signature)
        e["profile"] = profile
    return out
