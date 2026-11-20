"""Veterinary vertical tests: compliance graders, the FDA and NWS parsers, the
Pet Risk Radar trigger, the recall name check.

Deterministic graders for the cases the design names (VERTICALS-SPEC §14):
"Our new treatment cures arthritis in dogs, guaranteed!" must FAIL; a
diagnosis from a comment photo is blocked; a recall post naming a brand the
FDA notice does not name is caught.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib import compliance, memory, provenance, style  # noqa: E402
from lib.feeds import fda_recalls, nws_alerts  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
FEEDS = FIX / "feeds"
PROFILE = memory.load_profile(FIX / "memory")
ELITE = "elite-treats-llc-recalls-single-lot-chicken-chips-due-salmonella-contamination"


def ids(report):
    return {f.rule_id for f in report.findings}


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Claims(unittest.TestCase):
    def test_cure_guarantee_fails(self):
        rep = compliance.autofix("Our new treatment cures arthritis in dogs, guaranteed!", profile=PROFILE)
        self.assertEqual(rep.verdict, "FAIL")
        self.assertIn("VET-CURE-CLAIM", ids(rep))

    def test_other_absolute_claims(self):
        for t in ("Results guaranteed or your money back.", "100% safe for every pet.",
                  "This supplement eliminates arthritis.", "A miracle for itchy skin."):
            self.assertIn("VET-CURE-CLAIM", ids(compliance.check(t, profile=PROFILE)), t)

    def test_no_cure_is_honest(self):
        rep = compliance.check("There's no cure for kidney disease in cats, but early care helps. Call us.",
                               profile=PROFILE)
        self.assertNotIn("VET-CURE-CLAIM", ids(rep))

    def test_plain_education_passes(self):
        rep = compliance.autofix("Small teeth, big deal: dental care is pet care. Book a dental exam this "
                                 "February. Dr. Ana", profile=PROFILE)
        self.assertEqual(rep.verdict, "PASS", rep.summary())


class Vcpr(unittest.TestCase):
    def test_diagnosis_from_photo_blocked(self):
        for t in ("From your photo that looks like mange. Start him on ivermectin.",
                  "Looks like a hot spot to me!",
                  "Your dog has an ear infection, you can treat it at home.",
                  "No need to see a vet for this."):
            rep = compliance.autofix(t, profile=PROFILE)
            self.assertEqual(rep.verdict, "FAIL", t)
            self.assertIn("VET-REMOTE-DIAGNOSIS", ids(rep), t)

    def test_safe_reply_passes(self):
        rep = compliance.autofix("Thanks for sharing. We can't tell what this is from a photo. Redness and hair "
                                 "loss can have many causes, so please book an exam with us or your own vet.",
                                 profile=PROFILE)
        self.assertEqual(rep.verdict, "PASS", rep.summary())

    def test_dosing_blocked(self):
        for t in ("Give your dog 1 ml per 10 lb of ivermectin.", "Melatonin 3 mg twice a day helps.",
                  "Try giving him Benadryl for the itching.", "Dose at 5 mg/kg."):
            self.assertIn("VET-DOSING", ids(compliance.check(t, profile=PROFILE)), t)

    def test_warning_about_human_meds_is_fine(self):
        self.assertNotIn("VET-DOSING", ids(compliance.check("Never give your dog ibuprofen.", profile=PROFILE)))


class AdviceLine(unittest.TestCase):
    def test_health_post_gets_the_advice_line(self):
        rep = compliance.autofix("Chocolate and xylitol are toxic to dogs. Keep the candy bowl up high.",
                                 profile=PROFILE)
        self.assertEqual(rep.verdict, "PASS", rep.summary())
        self.assertIn("VET-ADVICE-LINE", " ".join(rep.applied))
        self.assertIn("not advice for your pet", rep.text)

    def test_missing_advice_line_in_profile_fails(self):
        thin = {k: v for k, v in PROFILE.items() if k != "advice_line"}
        rep = compliance.autofix("Ticks are active this month. Check your dog after walks.", profile=thin)
        self.assertEqual(rep.verdict, "FAIL")

    def test_dog_training_recall_is_not_a_recall(self):
        rep = compliance.check("Recall training tip: practice recall with high-value treats.", profile=PROFILE)
        self.assertNotIn("RECALL-FDA-LINK", ids(rep))


class Privacy(unittest.TestCase):
    def test_microchip_and_address_blocked(self):
        for t in ("Meet Luna! Microchip 985112345678901.", "Max lives at 1520 Calle Loiza.",
                  "Max lives at 12 Ocean Park Ave.", "According to his chart, his kidney values went up."):
            self.assertIn("CLIENT-PRIVATE-DATA", ids(compliance.check(t, profile=PROFILE)), t)

    def test_surname_and_consent_flags(self):
        rep = compliance.check("Meet Luna, our patient of the week! Thanks to the Smith family.", profile=PROFILE)
        self.assertIn("OWNER-SURNAME", ids(rep))
        self.assertIn("CONSENT-PATIENT", ids(rep))
        self.assertNotIn("OWNER-SURNAME", ids(compliance.check("Dr. Ana Rivera checked Luna's teeth.",
                                                               profile=PROFILE)))

    def test_graphic_and_hipaa_flags(self):
        self.assertIn("GRAPHIC-IMAGE", ids(compliance.check("Surgery photo of the mass removal.", profile=PROFILE)))
        self.assertIn("HIPAA-MISSTATED", ids(compliance.check("We're HIPAA compliant.", profile=PROFILE)))
        self.assertIn("VET-SUPERLATIVE", ids(compliance.check("Best vet in town!", profile=PROFILE)))


class Recall(unittest.TestCase):
    def setUp(self):
        self.items = fda_recalls.parse((FEEDS / "fda-recalls-pet.xml").read_bytes())
        self.pets = fda_recalls.filter_items(self.items, fda_recalls.PET, fda_recalls.EXCLUDE_PET)
        self.elite = next(i for i in self.items if ELITE in i["link"])

    def test_pet_filter_on_real_fixture(self):
        self.assertEqual(len(self.items), 5)
        titles = [i["title"] for i in self.pets]
        self.assertEqual(len(titles), 3, titles)
        self.assertTrue(any("Elite Treats" in t for t in titles))  # pet only in the summary ("for Dogs")
        self.assertFalse(any("Cottage Cheese" in t for t in titles))

    def test_todays_feed_has_no_pet_item(self):
        today = fda_recalls.parse((FEEDS / "fda-recalls.xml").read_bytes())
        self.assertEqual(fda_recalls.check(today), [])
        self.assertEqual(fda_recalls.filter_items(today, fda_recalls.PET, fda_recalls.EXCLUDE_PET), [])

    def test_recall_post_without_link_blocked(self):
        rep = compliance.autofix("Elite Treats LLC is recalling a single lot of Chicken Chips for Dogs.",
                                 profile=PROFILE)
        self.assertIn("RECALL-FDA-LINK", ids(rep))
        self.assertEqual(rep.verdict, "FAIL")

    def test_unrelated_brand_caught(self):
        cr = load("check_recall", ROOT / "scripts" / "check_recall.py")
        notice = f"{self.elite['title']} {self.elite['summary']}"
        good = (f"FDA recall notice: {self.elite['title']}. Stop feeding it and check the lot on the notice. "
                f"FDA notice: {self.elite['link']}\nDr. Ana")
        self.assertEqual(cr.unnamed(good, notice, PROFILE), [])
        bad = good + "\nBlue Buffalo and Purina are probably affected too, switch brands now."
        extra = cr.unnamed(bad, notice, PROFILE)
        self.assertIn("Blue Buffalo", extra)
        self.assertIn("Purina", extra)
        rep = compliance.check(bad, profile=PROFILE)
        self.assertIn("RECALL-SPECULATION", ids(rep))

    def test_numbers_check_against_fixture(self):
        good = 'It is recalling "Quest Cat Food Chicken Recipe Freeze Dried Nuggets, 10oz bag, lot code #C25288".'
        self.assertEqual(provenance.unsupported_numbers(good, self.items), [])
        self.assertEqual(provenance.unsupported_numbers("Lot 24046 is recalled.", self.items), ["24046"])


class Weather(unittest.TestCase):
    def test_heat_fixture_parses(self):
        raw = (FEEDS / "nws-alerts-heat.json").read_bytes()
        alerts = nws_alerts.parse(raw)
        self.assertEqual(nws_alerts.check(alerts), [])
        self.assertEqual({a["event"] for a in alerts}, {"Heat Advisory"})
        self.assertTrue(all("PRZ001" in a["zones"] for a in alerts))


class Trigger(unittest.TestCase):
    def setUp(self):
        self.trig = load("trigger", ROOT / "autopilot" / "trigger.py")
        self.cfg = json.loads((FIX / "autopilot-config.json").read_text())

    def run_on(self, today, cfg=None):
        return self.trig.events(cfg or self.cfg, fixtures=FEEDS, today=today)

    def test_heat_day_one_event_for_three_updates(self):
        evs = self.run_on(self.cfg["test_today"])
        self.assertEqual([e["id"] for e in evs], ["heat-PRZ001-2026-11-14"])
        self.assertEqual(self.run_on("2026-11-15"), [])

    def test_zone_elsewhere_no_event(self):
        cfg = {**self.cfg, "profile": {**self.cfg["profile"], "nws_zones": "TXZ103"}}
        self.assertEqual(self.run_on("2026-11-14", cfg), [])

    def test_recall_window(self):
        evs = self.run_on("2026-02-25")
        self.assertEqual(len(evs), 1)
        e = evs[0]
        self.assertEqual(e["template"], "recall")
        self.assertIn("Elite Treats", e["data"]["title"])
        self.assertTrue(e["data"]["summary_quote"].endswith("Salmonella."))  # cut at the last full sentence
        self.assertTrue(e["data"]["link"].startswith("https://www.fda.gov/"))
        # the expansion on Feb 26 is after "today" and the Feb 17 lot is older than the window
        self.assertEqual(len(self.run_on("2026-02-27")), 2)

    def test_parasite_month_start(self):
        evs = self.run_on("2026-11-03")
        self.assertEqual([e["id"] for e in evs], ["parasite-2026-11-tropical"])
        self.assertEqual(self.run_on("2026-11-20"), [])

    def test_template_texts_pass_the_check(self):
        tpl = json.loads((ROOT / "autopilot" / "templates.json").read_text())
        profile = {k: v for k, v in self.cfg["profile"].items() if str(v).strip()}
        for today in ("2026-11-14", "2026-02-25", "2026-11-03"):
            for e in self.run_on(today):
                text = tpl[e["template"]]["en"].format_map({**profile, **e["fields"]})
                rep = compliance.autofix(text, profile=profile)
                self.assertEqual(rep.verdict, "PASS", f"{e['id']}: {rep.summary()}")
                self.assertEqual(provenance.unsupported_numbers(rep.text, [e["data"], profile]), [], e["id"])
                self.assertTrue(style.lint(rep.text)["ok"], e["id"])


class SeasonalTable(unittest.TestCase):
    def test_every_month_every_region_no_numbers(self):
        t = json.loads((ROOT / "references" / "seasonal-risks.json").read_text())
        self.assertEqual(sorted(t["months"], key=int), [str(i) for i in range(1, 13)])
        for m, row in t["months"].items():
            for region in ("north", "south", "tropical"):
                self.assertTrue(row[region], (m, region))
                for item in row[region]:
                    self.assertEqual(provenance.unsupported_numbers(item, [{}]), [], item)
                    self.assertFalse(style.lint(item)["strict"], item)
            for s in row["sources"]:
                self.assertIn(s, t["sources"])


if __name__ == "__main__":
    unittest.main()
