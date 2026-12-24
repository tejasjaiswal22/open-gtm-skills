# Hacker News keyword monitor

Every hour, searches Hacker News stories and comments for your keywords and posts new mentions to Slack. Use it for your brand, your competitors, or buying-intent phrases like "looking for a CRM".

**Nodes:** Schedule → Keywords (Code) → Search Hacker News (HTTP Request to the free Algolia HN API) → New mentions only (Code) → Slack incoming webhook

**Credentials:** none. The [HN Search API](https://hn.algolia.com/api) needs no key.

## Set up

1. Import `workflow.json`.
2. Edit the `keywords` list in **Keywords**. Keep `lookbackHours` a bit longer than the schedule.
3. Put your Slack webhook URL in **Send to Slack**.
4. Activate. Duplicate checking only remembers mentions in active runs.

## Ideas to extend

- Add Reddit or Bluesky as a second source.
- Score mentions for buying intent before alerting.
- Send a daily digest instead of hourly alerts.
