# Security

These rules apply from the first line of code. **They are requirements, not a
description of controls that already exist.**

## Data we expect to handle

Names, phone numbers, email and street addresses, and whatever customers write in
their messages. Treat all of it as confidential.

Do not take on health, payment card, legal, or similarly regulated data without a
separate review. Customers may still include sensitive details unprompted.

## Rules

### Secrets
- Never commit secrets. Commit only `.env.example`, with placeholder values.
- Use separate credentials for each client and environment.
- If a secret is exposed, revoke it first. Deleting it from git is not enough.

### Client data
- Never put real client data in git, tests, sample cases, or screenshots.
- Keep a separate database and credentials for each client.
- Collect only what the workflow needs, and delete it on a defined schedule.
- Keep message contents and contact details out of application logs.
- Encrypt data in transit and encrypt backups.

### AI
- Treat every inquiry as untrusted. It may contain instructions aimed at the AI
  (prompt injection).
- Limit what the AI can do; don't rely on prompts for protection. It returns data
  and has no direct access to email, the database, or secrets.
- Validate AI output before using it, and escape it before displaying it.
- Take the reply address from the original inquiry, never from AI output.
- Send the AI provider only the data that step needs.

### Actions and access
- A person approves every outbound message.
- Require login for the review page, and rate-limit public endpoints.
- Record who approved what, and which prompt and model version produced it.

## Before the pilot

- [ ] Data retention and deletion periods agreed with the client
- [ ] AI, email, and hosting providers' data terms reviewed
- [ ] Client knows which providers process its customers' data
- [ ] Restoring from backup tested
- [ ] AI spending limit and alerts set
- [ ] Prompt injection cases included in the sample inquiries
- [ ] Dependencies checked for known vulnerabilities
- [ ] Professional advice obtained on contracts, privacy, liability, and insurance

## If something goes wrong

1. Contain it: revoke credentials and stop the affected service.
2. Preserve logs and note the times.
3. Work out which clients and data were affected.
4. Tell affected clients promptly, and get legal advice on notification duties.
5. Fix the cause and record what changed.

## Reporting a vulnerability

Contact the repository owner privately. Don't include vulnerability details or
client data in a public issue.
