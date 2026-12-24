# Funding signal monitor

Every 6 hours, reads a funding news RSS feed, keeps posts from the last 90 days that match your keywords, skips any it already sent, and posts each one to Slack with the round and amount pulled out.

**Nodes:** Schedule → Config (Code) → RSS Read → Filter (Code) → Slack incoming webhook (HTTP Request)

**Credentials:** none. Slack uses an [incoming webhook URL](https://api.slack.com/messaging/webhooks).

## Set up

1. In n8n: **Workflows → Import from file** → `workflow.json`.
2. Open **Config** and set `feedUrl`, `keywords` and, if you want, `mustAlsoMention` (for example `["fintech", "payments"]` to keep only your industry).
3. Open **Send to Slack** and replace the placeholder URL with your webhook URL.
4. Click **Execute workflow** once to test, then **Activate**.

Duplicate checking uses n8n's workflow static data, which is saved only in active (production) runs. Manual test runs may resend posts.

## Ideas to extend (good first PRs)

- Read several feeds (add more RSS Read nodes, or loop over a list in Config).
- Write each signal to a Google Sheet as well as Slack.
- Score each company against your ICP with the icp-scorer rules.
