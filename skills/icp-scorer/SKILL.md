---
name: icp-scorer
description: Use when scoring a list of companies or accounts against an ideal customer profile (ICP). Builds a weighted, explainable rubric with the user, scores each row from the data given, tiers accounts A/B/C, and never guesses missing data.
---

# ICP scorer

Score accounts so the team works the best ones first, and so anyone can see *why* an account scored the way it did.

## Step 1: write the rubric with the user

Ask for the ICP in plain words, then turn it into 4 to 7 criteria. Each criterion gets a weight (weights add up to 100) and clear scoring bands.

Example rubric for a B2B SaaS tool sold to sales teams:

| Criterion | Weight | Full points | Half points | Zero |
| --- | --- | --- | --- | --- |
| Employee count | 20 | 50 to 500 | 20 to 49 or 501 to 1,000 | Other |
| Industry | 20 | B2B SaaS | B2B services | B2C, government |
| Sales team | 20 | 5+ SDR/AE roles visible | 1 to 4 | None found |
| Buying signal (last 90 days) | 25 | Funding, sales leader hire, new market | Hiring any GTM role | None |
| Tech stack fit | 15 | Uses a CRM we integrate with | Uses another CRM | Unknown |

Show the rubric and get a yes before scoring a big list.

## Step 2: score

For each row:

1. Score every criterion from the data in the row only.
2. If a field is missing, score it `unknown` (counts as 0) and add it to a **gaps** column. Never guess an employee count, an industry or a signal.
3. Signals older than 90 days count as no signal.
4. Total = sum of points (0 to 100).

## Step 3: tier

| Tier | Score | Meaning |
| --- | --- | --- |
| A | 70+ | Work now, personalised outreach |
| B | 45 to 69 | Light-touch sequence, watch for signals |
| C | Under 45 | Park, re-score next quarter |

If more than a third of rows have gaps in the same field, say so: that's an enrichment problem, not a scoring problem.

## Output

A CSV or table with these columns added to the input:

`icp_score, icp_tier, score_reason, gaps`

`score_reason` is one plain sentence naming the two biggest drivers, for example: "Strong fit on size and a Series A in October; no CRM data."

Then a short summary: count per tier, the top 10 accounts, and the most common gap.

## Rules

- The rubric is the user's. Suggest, don't impose.
- Same input, same score: no randomness, no vibes.
- Keep the scoring sheet so the team can re-run it when data changes.
- For big lists (1,000+ rows), write a small script (Python or a spreadsheet formula) from the rubric instead of scoring row by row in chat.

## Optional: spreadsheet formula

For a sheet with a points column per criterion in E:I, total in J:

```
=SUM(E2:I2)
=IF(J2>=70,"A",IF(J2>=45,"B","C"))
```
