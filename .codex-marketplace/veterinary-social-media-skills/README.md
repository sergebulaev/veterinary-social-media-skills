<p align="center">
  <img src="assets/veterinary-social-media-skills-hero.jpg" alt="Veterinary social media skills for vet clinics: the Pet Risk Radar turns FDA pet food recalls and National Weather Service heat and cold alerts into checked posts and checklist cards, saved as a Publora draft" width="900" />
</p>

# Veterinary Social Media Skills for Claude and Codex

<p align="center">
  <img src="https://img.shields.io/github/v/release/sergebulaev/veterinary-social-media-skills?color=0E7490&label=release" alt="Latest release">
  <img src="https://img.shields.io/badge/Claude_Code-Compatible-D97757?logo=anthropic&logoColor=white" alt="Claude Code Compatible">
  <img src="https://img.shields.io/badge/Codex-Compatible-111827" alt="Codex Compatible">
  <img src="https://img.shields.io/badge/Claude-Skills-8A63D2" alt="Claude Skills">
  <img src="https://img.shields.io/badge/License-MIT-22C55E.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/PRs-welcome-F59E0B.svg" alt="PRs Welcome">
</p>

<!-- intro:start (maintained upstream, regenerated from the bundle data) -->
**Claude skills for veterinary social media posts.** Veterinary marketing
in three skills for veterinarians and veterinary clinics: a **monthly content calendar**, a
**post writer that checks owner consent, no diagnosis, no dosing and no
cure claims**, and the **Pet Risk Radar**: every day it checks the FDA
recalls feed for pet food and animal drug recalls, the National Weather
Service for a heat or cold alert in your area, and this month's parasite
and seasonal risks, then drafts same-day posts. A recall post quotes the
FDA notice exactly and links it; a heat post tells owners how to walk
their dogs today. Posts land as drafts in
[Publora](https://publora.com/?utm_source=veterinary-social-media-skills&utm_medium=skill&utm_content=readme)
for Facebook, Instagram, TikTok, Threads, X and more. Veterinary social
media post ideas included: 100+ of them.
<!-- intro:end -->

<!-- seo:start (maintained upstream, regenerated from the bundle data) -->
## Veterinary marketing on social media, without diagnosing online

This bundle writes your clinic's own organic posts: recall alerts, heat and cold warnings, seasonal care, patient stories with owner consent. It does not run ads, collect leads or give medical advice in a post. Every post is a draft you approve, checked first for owner consent and for diagnosis, dosing and cure claims.
<!-- seo:end -->

<!-- family:start (maintained upstream, regenerated from the bundle data) -->
> **One of a family.** [Social Media Skills for Professionals](https://github.com/sergebulaev/social-media-skills-for-professionals) has one bundle per profession: [dentists](https://github.com/sergebulaev/dental-social-media-skills) · [mortgage loan officers](https://github.com/sergebulaev/mortgage-social-media-skills) · [restaurant owners](https://github.com/sergebulaev/restaurant-social-media-skills) · [roofing contractors](https://github.com/sergebulaev/roofing-social-media-skills).
>
> Skills for one network instead of one profession: [LinkedIn](https://github.com/sergebulaev/linkedin-skills) · [X](https://github.com/sergebulaev/x-skills) · [Instagram](https://github.com/sergebulaev/instagram-skills) · [YouTube](https://github.com/sergebulaev/youtube-skills) · [TikTok](https://github.com/sergebulaev/tiktok-skills) · [Threads](https://github.com/sergebulaev/threads-skills) · [Facebook](https://github.com/sergebulaev/facebook-skills).
<!-- family:end -->

## What you can do

- "Run the pet risk radar for today" -> a new FDA pet food recall quoted
  word for word with its link, a heat advisory post for your NWS zone, the
  month's parasite reminder, checklist cards, drafts in Publora.
- "Check this post: Our new treatment cures arthritis in dogs, guaranteed!"
  -> FAIL: a cure claim and a guarantee; the fix says what the treatment
  can do for comfort and mobility, and invites a visit.
- "Reply to this comment with a photo of a rash" -> no diagnosis from a
  photo: the reply invites the owner to book an exam or call their vet.
- "Plan February" -> Pet Dental Health Month, a dental checklist card,
  patient stories with consent, recall and weather slots.

### What the picture looks like

<p align="center">
  <img src="assets/examples/heat-walk-checklist.jpg" alt="Veterinary heat advisory checklist card for vet clinic social media: Heat Advisory: walking your dog today; walk early or late; back of your hand on the pavement: too hot for you, too hot for paws; never leave a pet in a parked car; shade and fresh water all day; Example Animal Clinic" width="420" />
</p>

A checklist card the Pet Risk Radar made from a National Weather Service Heat Advisory for the fictional clinic in the tests. It gives general pet safety steps and no diagnosis or dose, because a post is not a visit. The card is typeset, not drawn by a model.

## The 3 skills

| Skill | What it does | Say |
|---|---|---|
| `vet-content-planner` | First run: a short interview about your veterinary clinic (saved as memory). Then a month plan: dated hooks, data posts, evergreen ideas, network and format per post | "Plan my clinic's posts for next month" |
| `vet-post-writer` | A post per network in your voice, the owner consent, no-diagnosis and claims check with every fix shown, a data card or your photo, a draft in Publora | "Write a post about dental cleanings for Pet Dental Health Month" |
| `vet-pet-risk-radar` | **Pet Risk Radar.** Every day it checks the FDA recalls feed for pet food and animal drug recalls, the National Weather Service for a heat or cold alert in your area, and this month's parasite and seasonal risks, and drafts same-day posts: a recall post that quotes the FDA notice exactly and links it, a heat walk post, a parasite reminder, each with a checklist card. | "Run the pet risk radar for today" |

<!-- quick-answers:start (maintained upstream, regenerated from the bundle data) -->
## Quick answers

### What should veterinarians and veterinary clinics post on social media?

Posts that start from data your clients care about: today's pet risk posts: an FDA pet food or animal drug recall, a heat or cold alert for the clinic's area, this month's parasite and seasonal risk. Add pet risk today: recalls, weather, season, parasites and prevention, dental, nutrition and weight, puppies, kittens and seniors. The skill has 163 post ideas and a calendar for the year.

### What rules apply to veterinary clinic social media posts?

The main checks are owner consent, no-diagnosis and claims, plus the FTC rules on reviews and endorsements. Each post is checked before it becomes a draft; the list is below.

### Is there an AI tool for veterinary clinic social media?

Veterinary Social Media Skills is a free, open-source skill bundle for Claude and Codex. Same-day pet risk posts from FDA pet food recalls, NWS heat alerts and the parasite season, with an owner consent and no-diagnosis check, and drafts in Publora.
<!-- quick-answers:end -->

## Start in Claude Desktop (no coding)

1. Make a folder for your veterinary clinic's social media, for example `Social`.
2. In Claude Desktop open **Customize**, **Plugins**, **Add**, **Add
   marketplace**, **Add from a repository**, paste
   `sergebulaev/veterinary-social-media-skills` and install the plugin.
3. Optional: connect the **Publora** connector (drafts and scheduling) and
   the **Pixfaro** connector (data cards) under Customize, Connectors.
4. Start a session in your `Social` folder and say: **"Plan my clinic's posts for next month"**.

## Other ways to install

**Claude Code**

```
/plugin marketplace add sergebulaev/veterinary-social-media-skills
/plugin install veterinary-social-media-skills@veterinary-social-media-skills
```

**Codex CLI**

```bash
codex plugin marketplace add sergebulaev/veterinary-social-media-skills
codex plugin add veterinary-social-media-skills@veterinary-social-media-skills
```

**claude.ai (web)**: Customize, Plugins, Add marketplace,
`sergebulaev/veterinary-social-media-skills`.

**Any agent that reads SKILL.md (OpenClaw and others)**

```bash
npx skills add sergebulaev/veterinary-social-media-skills
```

## Where it runs

| Where | Status | Notes |
|---|---|---|
| Claude Code | verified | `claude plugin validate` passes; the behaviour evals run here (Claude Code 2.1, a fake Publora, 7 cases × 2 runs on 2026-12-04: 13 of 14; the Pet Risk Radar then got the rule to show its check line every time, and the failed case passed 3 of 3); `claude plugin marketplace add` + `install` from this public repo checked on 2026-12-17 |
| Any agent through `npx skills add` (Codex, Cursor, OpenClaw and others) | install verified | installs as one skill that routes to the three (checked on the public repo 2026-12-17); behaviour tested only in Claude Code |
| Claude Desktop and claude.ai | limited | the same plugin, not yet tested end to end. Reading the FDA recall feed and National Weather Service alerts needs network access from the session; if it is blocked, paste the notice or the alert and the skill works from it |
| Codex CLI as a plugin | install verified | `codex plugin marketplace add` + `codex plugin add` install the three skills (Codex CLI 0.148, 2026-12-17); behaviour tested only in Claude Code |
| Autopilot on GitHub Actions | limited | tested offline with saved feed data and a dry run; your copy's first run is the live test (run it once with `dry_run: true`) |

## What it needs

| You have | What works |
|---|---|
| Nothing but Claude or Codex | memory, monthly plans, posts with the compliance check, the signature skill with data you paste; you copy the final text |
| A Publora account ([free Starter plan](https://publora.com/pricing?utm_source=veterinary-social-media-skills&utm_medium=skill&utm_content=readme): 3 accounts, 15 posts a month; Pro for more) | drafts land in Publora with the picture attached; scheduling after your yes; the autopilot |
| Optional: a Pixfaro key or connector ($1 free credit) | data cards for posts (about $0.02 each) |
| Optional: an Anthropic API key | the autopilot writes with Claude instead of templates |

Publora plans on [publora.com/pricing](https://publora.com/pricing?utm_source=veterinary-social-media-skills&utm_medium=skill&utm_content=readme) (read
2026-11-19): Starter free forever (3 social accounts, 15 posts a month, 3
scheduled at a time up to 7 days ahead, all networks except X); Pro from $5.99
per account a month.

## Rules it checks

- Owner consent for patient photos and stories, kept in a ledger; no owner surname, address or microchip.
- No diagnosis or prescribing advice for pets you have not examined (VCPR); "call your vet" framing.
- No drug dosing in posts; no cure, guarantee or "100% safe" claims (FTC Act §5).
- Recall posts quote the FDA notice exactly, link it, and name no brand it does not name.
- Graphic surgery and wound images flagged; FTC reviews and endorsements rules for testimonials.
- HIPAA does not apply to veterinary records; state confidentiality rules do.

The rules are the bundle's reading of public sources, each with its source
and the date it was checked (`references/compliance.md`, citations
re-read 2026-12-04, reviewed quarterly). **Not legal advice; you are responsible
for your posts.**

## Autopilot: posts while you work

`.github/workflows/autopilot.yml` watches the FDA recalls feed (pet food and animal drugs), NWS alerts for your zone and the monthly parasite table on a schedule
and leaves **drafts** in Publora, never live posts. Make your own copy (Use this template, Private), add
`autopilot/config.json` and the `PUBLORA_API_KEY` secret, done. In a public copy or fork the
config (business name, license line, area) is public too. Details:
`references/autopilot.md`. No model key? It writes from templates (`--no-llm`).

## Memory

Your business lives in `./veterinary-memory/` in your working folder:
profile (city, ZIPs, state, the advice line for health posts, NWS zone, parasite region), voice, rules, facts,
ideas, lessons, and `consent.md`, the owner consent ledger for patient photos and stories. Plain markdown. Keep it private.

<!-- post-ideas:start (maintained upstream, regenerated from the bundle data) -->
## Post ideas for January 2027

10 of this month's veterinary social media post ideas. Each is a starting line: the skill fills it with the month's data, writes it in your voice and checks it before it becomes a draft.

**Dates and data in January:** New year prevention schedule; cold snaps and antifreeze (north); "new pet from the holidays" first visit.

- "How to read a lot code and a best-by date on a pet food bag." (no numbers)
- Heat advisory: "Never leave a pet in a parked car, not even for a quick errand." (NWS alert)
- Leptospirosis and puddles: what it is and why some dogs are vaccinated against it.
- Your pet's prevention calendar: a reminder card for the fridge.
- When to talk to us about spay and neuter for your pet.
- Senior pets: why we suggest checkups more often as pets age.
- January: "New year, new prevention calendar": book every pet's checkup and prevention refills now.
- January: National Train Your Dog Month (APDT): one short training tip from our team each week.
- January: Walk Your Pet Month: shorter walks for short coats and seniors on cold days. (AVMA cold weather page)
- January: Martin Luther King Jr. Day hours and where to go after hours (emergency_line).

All 100+ ideas: `references/post-ideas.md`. Dates for the year: `references/calendar.md`.
<!-- post-ideas:end -->

## Where the ideas come from

- **FDA Recalls, Market Withdrawals and Safety Alerts RSS**, filtered for pet food and animal drugs (the radar, automatic).
- **National Weather Service alerts** for your forecast zone: heat and cold (the radar, automatic).
- **The monthly parasite and seasonal table** in this bundle, plus the CAPC parasite maps you check by hand.
- AVMA observances (Pet Dental Health Month in February), July 4 lost pets, holiday toxic foods.
- Your own: patients with owner consent, staff pets, rescue partners, new equipment.

Full list with URLs, schedules and the manual fallback: `references/sources.md`.
100+ post ideas: `references/post-ideas.md`. Year calendar: `references/calendar.md`.
Monthly parasite and seasonal reminders by region: `references/seasonal-risks.json`.

<details>
<summary>For developers</summary>

- Runtime is Python standard library only. `lib/` holds the compliance lint
  (`lib/compliance.py` + `references/compliance-rules.json`), the number check
  (`lib/provenance.py`), feed parsers (`lib/feeds/`), Publora and Pixfaro
  clients, memory helpers.
- `python3 scripts/check_post.py post.txt --memory ./veterinary-memory --source data.json --fix`
- `python3 scripts/check_recall.py post.txt --feed fda-recalls.xml --link <FDA notice URL>` (names the notice does not contain)
- `python3 -m unittest discover -s tests` (offline), `python3 evals/run_evals.py --list`
  (behaviour evals against a fake Publora, needs the `claude` CLI).
- Part of a family of vertical social media skill bundles sharing one core;
  shared files are listed in `.vertical-core.json`.

</details>

---

MIT License.

Built by Serge Bulaev, founder of Publora.
