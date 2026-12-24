---
name: hiring-signal-finder
description: Use to sort a list of companies by hiring signals, for example to find agencies or startups hiring GTM engineers, SDRs or juniors, or to time outreach to teams that are growing. Works from pasted careers pages and job posts, labels each company with a clear signal, and never guesses.
---

# Hiring signal finder

Hiring is one of the strongest public signals. A company hiring SDRs is investing in outbound; one hiring its first RevOps person is about to buy tools. Job seekers can use the same method to find teams that are actually hiring.

## Inputs (pasted text is best)

1. A list of companies (name, website).
2. For each company you want checked: careers page text or job post text.
3. Optional: what you're looking for (role keywords, seniority, location, remote).

## Labels

| Label | Rule |
| --- | --- |
| `hiring_target_role` | A live post matches the target role (for example "GTM engineer", "growth engineer", "RevOps") |
| `hiring_junior` | A live post is junior, intern or associate level in a relevant role |
| `hiring_other_gtm` | Hiring other sales, marketing or ops roles |
| `growing_no_post` | Clear growth (funding, new office, founder's "we're hiring" post) but no matching post found |
| `no_signal` | Checked, nothing relevant |
| `not_checked` | Default. No text was given for this company |

## Steps

1. Clean and dedupe the company list (match on domain).
2. For each company with pasted text: find role titles, seniority, location, post date. Keep only posts from the last 90 days or posts with no date that are still live.
3. Assign one label (the strongest that applies) and quote the role title as evidence.
4. Priority: high for `hiring_junior` or `hiring_target_role` (depending on the user's goal), medium for `hiring_other_gtm`, low for `growing_no_post`.
5. For job seekers: draft a short note to the founder or hiring manager that names the role and shows one piece of real work. For sellers: hand off to signal-based-outbound.

## Output

| Company | Domain | Label | Evidence (role title) | Post date | Location | Priority | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |

Plus counts per label and the top 10 to act on.

## Rules

- Never invent a job post, a date or a founder. Unknown means `not_checked`.
- Confirm a post is live on the company's own careers page or job board before acting on it. Search snippets and aggregator listings go stale.
- Don't browse unless the user asks; prefer pasted text (see credit-saver).
