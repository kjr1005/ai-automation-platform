# CLAUDE.md

AI-assisted inquiry handling for small home services businesses. The project is in
the planning stage, with no application code yet. Check `ROADMAP.md` for the
current phase.

## Read when relevant

- `docs/BRIEF.md`: product scope
- `docs/DECISIONS.md`: decisions and their reasons
- `ARCHITECTURE.md`: before designing or changing modules
- `SECURITY.md`: before touching input, AI calls, client data, or credentials

## Working with the developer

- Experienced in embedded C++, bash, and K3s; newer to Python, web development,
  and commercial software.
- Explain important decisions and tradeoffs. Explain Python idioms when they first
  appear, comparing them with C++ where that helps.
- Prefer the simplest approach that works. Say so when a request adds complexity
  the current phase doesn't need.
- Ask before adding a dependency, service, or recurring cost. The total budget is
  $50-100 a month.

## Rules

- Stay within the current phase. Don't build platform abstractions before a second
  solution needs them.
- Use type hints everywhere and validate data where it enters the system.
- Code controls workflow steps. AI output is untrusted data and never triggers an
  action directly.
- Only the AI module may call the AI provider.
- Never send an outbound message without human approval.
- Never commit secrets or real client data. Use invented data in tests.
- Put client differences in configuration, not in branches or forks.
- Test business rules without calling the AI provider.

## Keeping documents current

- Record significant decisions in `docs/DECISIONS.md`. Don't silently contradict an
  accepted one.
- Update `ROADMAP.md` when work is finished, and `ARCHITECTURE.md` when the design
  changes.
- Add setup, test, and lint commands here once they exist.
