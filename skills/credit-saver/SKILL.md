---
name: credit-saver
description: Use on research, list-building, enrichment or scraping tasks to keep paid credits and tokens low. Plans first, picks free and cheap sources before paid ones, hands heavy browsing to the user as copy-paste steps, and batches work.
---

# Credit saver

GTM work burns credits fast: enrichment lookups, scrapers, browser automation, long model contexts. Get the result with the fewest of them.

## Before starting

1. State the plan in three lines: what you'll do, what the user does by hand, what the output is.
2. Ask only questions that change the output. One round, then work.
3. If the user can paste the data (a list, a careers page, a profile), ask for the paste instead of browsing or scraping.

## Order of sources (cheapest first)

1. Data the user already has (CRM export, past lists, a pasted page).
2. Free public sources: the company's own site, careers pages, RSS feeds, public APIs that need no key (for example the Hacker News Algolia API).
3. Free tiers of tools.
4. Paid enrichment, only for rows that passed earlier filters (score first, enrich the top tier only).

## Hand heavy steps to the user

- Scrolling long directories, opening dozens of profiles or careers pages, screenshots, browser automation.
- Ask for copy and paste, then clean, dedupe and score everything in one pass.

## Keep it cheap

- Use standard web search; switch to deeper search only if results are thin.
- Cap searches at 3 to 5 per task unless the user asks for more.
- Don't spawn sub-agents unless the user asks.
- Don't re-read or rebuild a file that hasn't changed; edit it.
- Build the final sheet or document once, at the end.
- Filter before you enrich: never pay to enrich a row you'll throw away.
- Short replies, no recaps.

## Check in

Before any step that will clearly cost a lot (many lookups, a big scrape, a long browse), say so in one line and offer the manual option first.
