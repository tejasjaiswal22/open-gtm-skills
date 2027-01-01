# Maintainer playbook

How to run this repo so contributors come back. Written for the maintainers.

## Before going public

- [x] Create the repo on GitHub (public, no template), push `main`.
- [ ] Settings: turn on **Issues** and **Discussions**. Turn off **Wiki** and **Projects** if unused.
- [ ] Add topics: `gtm`, `claude-skills`, `n8n`, `outbound`, `cold-email`, `sales-automation`, `revops`, `deliverability`, `claude-code`, `gtm-engineering`.
- [ ] Branch protection on `main`: require the CI check on pull requests (admins can still push fixes).
- [x] Run `python3 scripts/create_starter_issues.py --repo OWNER/open-gtm-skills --yes` to create labels and starter issues.
- [ ] Pin 3 starter issues and one Discussion called "Introduce yourself".
- [ ] Add a social preview image (Settings > General).

## Claiming and assigning

- When someone comments "I'll take this", assign the issue to them the same day.
- One open issue per person. If there's no pull request or update after 7 days, ask once, then unassign and put it back.
- Keep at least 10 unassigned `good first issue` issues open at all times.

## Every day

- **First reply within 24 hours** on every issue and pull request. Speed is the main reason people come back.
- Merge within 48 hours when CI is green and the content is useful. Fix small things yourself in a follow-up commit instead of asking for a fourth round of changes.
- Thank people by name, and tag them in your weekly post.

## Every week

- Open 3 to 5 new starter issues, so there's always something to pick up.
- Post one contributor's skill or workflow as a teardown.
- Run `python3 scripts/count_contributors.py --repo OWNER/open-gtm-skills` and track the number.

## Quality bar

Real contributions only. Every merged pull request should be a skill, workflow, fix, test or doc that a GTM engineer would actually use. Don't ask friends for typo PRs to pad numbers: reviewers of any program that counts contributors will look at what was merged.

## Saying no kindly

If a contribution doesn't fit (a sales pitch for a paid tool, copied content, a skill that does five jobs), thank them, explain why in one or two sentences, and suggest what would fit.
