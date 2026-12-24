---
name: deliverability-doctor
description: Use when someone asks why their cold emails land in spam, wants to check a sending domain, or is setting up a new outbound domain. Runs the bundled checker for MX, SPF (including the 10-lookup limit), DKIM and DMARC, then explains each problem and its fix in plain words.
---

# Deliverability doctor

Most "my emails go to spam" problems start with DNS. This skill checks the four records that matter and explains them without jargon.

## Run the check

```bash
python3 scripts/doctor.py yourdomain.com
python3 scripts/doctor.py yourdomain.com --selector s1   # if you know your DKIM selector
python3 scripts/doctor.py yourdomain.com --json          # for automations
```

The script uses only the Python standard library and looks records up over DNS-over-HTTPS. If the network blocks that, ask the user to paste the output of these commands and read them directly:

```bash
dig +short MX yourdomain.com
dig +short TXT yourdomain.com
dig +short TXT _dmarc.yourdomain.com
dig +short TXT google._domainkey.yourdomain.com
```

## What each record means (say it this simply)

| Record | Plain words | What good looks like |
| --- | --- | --- |
| **MX** | Where replies to your domain go | At least one MX record from your email provider |
| **SPF** | The list of servers allowed to send as you | One `v=spf1` record, ending in `~all` or `-all`, under 10 DNS lookups |
| **DKIM** | A signature that proves the email wasn't changed and really came from you | A key published for the selector your provider uses |
| **DMARC** | Your rule for what receivers do when SPF or DKIM fails, plus reports | `p=quarantine` or `p=reject` with a `rua=` report address. `p=none` is fine for the first few weeks |

## Explaining results

- Lead with failures, then warnings. Skip the passes unless asked.
- For each problem: what it is (one sentence), why it matters (one sentence), the exact fix.
- Name the provider-specific step when you know the provider (Google Workspace, Microsoft 365, SendGrid, and so on).
- Don't promise inbox placement. DNS is necessary, not sufficient: list quality, volume, warm-up and content matter too.

## Cold outbound checklist (beyond DNS)

- Send cold email from a separate domain (for example `getacme.com`), not your main domain.
- Warm new inboxes for 2 to 4 weeks and ramp volume slowly.
- Keep volume per inbox modest; spread across inboxes instead of blasting from one.
- Verify every address before sending; keep bounces under 2%.
- Plain text, few or no links, no tracking pixels on cold first touches.
- Make it easy to opt out, and honour it.

## Known limits

- DKIM can only be found if the selector is known. The script tries about 30 common selectors; pass `--selector` for others.
- The script checks setup, not reputation or blocklists. Those are good contribution ideas (see `docs/good-first-issues.md`).
