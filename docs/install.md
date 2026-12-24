# Install and use

## Skills in Claude Code

**Everything at once (plugin):**

```bash
claude plugin marketplace add tejasjaiswal22/open-gtm-skills
claude plugin install open-gtm-skills@open-gtm-skills
```

Skills then load automatically when your request matches their description. You can also call one by name, for example `/open-gtm-skills:cold-email-writer`.

Update later with `claude plugin marketplace update open-gtm-skills`.

**One skill:** copy its folder.

```bash
git clone https://github.com/tejasjaiswal22/open-gtm-skills.git
cp -r open-gtm-skills/skills/icp-scorer ~/.claude/skills/       # for you, in every project
cp -r open-gtm-skills/skills/icp-scorer .claude/skills/         # for one project only
```

## Skills in the Claude apps

1. Download the repo (Code > Download ZIP) and unzip it.
2. Zip a single skill folder, for example `skills/cold-email-writer`, so the zip contains the folder with `SKILL.md` inside.
3. Upload the zip in your Claude Skills settings and turn it on.

Skills with scripts (deliverability-doctor, lead-list-cleaner) need a Claude surface that can run code.

## n8n workflows

1. In n8n, open **Workflows**, then **Import from file**, and pick a `workflow.json`.
2. Read the sticky note on the canvas and the workflow's README.
3. Replace placeholders (Slack webhook URLs, feed URLs, keywords).
4. Run it once with **Execute workflow**, then activate it.

They work on n8n Cloud and self-hosted n8n (1.x). None of them needs a paid credential.

## Scripts

Python 3.10 or newer, no packages to install.

```bash
python3 skills/deliverability-doctor/scripts/doctor.py yourdomain.com
python3 skills/lead-list-cleaner/scripts/clean_leads.py leads.csv --out clean.csv
```
