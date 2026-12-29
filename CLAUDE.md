# CLAUDE.md

Business automation for small businesses, starting with parent inquiries at childcare
centers. The core must stay independent of any industry. The project
skeleton exists, but no inquiry features do. Check `docs/ROADMAP.md` for the current
phase.

## Read when relevant

- `docs/REQUIREMENTS.md`: scope, and what is confirmed or only assumed
- `docs/DECISIONS.md`: decisions and their reasons
- `docs/ARCHITECTURE.md`: before designing or changing modules
- `docs/CHANNELS.md`: before changing intake or adding a way to interact
- `docs/DATA_MODEL.md`: before changing models or migrations
- `docs/WORKFLOW_ENGINE.md`: before changing states, jobs, or approvals
- `docs/TECH_STACK.md`: before adding or replacing a tool
- `SECURITY.md`: before touching input, AI calls, client data, or credentials

## Working with the developer

- Experienced in embedded C++, bash, and K3s; newer to Python, web development,
  and commercial software.
- Explain important decisions and tradeoffs. Explain Python idioms when they first
  appear, comparing them with C++ where that helps.
- Prefer the simplest approach that works. Say so when a request adds complexity
  the current phase doesn't need.
- Ask before adding a dependency, service, or recurring cost. The budget is about
  $50-100 a month for one client.

## Rules

- Stay within the current phase. Don't build platform abstractions before a second
  solution needs them.
- `core` never imports from an industry module or an adapter.
- Every channel uses the same services in `core`. Channels hold no business rules.
- Use type hints everywhere and validate data where it enters the system.
- Code controls workflow steps. AI output is untrusted data and never triggers an
  action directly.
- Only the AI module may call the AI provider.
- Never send an outbound message without human approval.
- Never commit secrets or real client data. Use invented data in tests.
- Put client differences in configuration, not in branches or forks.
- Test business rules without calling the AI provider.

## Commands

Run `export UV_ENV_FILE=.env` first. PostgreSQL must be running.

- Setup: `uv sync`, `docker compose up -d --wait`, `uv run python manage.py migrate`
- All checks: `./scripts/check.sh`, before calling work finished
- One test: `uv run pytest tests/test_config.py -k name`
- Format: `uv run ruff format .`

## Keeping documents current

- Record significant decisions in `docs/DECISIONS.md`. Don't silently contradict an
  accepted one.
- Update `docs/ROADMAP.md` when work is finished, and the matching design document when
  the design changes.
- Keep the commands above and in `README.md` correct.
