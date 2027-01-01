# Contributing

Thanks for helping. This repo grows one skill, one workflow and one fix at a time, and every merged pull request gets you credited in the README.

## Ways to help

| Contribution | Time | Where |
| --- | --- | --- |
| Fix a typo or a broken example | 5 min | Any file |
| Add a term to the glossary | 15 min | [`docs/glossary.md`](docs/glossary.md) |
| Add a new skill | 30 to 60 min | `skills/<your-skill>/SKILL.md` |
| Add an n8n workflow | 30 to 90 min | `workflows/<your-workflow>/` |
| Add a check to the deliverability doctor | 1 to 2 h | `skills/deliverability-doctor/scripts/doctor.py` |
| Translate the README | 30 min | `docs/translations/` |

Not sure where to start? Pick an issue labelled [`good first issue`](https://github.com/tejasjaiswal22/open-gtm-skills/labels/good%20first%20issue).

## Claiming an issue

1. Comment "I'll take this" on the issue. A maintainer assigns it to you within 24 hours.
2. Take one issue at a time. Once your pull request is merged, grab the next one.
3. If there's no pull request or update after 7 days, the issue goes back to the pool so someone else can pick it up. Just comment if you need more time.
4. Already assigned to someone? Pick another one, or ask in the issue if you can help.

Stuck? Ask in the issue or in [Discussions](https://github.com/tejasjaiswal22/open-gtm-skills/discussions). There are no silly questions here.

## Your first pull request, step by step

1. **Fork** the repo (button at the top right on GitHub).
2. **Clone** your fork and make a branch:
   ```bash
   git clone https://github.com/<you>/open-gtm-skills.git
   cd open-gtm-skills
   git checkout -b add-linkedin-dm-writer
   ```
3. **Make your change.** Copy `templates/SKILL_TEMPLATE.md` for a new skill.
4. **Run the checks** (Python 3.10+ and Node 20+, no installs needed):
   ```bash
   python3 scripts/validate.py
   python3 -m unittest discover -s tests
   node --test tests/*.test.mjs
   ```
5. **Commit, push and open a pull request.** Fill in the template. Small pull requests get merged fastest.

Never opened a pull request before? GitHub's [guide to contributing](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project) walks through it. You can also do small edits straight in the browser with the pencil icon.

## Adding a skill

A skill is a folder with a `SKILL.md` file:

```
skills/
  your-skill-name/
    SKILL.md          # required
    scripts/          # optional: small scripts the skill runs
    references/       # optional: longer docs the skill can read when needed
```

Rules (CI checks the first four):

1. The folder name and the frontmatter `name` match, in lowercase-with-hyphens.
2. The `description` starts with "Use when..." or "Use to..." and says *when* Claude should load it. Under 1024 characters.
3. `SKILL.md` stays under 500 lines. Put long material in `references/`.
4. No API keys, tokens or real webhook URLs.
5. **One job per skill.** "Writes LinkedIn DMs" is a skill. "Does all of LinkedIn" is five skills.
6. **Include a checklist** Claude runs before it calls the output ready, and at least one example.
7. **Honest by default.** Skills must tell Claude never to invent numbers, clients, quotes or signals, and to flag gaps.
8. **Free tools first.** Prefer free and public sources. If a paid tool is needed, say so and offer a free fallback.
9. **Your own words.** Don't paste someone else's paid course, template pack or copyrighted text. Link to it instead and write your own version.
10. **No employer secrets.** Don't contribute your company's internal playbooks, data or customer names unless you have permission.

## Adding an n8n workflow

```
workflows/
  your-workflow-name/
    workflow.json     # exported from n8n
    README.md         # what it does, setup steps, how to test
```

Before you export:

- Remove credentials from nodes (n8n exports credential names, not secrets, but remove them anyway so users connect their own).
- Replace real URLs, emails and IDs with clear placeholders such as `https://hooks.slack.com/services/REPLACE/ME/PLEASE`.
- Set the workflow to inactive and clear pinned test data.
- Add a sticky note that explains the workflow in three lines.
- Prefer nodes that need no paid accounts. Free Slack incoming webhooks are a good default for alerts.

If your workflow has Code nodes, add a test in `tests/workflows.test.mjs` (copy one of the existing tests).

## Style

- Plain words, short sentences. Write for a smart new SDR, not for an expert.
- British or American spelling are both fine; be consistent within a file.
- Use tables and checklists where they help someone scan.

## What we merge

Every merged pull request should be something a GTM engineer would actually use: a skill, a workflow, a fix, a test or a doc that helps. We don't merge filler (a single-word change made only to get a merge, or content generated in bulk without checking). If you used AI to help, that's fine; just test what you submit and make sure you understand it.

## Review

- First review within 48 hours, usually sooner.
- Expect small, friendly suggestions. We'd rather help you land it than close it.
- We squash-merge, so don't worry about tidy commit history.

## Code of conduct

Be kind and assume good intent. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
