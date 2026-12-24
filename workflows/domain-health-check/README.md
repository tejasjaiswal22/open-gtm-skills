# Domain health check

A webhook that checks a sending domain's MX, SPF, DMARC and DKIM records and returns plain-English findings as JSON. Handy for a Slack slash command, an internal tool, or a lead magnet on your site.

**Nodes:** Webhook (GET) → Build lookups (Code) → DNS lookup (HTTP Request to Google DNS-over-HTTPS) → Explain results (Code) → Respond to Webhook

**Credentials:** none.

## Use

```bash
curl "<your-webhook-url>?domain=acme.io"
```

Example answer:

```json
{
  "domain": "acme.io",
  "failed": 0,
  "warnings": 2,
  "findings": [
    { "check": "MX", "status": "pass", "message": "1 MX record(s) found.", "fix": "" },
    { "check": "DMARC", "status": "warn", "message": "DMARC is p=none: reports only, spoofed mail still gets delivered.", "fix": "Move to p=quarantine once reports look clean." }
  ]
}
```

This workflow checks the top-level SPF record and two DKIM selectors. For nested SPF lookups and about 30 selectors, run [`skills/deliverability-doctor/scripts/doctor.py`](../../skills/deliverability-doctor/scripts/doctor.py).

## Ideas to extend

- Add a blocklist check.
- Add MTA-STS and BIMI checks.
- Post the result to Slack when a check fails.
