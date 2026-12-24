# Speed-to-lead router

Answers a form submission in milliseconds, scores the lead from 0 to 100, and sends hot leads to your sales channel straight away. Everyone else goes to a nurture channel. Replying to inbound leads fast is one of the cheapest ways to win more of them.

**Nodes:** Webhook → Score lead (Code) → Reply to form + Hot lead? (IF) → Alert sales / Add to nurture (HTTP Request to Slack webhooks)

**Credentials:** none.

## Scoring (edit in the "Score lead" node)

| Signal | Points |
| --- | --- |
| Work email (not gmail.com, outlook.com and so on) | 30 |
| Senior title (founder, VP, head, director...) | 30 |
| 20 to 1,000 employees (10 if bigger) | 25 |
| Wrote a real message (over 20 characters) | 15 |

60 or more is hot. Change `HOT_THRESHOLD` and the lists to fit your ICP.

## Set up

1. Import `workflow.json`.
2. Put your Slack webhook URLs in **Alert sales** and **Add to nurture**.
3. Point your form (Typeform, Tally, Webflow, your site) at the webhook's production URL. It expects JSON fields: `name`, `email`, `company`, `title`, `employees`, `message`.
4. Test:

```bash
curl -X POST "<your-webhook-url>" \
  -H "content-type: application/json" \
  -d '{"name":"Priya","email":"priya@acme.io","title":"Head of Sales","employees":"120","message":"We need help with outbound for our new market"}'
```

You should get `{"ok":true,"score":100,"route":"hot"}` and a Slack message.

## Ideas to extend

- Create the lead in your CRM (HubSpot, Twenty, Attio) before alerting.
- Enrich the company domain before scoring.
- Round-robin hot leads between reps.
