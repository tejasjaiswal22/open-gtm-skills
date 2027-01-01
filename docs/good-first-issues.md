# Starter issues

The 25 launch issues are now live on GitHub. **Pick one there, not here:** [good first issues](https://github.com/tejasjaiswal22/open-gtm-skills/labels/good%20first%20issue) and [help wanted](https://github.com/tejasjaiswal22/open-gtm-skills/labels/help%20wanted). Comment "I'll take this" on the issue to claim it (see [CONTRIBUTING.md](../CONTRIBUTING.md#claiming-an-issue)).

This file is the source `scripts/create_starter_issues.py` used to open them. Labelled `good first issue` ones are small enough for a first pull request.

## 1. New skill: linkedin-dm-writer
Labels: `good first issue`, `skill`

## What
A skill that writes LinkedIn connection notes and first DMs for B2B outreach.

## Why
LinkedIn is the second channel after email for most GTM teams, and connection notes have a tight character limit, so they need their own rules.

## Done when
- [ ] `skills/linkedin-dm-writer/SKILL.md` following `templates/SKILL_TEMPLATE.md`
- [ ] Rules for connection notes (short, one real reason to connect, no pitch) and for the first DM after accepting
- [ ] A checklist and two examples
- [ ] `python3 scripts/validate.py` passes

## Pointers
- Borrow the honesty and freshness rules from `skills/cold-email-writer`
- Keep pitch out of the connection note


## 2. New skill: cold-call-opener
Labels: `good first issue`, `skill`

## What
A skill that writes permission-based cold call openers and short answers to the five most common objections.

## Why
Many GTM teams mix calls into sequences, and a good opener is a reusable asset.

## Done when
- [ ] SKILL.md with an opener structure, objection table and checklist
- [ ] At least one worked example
- [ ] Validation passes

## Pointers
- Keep it respectful: no fake urgency or tricks


## 3. New skill: case-study-writer
Labels: `good first issue`, `skill`

## What
A skill that turns a customer win (notes, Slack thread, call transcript) into a one-page case study with a claims check.

## Why
Proof powers cold email. Most teams have wins but no write-ups.

## Done when
- [ ] Structure: customer, problem, what changed, result with numbers, quote
- [ ] Rule: every number must come from the input or be flagged
- [ ] Example and checklist
- [ ] Validation passes

## Pointers
- See the proof rules in `skills/cold-email-writer`


## 4. New skill: icp-from-closed-won
Labels: `help wanted`, `skill`

## What
A skill that reads a CSV export of closed-won deals and drafts an ICP: common firmographics, triggers and titles, with counts.

## Why
Most ICPs are guesses. Deriving one from real wins is more honest and feeds `icp-scorer`.

## Done when
- [ ] SKILL.md that explains how to group and count, and what sample sizes are too small to trust
- [ ] Output: a draft ICP plus a rubric in the `icp-scorer` format
- [ ] Example with a small made-up CSV

## Pointers
- Pair it with `skills/icp-scorer`


## 5. New skill: competitor-teardown
Labels: `good first issue`, `skill`

## What
A skill that compares 2 to 5 competitors from pasted website copy: positioning, ICP, pricing model, proof and gaps.

## Why
Useful for positioning, battlecards and outbound angles.

## Done when
- [ ] Table output plus three 'angles we can own'
- [ ] Rule: only claims found in the pasted copy
- [ ] Example and checklist

## Pointers
- Use the credit-saver approach: ask for pasted copy instead of browsing


## 6. New skill: objection-handler
Labels: `good first issue`, `skill`

## What
A skill that drafts short, honest replies to common outbound objections ('send me info', 'no budget', 'we use X').

## Why
Replies to objections are where many deals stall.

## Done when
- [ ] Objection table with a reply pattern for each
- [ ] Rule: never argue, never invent proof
- [ ] Checklist and example

## Pointers
- Can hand off from `skills/reply-triage`


## 7. Workflow: job-post signal monitor (Greenhouse, Lever, Ashby)
Labels: `help wanted`, `workflow`

## What
An n8n workflow that checks public job board APIs for a list of companies and alerts when a target role (for example 'SDR' or 'RevOps') appears.

## Why
Hiring is one of the strongest buying signals, and these job board APIs are public and free.

## Done when
- [ ] `workflows/job-post-signal-monitor/workflow.json` and README
- [ ] Config node with company board names and role keywords
- [ ] Dedupe so each post alerts once
- [ ] A test for the Code nodes in `tests/workflows.test.mjs`

## Pointers
- Greenhouse: `boards-api.greenhouse.io/v1/boards/<company>/jobs`
- Lever: `api.lever.co/v0/postings/<company>`
- Ashby: `api.ashbyhq.com/posting-api/job-board/<company>`
- Copy the dedupe pattern from `workflows/funding-signal-monitor`


## 8. funding-signal-monitor: read several RSS feeds
Labels: `good first issue`, `workflow`

## What
Let the funding monitor read a list of feeds instead of one.

## Why
One feed misses most rounds, especially outside the US.

## Done when
- [ ] Config holds a `feeds` array
- [ ] Posts from every feed are filtered and deduped together
- [ ] README lists 3 or more free funding feeds (check each link is live)
- [ ] Tests updated

## Pointers
- The RSS Read node runs once per input item, so Config can return one item per feed


## 9. funding-signal-monitor: also write signals to Google Sheets
Labels: `good first issue`, `workflow`

## What
Add an optional Google Sheets node that appends each signal (date, title, round, amount, link).

## Why
Teams want a running list, not just Slack pings.

## Done when
- [ ] Sheets node after the filter, with clear column names
- [ ] README explains connecting a Google account
- [ ] Credentials removed before export


## 10. hn-keyword-monitor: add Reddit as a source
Labels: `help wanted`, `workflow`

## What
Add Reddit search as a second source in the keyword monitor.

## Why
Buying-intent questions ('what CRM do you use?') show up on Reddit a lot.

## Done when
- [ ] Uses Reddit's official API with the user's own app credentials, set up in n8n
- [ ] README explains how to create the Reddit app
- [ ] Results merged into the same Slack digest and deduped

## Pointers
- Check Reddit's current API terms before building


## 11. speed-to-lead-router: create the contact in a CRM
Labels: `help wanted`, `workflow`

## What
Before alerting, create or update the lead in a CRM (HubSpot free CRM or Twenty, the open-source CRM).

## Why
Alerts without a CRM record get lost.

## Done when
- [ ] Optional CRM node after scoring
- [ ] README covers setup
- [ ] Credentials removed before export


## 12. New workflow: reply triage from Gmail
Labels: `help wanted`, `workflow`

## What
An n8n workflow that watches a Gmail label for replies, classifies them with the categories in `skills/reply-triage`, and labels them.

## Why
Turns the reply-triage skill into an always-on automation.

## Done when
- [ ] Gmail trigger, a classifier step (keyword rules first, optional LLM call), Gmail label step
- [ ] Unsubscribe replies are always caught
- [ ] README and tests for any Code nodes

## Pointers
- Start with keyword rules so it works with no paid API


## 13. deliverability-doctor: add an MTA-STS check
Labels: `good first issue`, `deliverability-doctor`

## What
Check whether a domain publishes an MTA-STS record (`_mta-sts.<domain>` TXT starting `v=STSv1`) and explain what it does.

## Why
MTA-STS protects mail in transit and is an easy win to report.

## Done when
- [ ] New `check_mta_sts` function, reported as info or warn (never fail)
- [ ] Tests in `tests/test_doctor.py` using `StaticResolver`
- [ ] Plain-English message and fix

## Pointers
- Follow the shape of `check_dmarc` in `skills/deliverability-doctor/scripts/doctor.py`


## 14. deliverability-doctor: add a BIMI check
Labels: `good first issue`, `deliverability-doctor`

## What
Check for a BIMI record (`default._bimi.<domain>` TXT starting `v=BIMI1`) and explain that it needs DMARC at quarantine or reject.

## Why
BIMI shows your logo in some inboxes, and people ask about it.

## Done when
- [ ] New check reported as info
- [ ] Warn if BIMI exists but DMARC is p=none
- [ ] Tests


## 15. deliverability-doctor: read the DKIM selector from a pasted email header
Labels: `good first issue`, `deliverability-doctor`

## What
Add `--header-file` so users can paste a raw email header; the script reads `s=` and `d=` from the DKIM-Signature line and checks that selector.

## Why
Finding the DKIM selector is the most common blocker for non-technical users.

## Done when
- [ ] Parses one or more DKIM-Signature headers
- [ ] Uses the found selectors first
- [ ] Tests with a sample header


## 16. deliverability-doctor: batch mode for many domains
Labels: `help wanted`, `deliverability-doctor`

## What
Add `--batch domains.txt --csv out.csv` to check many domains and write one row per domain with fail and warn counts.

## Why
Agencies check client domains in bulk.

## Done when
- [ ] Batch flag and CSV output
- [ ] Reuses one resolver cache
- [ ] Tests with `StaticResolver`


## 17. lead-list-cleaner: normalise company names
Labels: `good first issue`, `lead-list-cleaner`

## What
Add a `company_clean` column that strips legal suffixes (Inc, LLC, Ltd, Pvt Ltd, GmbH, SAS) and extra punctuation.

## Why
Company names are used in email first lines, and 'Acme Technologies Pvt. Ltd.' reads like a robot wrote it.

## Done when
- [ ] Function with a suffix list, applied when a company column exists
- [ ] Tests for at least 8 cases
- [ ] Doc updated in SKILL.md

## Pointers
- See `clean_rows` in `skills/lead-list-cleaner/scripts/clean_leads.py`


## 18. lead-list-cleaner: split full names into first and last
Labels: `good first issue`, `lead-list-cleaner`

## What
When the CSV has only a full name column, add `first_name_guess` and `last_name_guess` columns.

## Why
Most email tools need a first name.

## Done when
- [ ] Handles middle names and single names
- [ ] Leaves the original column alone
- [ ] Tests


## 19. lead-list-cleaner: normalise phone numbers
Labels: `help wanted`, `lead-list-cleaner`

## What
Add an optional `--default-country` flag and a `phone_clean` column in international format (+<country code><number>).

## Why
Dialers and CRMs reject messy phone numbers.

## Done when
- [ ] Standard library only
- [ ] Leaves unparseable numbers blank and flags them
- [ ] Tests


## 20. Glossary: add five missing terms
Labels: `good first issue`, `docs`

## What
Add five terms to `docs/glossary.md`, for example: champion, multi-threading, speed to lead, catch-all email, SAM/SOM.

## Why
The glossary is the easiest way to learn the field and the easiest first PR.

## Done when
- [ ] Same format as existing entries (meaning, example, common mistake)
- [ ] Alphabetical order kept

## Pointers
- One PR per person please, so more people can join in


## 21. Example: add a sample CSV and walkthrough for icp-scorer
Labels: `good first issue`, `docs`, `skill`

## What
Add `skills/icp-scorer/examples/accounts.csv` (made-up companies) and a short walkthrough of scoring it.

## Why
Examples help people trust and adopt a skill.

## Done when
- [ ] 15 to 30 made-up rows, clearly fictional
- [ ] Expected output table in a markdown file


## 22. Translate the README into Hindi
Labels: `good first issue`, `translation`

## What
Add `docs/translations/README.hi.md` and link it from the main README.

## Why
Many GTM learners in India read Hindi more comfortably.

## Done when
- [ ] Full translation of the README
- [ ] Links still work
- [ ] Tool names stay in English

## Pointers
- Other languages welcome too: open one issue per language


## 23. Translate the README into Spanish or Portuguese
Labels: `good first issue`, `translation`

## What
Add `docs/translations/README.es.md` or `README.pt-BR.md` and link it from the main README.

## Why
Large GTM communities work in Spanish and Portuguese.

## Done when
- [ ] Full translation
- [ ] Links still work


## 24. Add a plugin icon
Labels: `good first issue`, `docs`

## What
Design a simple square icon (PNG, 512 to 2048 px) at `.claude-plugin/icon.png` and set `icon` in `plugin.json`.

## Why
The plugin validator recommends an icon, and it helps the listing look finished.

## Done when
- [ ] Original artwork, no logos of other companies
- [ ] `claude plugin validate .` passes


## 25. New skill: sequence-reviewer
Labels: `good first issue`, `skill`

## What
A skill that reviews a full outbound sequence against the rules in cold-email-writer and follow-up-writer and returns fixes line by line.

## Why
Reviewing is faster than writing, and most teams already have sequences.

## Done when
- [ ] Scorecard output with one fix per problem
- [ ] Checklist and example

## Pointers
- Reuse checklists from `skills/cold-email-writer` and `skills/follow-up-writer`

