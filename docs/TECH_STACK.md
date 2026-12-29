# Technology Stack

Approved on 2026-12-28. Nothing is installed yet. Versions were current on that date;
the lock file will be the authority once it exists.

## Selections

| Need | Choice | Why |
|---|---|---|
| Language | Python 3.14 | Preferred language with strong AI and web libraries |
| Web framework | Django 6.1 | Login, admin, forms, migrations, and common web protections included |
| Database | PostgreSQL | Relational data, JSON, and the job queue in one service |
| Background jobs | Procrastinate | Queues in PostgreSQL, so state and jobs commit together |
| Pages | Django templates | One codebase and no JavaScript build |
| Validation | Django forms; Pydantic | Forms for user input; Pydantic for configuration and AI output |
| AI | Anthropic Python SDK | Official, typed, and supports structured output |
| Tests | pytest, pytest-django | Widely used, with concise tests |
| Lint and format | Ruff | One fast tool for both |
| Type checking | mypy (strict), django-stubs | Django needs the stubs for useful type information |
| Packages | uv | Locks exact versions for repeatable installs |
| Runtime | Docker Compose | Same setup for development and one server |

HTMX, for small page updates without a full reload, will be added only if the review
page needs it.

## Alternatives considered

### Web framework

| Option | For | Against |
|---|---|---|
| **Django** | Security-sensitive basics are built in | More conventions; weaker typing |
| FastAPI | Excellent typing and API documentation | Login, admin, forms, and migrations must be assembled |
| Flask | Small and easy to learn | Same assembly work as FastAPI |
| TypeScript (Next.js) | One language for a rich interface | New language, and a larger toolchain |

We need staff pages with login more than a public API. **This is the hardest choice
to reverse.** To limit the cost, keep business rules in plain Python functions that
don't import Django.

### Background jobs

| Option | Why not |
|---|---|
| Celery | Usually adds Redis or RabbitMQ to run and monitor |
| Django Tasks | Defines and queues tasks, but doesn't include a production worker |
| Temporal | Strong for long, complex workflows, but another system to operate |

### Interface

React would add a second codebase, a build system, and an API to maintain. The review
page doesn't need it.

### API

Version 1 has no general API. When a client or integration needs one, Django Ninja is
the likely choice, since it provides typed endpoints and generated documentation.

## AI model

The model is a setting. Start with a strong one, then compare cheaper ones against
the sample inquiries.

| Model | Input / output per million tokens | Estimate per inquiry |
|---|---|---|
| Claude Opus 5.6 | $4.00 / $20.00 | about $0.026 |
| Claude Sonnet 5.6 | $2.00 / $10.00 | about $0.013 |
| Claude Haiku 5.5 | $0.10 / $0.50 | under $0.001 |

The estimate assumes 1,500 input and 1,000 output tokens. Real usage must be measured,
because the model's internal reasoning also counts as output.

**Data retention:** Opus 5.6 requires the provider to retain data for 30 days. Check
the terms of any candidate model against what a client is told before the pilot.

## To verify in Phase 1

- **Procrastinate on Python 3.14.** It requires 3.11 or later but doesn't state which
  versions are tested. If it fails, use Python 3.13 or reconsider the queue.
- **mypy strict with Django.** If it produces many false errors, relax specific rules
  and record why.

## Adding a dependency

Ask first. Prefer the standard library or something already installed, and check that
the package is maintained and supports our Python version.
