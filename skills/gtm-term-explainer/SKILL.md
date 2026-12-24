---
name: gtm-term-explainer
description: Use when someone asks what a go-to-market, sales, outbound, RevOps or email deliverability term means (ICP, CAC, signal, waterfall enrichment, SPF, DMARC and so on), or wants a term explained for a post, a doc or a new teammate. Explains it in plain words with an example and a common mistake.
---

# GTM term explainer

GTM engineering borrows words from sales, marketing, data and email infrastructure. This skill explains them simply, so a new SDR or a founder gets it on the first read.

Start from `docs/glossary.md` in this repo when the term is there, and keep answers consistent with it.

## Format

```
**<Term>** (<what the letters stand for, if any>)
In plain words: <one or two sentences a smart 16-year-old would follow>
Example: <a concrete GTM example with numbers or a named tool>
Why it matters: <one sentence>
Common mistake: <one sentence>
Related: <2 or 3 terms>
```

## Rules

- Plain words first, precise words second. No circular definitions ("lead scoring is scoring leads").
- Give a real example with numbers where you can. Label made-up numbers as examples.
- If people use the term in different ways (for example "MQL"), say so and give the most common meaning.
- For formulas (CAC, LTV, payback), show the formula and a worked example.
- If you're not sure a term is real or widely used, say so instead of inventing a definition.
- When explaining for a post, keep it to one line in the author's voice, for example: "ICP, the kind of company that gets the most value from what you sell".

## Add to the glossary

If a term is missing from `docs/glossary.md` and the user wants it saved, add it in the same format, in alphabetical order. That's a great first pull request.
