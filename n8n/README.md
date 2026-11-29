# Choga n8n automations

Six workflows, all built to **save time without ever posting or emailing customers on their own**. Anything a customer would see ends as a draft for a person to approve. They live in the n8n folder "Choga with VictoriAnn", and are inactive until credentials are added.

| Workflow | Trigger | What it does | Reaches customers? |
|---|---|---|---|
| Choga · New video announcer (drafts only) | New video in the YouTube RSS feed | Claude drafts a Choga Letter email, Instagram caption and WhatsApp post in VictoriAnn's voice, runs a health-claim check, and saves everything as a Gmail **draft** | No (draft) |
| Choga · Consent log (Ley 1581) | Subscriber confirms in Kit | Writes proof of consent (time, page, checkbox, method, privacy link) to a private Google Sheet | No |
| Choga · Weekly scoreboard | Mondays 07:00 | YouTube subscribers/views/videos + Choga Letter subscribers → Google Sheet + summary email to the owner | No |
| Choga · Monthly site sweep | First Monday, 08:00 | Checks every page and short link, scans page text for health-claim words, emails one report | No |
| Choga · Uptime check | Hourly | Emails the owner only when the site is down | No |
| Choga · Export workflows to GitHub | Sundays 22:00 | Exports these workflows (credentials stripped) into this folder | No |

The JSON exports appear here once the export workflow runs.

**Design choices worth noting**
- Human-in-the-loop by default: AI writes drafts; a person publishes.
- Compliance built into the pipeline: the same banned-word list the compliance reviewer uses runs on AI drafts and on the live site every month.
- Privacy by design: consent is captured on the form, confirmed by double opt-in and logged separately, which is what Colombia's Ley 1581 asks for.
- No secrets in the repo or in exported JSON.
