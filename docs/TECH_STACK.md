# Technology Stack

Approved on 2026-12-28. Exact versions are in `uv.lock`.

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
| Automated checks | GitHub Actions | The code is already on GitHub; runs `scripts/check.sh` on every push |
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

## Verified in Phase 1

- **Procrastinate on Python 3.14** works. `tests/test_jobs.py` confirms that a worker
  runs jobs, and that a rollback removes both the data and its job.
- **mypy strict with Django** passes with no rules relaxed. Watch this as models are
  added.

## Adding a dependency

Ask first. Prefer the standard library or something already installed, and check that
the package is maintained and supports our Python version.
