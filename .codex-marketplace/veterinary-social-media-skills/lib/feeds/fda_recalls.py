"""FDA Recalls, Market Withdrawals and Safety Alerts RSS (free).

One feed for human food, drugs, devices, cosmetics and animal products, so a
vertical filters by keyword: `filter_items(items, PET)` keeps pet food and
animal-drug recalls. Posts quote the company, product and reason exactly as
the FDA item states them and link the FDA page; never a brand the item does
not name.
"""
from __future__ import annotations

import re

from . import rss  # lib/feeds/rss.py (general core)

URL = "https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/recalls/rss.xml"
FIXTURE = "fda-recalls.xml"
SOURCE = "U.S. Food and Drug Administration, Recalls, Market Withdrawals and Safety Alerts"
PET = r"\b(pet|pets|dog|dogs|cat|cats|canine|feline|kibble|puppy|kitten|animal (food|feed|drug)|treats? for (dogs|cats)|veterinary|horses?|equine|rabbits?|hay cubes?|livestock|(horse|cattle|livestock|poultry) feed)\b"
EXCLUDE_PET = r"\b(hot ?dogs?|corn ?dogs?|dog ?fish|catfish|cat(?:alog|egory))\b"
DENTAL = r"\b(dental|tooth|teeth|denture|orthodontic|mouthwash|toothpaste|fluoride)\b"


def fetch() -> bytes:
    return rss.fetch(URL)


def parse(raw: bytes) -> list[dict]:
    return rss.parse(raw)


def filter_items(items: list[dict], pattern: str, exclude: str = "") -> list[dict]:
    out = []
    for it in items:
        hay = f"{it['title']} {it['summary']}"
        if re.search(pattern, hay, re.I) and not (exclude and re.search(exclude, it["title"], re.I)):
            out.append(it)
    return out


def check(items: list[dict]) -> list[str]:
    return rss.check(items)
