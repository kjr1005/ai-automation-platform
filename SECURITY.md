# Security

These rules apply from the first line of code. **They are requirements, not a
description of controls that already exist.**

## Data we expect to handle

Parents' names, phone numbers, and email addresses, a child's age range and desired
start and schedule, and whatever parents write in their messages. Treat all of it as
confidential.

Information about children needs particular care. Don't ask for a child's name, birth
date, photo, or home address in version 1.

Do not take on health, custody, subsidy, payment card, or similarly regulated data
without a separate review. Parents may still include sensitive details unprompted, so
protect message text as if it contains them.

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
- Send the AI provider only the data that step needs. Leave out contact details unless
  the step requires them.
- Check how long the provider keeps data for the chosen model.

### Actions and access
- A person approves every outbound message.
- Require login for the review page, and rate-limit public endpoints.
- Check permission on the server for every approval.
- Record who approved what, and which prompt and model version produced it.

### Voice (when added)
- Tell callers they are speaking to an automated assistant.
- Treat transcripts as untrusted input and as confidential data.
- Don't treat caller ID as proof of identity, or reveal existing records to a caller.
- Limit the voice AI to a short list of actions that code checks.
- Verify that provider webhooks are genuine, and set call length and spending limits.
- Get legal advice on recording, consent, and automated calls before going live.

## Before the pilot

- [ ] Data retention and deletion periods agreed with the client
- [ ] AI, email, and hosting providers' data terms reviewed
- [ ] Client knows which providers process its customers' data
- [ ] Restoring from backup tested
- [ ] AI spending limit and alerts set
- [ ] Prompt injection cases included in the sample inquiries
- [ ] Dependencies checked for known vulnerabilities
- [ ] Professional advice obtained on contracts, privacy (including children's data and
      state childcare rules), liability, and insurance

## If something goes wrong

1. Contain it: revoke credentials and stop the affected service.
2. Preserve logs and note the times.
3. Work out which clients and data were affected.
4. Tell affected clients promptly, and get legal advice on notification duties.
5. Fix the cause and record what changed.

## Reporting a vulnerability

Contact the repository owner privately. Don't include vulnerability details or
client data in a public issue.
