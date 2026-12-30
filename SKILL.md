---
name: vet-social-media
description: "Social media skills for veterinarians and veterinary clinics: a monthly content calendar, posts with an owner consent, no-diagnosis, no-dosing and no-cure-claim check, and the Pet Risk Radar that turns FDA pet food recalls, NWS heat alerts for your area and the month's parasite risk into same-day posts with a checklist card. Business memory, drafts in Publora, never published without your yes."
license: MIT
---

# Veterinary Social Media Skills

A bundle of 3 skills for veterinarians and veterinary clinics: what to post and when, posts
written in your voice with the owner consent, no-diagnosis and claims check, a data card for the
picture, and drafts in Publora. One signature move: Pet Risk Radar.

## When to use this bundle

- **A month of posts, or first-time setup** -> `vet-content-planner`
- **One post, a caption, or checking a draft** -> `vet-post-writer`
- **Today's pet risk posts: an FDA pet food or animal drug recall, a heat or cold alert for the clinic's area, this month's parasite and seasonal risk** -> `vet-pet-risk-radar`

## Core pattern

1. **Memory first.** `./veterinary-memory/`: profile, voice, rules, facts, ideas,
   lessons, consent (`references/memory.md`).
2. **Facts from sources.** Every number comes from a fetched feed or from
   memory (`references/sources.md`, `lib/provenance.py`).
3. **The check, every time.** Owner consent, no-diagnosis and claims plus the common rules,
   shown with every fix (`references/compliance.md`, `references/precedence.md`).
4. **A draft, not a post.** Publora draft with the card attached; scheduling
   only after a yes to a read-back (`references/publishing.md`).

## Keys

API keys are optional and live in environment variables or `.env`. No skill here
asks for a key in the chat, repeats one or writes one into a file.

## Shared references

- `references/sources.md`, `references/calendar.md`, `references/post-ideas.md`, `references/seasonal-risks.json`
- `references/compliance.md`, `references/compliance-common.md`, `references/compliance-rules.json`
- `references/memory.md`, `references/publishing.md`, `references/images.md`, `references/autopilot.md`
- `references/voice-rules.md`, `references/precedence.md`, `references/untrusted-content.md`

## Voice rules

No em dashes. Specific numbers from the source beat adjectives. The owner's
own lines first. Full list: `references/voice-rules.md`.

Not legal advice; the owner is responsible for what they publish.
