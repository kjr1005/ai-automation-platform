# Architecture

This describes the **planned** design. Nothing here is built yet. Reasons for the
main choices are in [docs/DECISIONS.md](docs/DECISIONS.md).

## Overview

One Python application and one PostgreSQL database per client, running in
containers. Several clients can share a server, but not a database or credentials.

```
Web form ─┐
          ├─> Intake ─> Database ─> Worker ─> AI module ─> Claude API
Email ────┘                │
                           v
                    Owner review page ─> Approved reply ─> Email
```

The worker runs AI steps in the background, so an inquiry is saved even if the AI
provider is slow or unavailable.

## Modules

| Module | Responsibility |
|---|---|
| Channels | Receive inquiries and send approved replies |
| Inquiries | Data models, states, and business rules |
| AI | The only code that calls the AI provider; prompts, output validation, cost records |
| Worker | Background jobs and retries |
| Web | Form endpoint, owner login, and review page |
| Configuration | Client settings and secrets from the environment |

Business rules must not depend on a specific channel, web framework, or AI
provider. That keeps them testable and easier to reuse.

## Inquiry states

```
received ─> drafted ─> approved ─> sending ─> sent
    │          │                      │
    v          v                      v
needs_attention  rejected       needs_attention
```

- Only code changes the state. AI output never does so directly.
- Every change is recorded with its time and cause.
- `needs_attention` covers failures that need a person. Inquiries must never
  disappear silently.

## Failure handling

| Failure | Response |
|---|---|
| AI provider unavailable | Keep the inquiry, retry with increasing delays, then alert the owner |
| AI output fails validation | Retry a limited number of times, then use `needs_attention` |
| Same inquiry received twice | Detect it by message or submission ID |
| Unclear whether a reply was sent | Use `needs_attention`; don't resend automatically |
| Spending limit reached | Stop AI calls and forward inquiries to the owner unprocessed |

## Testing

- **Business rules:** Ordinary automated tests that make no AI calls.
- **AI behavior:** 10-20 sample inquiries with expected results, run whenever a
  prompt or model changes. Use invented or fully anonymized data.

## Open questions

- Web framework, email provider, and hosting provider
- How to receive email: forwarding address or mailbox access
- How the owner is notified and signs in
