---
name: lead-list-cleaner
description: Use when a lead or contact list (CSV, sheet export, scraped list) needs cleaning before enrichment or outreach. Normalises names and emails, derives company domains, flags missing, invalid, free and role emails, and marks duplicates for review, using the bundled Python script for big files.
---

# Lead list cleaner

Dirty lists waste enrichment credits and hurt deliverability. Clean first, enrich second, send third.

## When the list is small (under ~200 rows)

Clean it directly in chat with the rules below and return a table.

## When the list is big

Run the bundled script. It uses only the Python standard library.

```bash
python3 scripts/clean_leads.py leads.csv --out leads_clean.csv
```

It keeps every original column and adds:

| Column | Meaning |
| --- | --- |
| `domain` | Company domain from the website column, or from a work email |
| `email_status` | `valid_format`, `invalid_format` or `missing` (format only, not a deliverability check) |
| `is_free_email` | `yes` for gmail.com, outlook.com and other free providers |
| `is_role_email` | `yes` for info@, sales@, hello@ and similar shared inboxes |
| `duplicate_of` | Row number of the first copy, if this row is a duplicate |

It recognises common header names (Email, Work Email, First Name, Company Domain, Website and so on) from Apollo, Clay, LinkedIn and spreadsheet exports.

## Rules

1. **Never delete rows silently.** Mark duplicates and bad rows, then let the user decide.
2. **Format is not deliverability.** `valid_format` means the address looks right. Verify with an email verifier before sending to cold contacts.
3. **Role and free emails** are flagged, not removed. Role inboxes are fine for some small businesses; free emails are fine for some solo founders.
4. **Don't enrich here.** If domains or titles are missing, list the gaps and hand off to enrichment.
5. **Keep a copy** of the original file.

## Report back

After cleaning, give the counts the script prints (rows, duplicates, missing and invalid emails, free and role emails, missing domains) and one line on what to fix first.
