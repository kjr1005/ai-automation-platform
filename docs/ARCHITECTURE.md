# Architecture

This describes the **planned** design. Only the project skeleton exists so far: the
layout, configuration, staff user model, and job queue setup. Reasons for the
main choices are in [DECISIONS.md](DECISIONS.md).

## Overview

One Django application and one PostgreSQL database per client, running in
containers. Several clients can share a server, but not a database or credentials.

```
Web form / email ─> Intake ─> PostgreSQL ─> Worker ─> Rules ─> AI module ─> Claude API
                                  │                                │
                                  └────── state + audit log <──────┘
                                                 │
                         Staff review page ─> Approve ─> Worker ─> Email
```

The web process and the worker run the same code. The worker handles slow or
unreliable steps, so an inquiry is saved even if the AI provider is down.

## Layers

| Layer | Contains | May import |
|---|---|---|
| **Core** | Requests, workflow state, approvals, messages, audit log, AI module | No other layer |
| **Industry module** | Childcare fields, rules, prompts, and workflows | Core |
| **Adapters** | Code for one outside service, such as an email or voice provider | Core services and interfaces |
| **Project** | Settings, URLs, and the wiring that joins the layers | Everything |

**Core never imports from an industry module or an adapter.** `tests/test_boundaries.py`
enforces this. It is the one rule that keeps the code reusable, and it is cheap to
follow from the start.

"Core" is not a finished framework. Put something there when it is plainly not
specific to childcare. When unsure, keep it in the childcare module; moving it later
is easier than removing a wrong abstraction.

## Channels

Web, email, staff pages, and later voice and outside APIs all use the same application
services in core. Channels translate; they never make business decisions. The common
format and the plan for voice are in [CHANNELS.md](CHANNELS.md).

## Layout

```
config/       Django settings, URLs, wiring
core/         Django app: shared models, workflow state, approvals
core/ai/      The only code that calls the AI provider (planned)
childcare/    Django app: childcare models, rules, prompts, workflows
adapters/     Outside services
clients/      Client configuration; git holds only the example
scripts/      Development commands
tests/
```

A Django "app" is a package with its own models and migrations, closer to a C++
library within one program than to a separate application.

## Components

| Component | Responsibility | Layer |
|---|---|---|
| Intake | Single entry point for all channels: check, normalize, and save requests; detect duplicates | Core, with industry forms |
| Workflow | Allowed state changes, their history, and background jobs | Core, with industry steps |
| Rules | Deterministic checks and calculations | Industry |
| AI | Provider calls, output validation, and cost records | Core |
| Approval | Who may decide, what they decided, and the exact approved text | Core |
| Messages | Outbound messages and delivery status | Core |
| Review pages | Staff login, queue, and decisions | Core, with industry details |
| Audit log | Append-only record of significant actions | Core |

## Data flow for one inquiry

1. A form or email arrives. Its channel converts it to the common format, and intake
   validates it and checks its submission ID.
2. In **one database transaction**, the request, its first state, and a background
   job are saved. Either all exist or none do.
3. The worker runs childcare rules to normalize fields and find missing details.
4. The AI module returns structured data: extracted details, a summary, and a draft.
   Code validates it.
5. The director approves, edits and approves, or rejects.
6. The worker sends exactly the approved text and records the result.

States, retries, and failures are covered in [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md).

## Client configuration

Each deployment has a TOML file with settings such as business hours, reply
templates, and the industry module to use. Pydantic validates it at startup, so a
bad setting stops the application immediately. Approvers are user accounts with a
permission, not entries in this file.

Secrets come from environment variables, never this file. The repository holds only
an invented example.

Configuration changes values, not logic. If a client needs different steps, write
code for them.

## AI boundary

- The AI module takes typed input and returns validated, typed output. It cannot
  change state, send messages, or read the database.
- Refused, cut-off, or invalid responses are failures, never partial results.
- One internal interface isolates the provider. Only Claude is implemented.

## Testing

| Type | Covers | AI calls |
|---|---|---|
| Unit | Rules, state changes, configuration | None |
| Integration | Database, worker, and pages against real PostgreSQL | Faked |
| AI evaluation | 10-20 invented inquiries with expected results, run when a prompt or model changes | Real |

## Open questions

- Hosting provider and email provider
- How to receive email: forwarding address or mailbox access
- How staff are notified of a waiting draft
- Whether staff login needs a second factor before the pilot (recommended)
