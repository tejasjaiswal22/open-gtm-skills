---
name: signal-based-outbound
description: Use when building outbound around buying signals (funding, hiring, leadership changes, launches, tech changes, intent). Finds or sorts signals, keeps only ones from the last 90 days, maps each to a reason to reach out, and drafts a signal-led first line and angle.
---

# Signal-based outbound

A signal is a public event that makes your offer more relevant *right now*. Outbound built on fresh signals beats static lists because it answers "why you, why now?".

## The freshness rule

**Only use signals from the last 90 days.** Founders and leaders get flooded with messages in the weeks after news breaks; anything older reads like a template or a scraped list. Always record the signal date.

## Signal types and what they usually mean

| Signal | Where to find it (free first) | What it often means | Angle |
| --- | --- | --- | --- |
| Funding round | Company blog, press release, news, Crunchbase news pages | Budget and pressure to grow | Help them hit the growth plan faster |
| Hiring GTM roles | Their careers page, LinkedIn jobs | Building or scaling a team | Make new hires productive sooner |
| New sales or marketing leader | LinkedIn, company announcements | New leaders change tools in the first 90 days | Quick win for their first quarter |
| Product launch | Product Hunt, changelog, blog | Need for awareness and pipeline | Get the launch in front of buyers |
| New market or office | Press, job posts in a new city | Need for local pipeline | Local list building, localised outreach |
| Tech stack change | Job posts that name tools, public integrations pages | Migration pain or new workflows | Help with the switch |
| Content or community activity | Their posts, podcasts, talks | A stated priority, in their words | Reference what they said |

Prefer the company's own pages over third-party data. If you can't confirm a signal on a live page, mark it `unconfirmed`.

## Workflow

1. **Collect**: the user pastes accounts plus any signal data (or names sources to check).
2. **Filter**: drop signals older than 90 days and anything unconfirmed if the user wants a strict list.
3. **Rank**: score signal strength 1 to 3 (3 = direct trigger for your offer, 1 = loose context). Combine with ICP fit if an ICP score exists.
4. **Map**: for each account, write one line on why the signal makes your offer timely.
5. **Draft**: one first line per account that names the signal plainly, plus the angle. Hand off to cold-email-writer for the full email.

## Output

| Account | Signal | Signal date | Source | Strength | Why now | First line |
| --- | --- | --- | --- | --- | --- | --- |

## Rules

- Never invent a signal or a date. Put `[NEED: source]` when unsure.
- Name the signal plainly. "Congrats on the round!" is lazy; "You raised a $6M seed in November to expand into the UK" shows you read it.
- Don't be creepy: use business signals, not personal life events.
- One signal per message. Stacking five facts reads like surveillance.

## Ideas to automate

See `workflows/funding-signal-monitor` in this repo for an n8n workflow that watches an RSS feed for funding news and keeps only the last 90 days.
