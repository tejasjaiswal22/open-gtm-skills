---
name: reply-triage
description: Use when sorting replies to outbound emails or LinkedIn messages. Classifies each reply (interested, question, not now, wrong person, not interested, unsubscribe, out of office, bounce), pulls out dates and referrals, and drafts the next step for each.
---

# Reply triage

Turn a pile of replies into a clean list of next actions in one pass.

## Input

Paste replies as text, a CSV export, or one per block. Each reply ideally has: sender name, company, the reply text, and the date.

## Categories

| Category | Signs | Next step |
| --- | --- | --- |
| `interested` | Asks for a call, times, pricing, "tell me more" | Draft a reply that confirms and offers 2 concrete times (ask the user for them). |
| `question` | Asks something specific before deciding | Draft a direct answer. Flag anything you don't know with `[NEED: ...]`. |
| `not_now` | "Next quarter", "after our launch", "in March" | Extract the date. Suggest a reminder date and a note on what to bring then. |
| `referral` | "Talk to X", "Y owns this" | Extract the new person's name and title. Draft a short intro email that names who referred you. |
| `not_interested` | Clear no | Draft a one-line thank-you, or no reply. Mark do-not-contact for this campaign. |
| `unsubscribe` | "Remove me", "stop", "unsubscribe" | No sales reply. Mark do-not-contact everywhere, right away. |
| `out_of_office` | Auto-reply | Extract the return date and any alternative contact. Pause the sequence until then. |
| `bounce` | Delivery failure | Mark the address invalid. Flag the domain if many bounce. |
| `unclear` | Can't tell | Leave for a human. Never guess. |

## Rules

- **Read the whole reply**, not just the first line. "Not now, but talk to Sam" is a `referral`.
- **Unsubscribe beats everything.** If a reply asks to stop in any words, it's `unsubscribe`, even if it's polite or also asks a question.
- **Never invent dates.** Only extract a date the reply states or clearly implies ("next quarter" from a reply dated in February means April; show your working).
- **Drafts are drafts.** Never send anything. The user reviews every reply.
- **Keep the user's tone.** Match the casing and length of their original outreach.

## Output

A table, then drafts:

| # | Sender | Company | Category | Key detail | Next step | Remind on |
| --- | --- | --- | --- | --- | --- | --- |

Then, for each reply that needs one, a short draft under a heading with the sender's name.

End with a summary line: counts per category, and how many need the user today.
