# AI Automation Platform

Reusable workflow automation for small businesses, starting with childcare and early
learning centers.

**Status: foundation.** The project skeleton runs, but no inquiry features exist yet.

## Objectives

- Solve one real problem well before building a general framework.
- Keep the core independent of any industry, so it can serve other businesses later.
- Let every channel, including voice later, use the same workflow and approvals.
- Keep people in control: code runs the workflow, AI assists, and a person approves
  every outbound message.

## First solution

Parent inquiries from a web form or email are captured and summarized. A reply is
drafted that asks for any missing details, and the director approves it before it is
sent. This is still being tested through owner interviews.

## Architecture in brief

One Django application and one PostgreSQL database per client.

| Layer | Contents |
|---|---|
| Core | Requests, workflow state, approvals, messages, audit log, AI module |
| Industry module | Childcare fields, rules, and workflows |
| Adapters | Connections to outside services |
| Client configuration | Settings for one business |

## Documents

| Document | Contents |
|---|---|
| [Requirements](docs/REQUIREMENTS.md) | Scope, and what is confirmed or only assumed |
| [Architecture](docs/ARCHITECTURE.md) | Layers, components, and data flow |
| [Channels](docs/CHANNELS.md) | Web, email, staff, API, and future voice access |
| [Data model](docs/DATA_MODEL.md) | Entities, extensions, and tenancy |
| [Workflow engine](docs/WORKFLOW_ENGINE.md) | States, approvals, and error recovery |
| [Technology stack](docs/TECH_STACK.md) | Tools chosen and alternatives considered |
| [Interview guide](docs/INTERVIEW_GUIDE.md) | Questions for childcare owners, and what the answers would change |
| [Market research](docs/MARKET_RESEARCH.md) | What existing childcare software already does |
| [Roadmap](docs/ROADMAP.md) | Phases, dependencies, and milestones |
| [Decisions](docs/DECISIONS.md) | Decisions, reasons, and open questions |
| [Security](SECURITY.md) | Security and data handling rules |
| [CLAUDE.md](CLAUDE.md) | Instructions for Claude Code in this repository |

## Development setup

You need Linux or WSL2, Docker with Compose, Python 3.14, and
[uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env            # local settings; never commit .env
export UV_ENV_FILE=.env         # makes uv load them, in this terminal only
uv sync                         # install the locked packages
docker compose up -d --wait     # start PostgreSQL
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Then open <http://localhost:8000/admin/>. The home page shows "not found" because no
other pages exist yet.

| Task | Command |
|---|---|
| Run every check | `./scripts/check.sh` |
| Fix formatting | `uv run ruff format .` |
| Create a migration | `uv run python manage.py makemigrations` |
| Run the job worker | `uv run python manage.py procrastinate worker` |
| Stop the database | `docker compose down` (adding `-v` **deletes its data**) |
