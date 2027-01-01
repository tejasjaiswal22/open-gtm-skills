# Open GTM Skills

**Free, open-source Claude skills and n8n workflows for GTM engineers.**

Copy-paste-ready playbooks for outbound, list building, scoring and email deliverability. Each one is a plain Markdown file or an n8n workflow you can import in a minute. Built in the open, by people who do this work every day.

[![CI](https://github.com/tejasjaiswal22/open-gtm-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/tejasjaiswal22/open-gtm-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## Why this exists

GTM engineering is new, and most of its playbooks sit inside paid courses, agency docs or one person's head. This repo puts them in the open:

- **Skills** teach Claude how to do one GTM job well, with rules and a checklist.
- **Workflows** are n8n automations you can import and run. No paid tools needed to start.
- **Scripts** are small, tested Python tools with no dependencies.
- **Free tools first.** Every skill prefers free sources and keeps paid credits low.

## What's inside

### Skills

| Skill | What it does |
| --- | --- |
| [cold-email-writer](skills/cold-email-writer/SKILL.md) | Picks an email shape that fits your material and writes a short, specific first touch |
| [follow-up-writer](skills/follow-up-writer/SKILL.md) | Follow-ups that add something new each time, with no breakup emails |
| [reply-triage](skills/reply-triage/SKILL.md) | Sorts replies (interested, not now, referral, unsubscribe...) and drafts next steps |
| [icp-scorer](skills/icp-scorer/SKILL.md) | Scores accounts against an ICP rubric you can explain, and tiers them A/B/C |
| [signal-based-outbound](skills/signal-based-outbound/SKILL.md) | Turns fresh buying signals (last 90 days) into a "why now" first line |
| [account-research-brief](skills/account-research-brief/SKILL.md) | A one-page brief before outreach or a call, with a source for every fact |
| [lead-list-cleaner](skills/lead-list-cleaner/SKILL.md) | Cleans a lead CSV: domains, bad emails, free and role emails, duplicates |
| [deliverability-doctor](skills/deliverability-doctor/SKILL.md) | Checks MX, SPF, DKIM and DMARC and explains every fix in plain words |
| [hiring-signal-finder](skills/hiring-signal-finder/SKILL.md) | Sorts companies by hiring signals from pasted careers pages |
| [hook-writer](skills/hook-writer/SKILL.md) | Ten hooks across proven patterns, scored for specificity and honesty |
| [linkedin-post-guardrails](skills/linkedin-post-guardrails/SKILL.md) | Rules and a checklist that make posts read human and keep claims true |
| [credit-saver](skills/credit-saver/SKILL.md) | Keeps enrichment credits and tokens low on research tasks |
| [gtm-term-explainer](skills/gtm-term-explainer/SKILL.md) | Explains GTM jargon in plain words, with the [glossary](docs/glossary.md) |

### n8n workflows

| Workflow | What it does |
| --- | --- |
| [funding-signal-monitor](workflows/funding-signal-monitor) | Watches a funding RSS feed, keeps fresh rounds, posts them to Slack |
| [speed-to-lead-router](workflows/speed-to-lead-router) | Scores form leads in milliseconds and alerts sales on hot ones |
| [domain-health-check](workflows/domain-health-check) | A webhook that checks a domain's email DNS and explains the results |
| [hn-keyword-monitor](workflows/hn-keyword-monitor) | Sends new Hacker News mentions of your keywords to Slack |

All four need no paid credentials: Slack alerts use a free incoming webhook.

### Scripts

```bash
# Check a sending domain
python3 skills/deliverability-doctor/scripts/doctor.py yourdomain.com

# Clean a lead list
python3 skills/lead-list-cleaner/scripts/clean_leads.py leads.csv
```

## Install the skills

**Claude Code (all skills at once, as a plugin):**

```bash
claude plugin marketplace add tejasjaiswal22/open-gtm-skills
claude plugin install open-gtm-skills@open-gtm-skills
```

**Claude Code (one skill):** copy a folder from `skills/` into `~/.claude/skills/` (for you) or `.claude/skills/` (for one project).

**Claude apps (claude.ai, desktop):** zip one skill folder and upload it in your Skills settings.

More detail, including n8n imports, in [docs/install.md](docs/install.md).

## Contribute

New here? Good. Most contributions are one Markdown file and take about 30 minutes.

1. Pick an issue labelled [`good first issue`](https://github.com/tejasjaiswal22/open-gtm-skills/labels/good%20first%20issue) and comment "I'll take this" to claim it, or add a skill you already use at work.
2. Read [CONTRIBUTING.md](CONTRIBUTING.md) (five minutes).
3. Open a pull request. Pull requests get a first review within 48 hours.

Questions or ideas? Start a thread in [Discussions](https://github.com/tejasjaiswal22/open-gtm-skills/discussions).

Everyone who gets a pull request merged is credited below.

## Contributors

<a href="https://github.com/tejasjaiswal22/open-gtm-skills/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=tejasjaiswal22/open-gtm-skills" alt="Contributors" />
</a>

## Maintainer

Started by [Tejas Jaiswal](https://github.com/tejasjaiswal22), GTM engineer and founder of [GTME India](https://gtmeindia.com).

## License

[MIT](LICENSE). Use it, fork it, sell services with it. A link back is appreciated.
