# Decision Log

One entry per significant decision. When a decision changes, mark the old entry
as superseded and add a new one, so the reasoning is preserved.

**Accepted** means we are working this way. **Proposed** means it is the current
recommendation, still to be confirmed.

| # | Decision | Status |
|---|---|---|
| 1 | Build a product before a platform | Accepted |
| 2 | Start with inbound inquiries | Proposed |
| 3 | Target home services businesses | Superseded by 13 |
| 4 | Sell a productized service | Superseded by 14 |
| 5 | Use Python with strict typing | Accepted |
| 6 | Build one modular application | Accepted |
| 7 | Let code control workflows | Accepted |
| 8 | Use PostgreSQL | Accepted |
| 9 | Isolate each client's deployment and database | Accepted |
| 10 | Run containers on one server, without K3s | Accepted |
| 11 | Use Claude behind one internal module | Accepted |
| 12 | Require human approval for outbound actions | Accepted |
| 13 | Target childcare centers first | Proposed |
| 14 | Sell consulting built on one shared core | Accepted |
| 15 | Separate core, industry, and client layers | Accepted |
| 16 | Use Django with server-rendered pages | Accepted |
| 17 | Write workflows as Python state machines | Accepted |
| 18 | Use Procrastinate for background jobs | Accepted |
| 19 | Limit the childcare data we collect | Proposed |
| 20 | Use one intake path for every channel | Accepted |
| 21 | Add voice after the web workflow, in stages | Accepted |
| 22 | Allow only pre-approved content in live AI calls | Proposed |

## 1. Build a product before a platform

**Why:** We can't yet know which parts are reusable. Shared code will be
extracted from working solutions.
**Cost:** Some refactoring around the second solution.
**Revisit:** When a second solution shows real duplication.

## 2. Start with inbound inquiries

**Why:** A missed inquiry can be a lost job, so the value is easy to see. It also
includes intake, one of the original goals.
**Revisit:** If interviews show that most inquiries are phone calls.

## 3. Target home services businesses

**Superseded by 13** on 2026-12-28.

**Why:** Owners are often on a job when inquiries arrive. This also avoids the
added obligations of medical, dental, legal, and financial work.
**Revisit:** After the owner interviews.

## 4. Sell a productized service

**Superseded by 14** on 2026-12-28.

**Why:** One defined solution for a setup fee plus a monthly fee. Custom work
doesn't scale, and self-service needs onboarding, billing, and support.
**Revisit:** When setup becomes routine enough for clients to do themselves.

## 5. Use Python with strict typing

**Why:** Strong AI and data libraries. Type hints, a strict checker, and validated
data models catch many errors before runtime.
**Revisit:** If a rich web interface needs a separate frontend.

## 6. Build one modular application

**Why:** Microservices add deployment and debugging work with no benefit at this
size.
**Revisit:** When parts need to scale or deploy separately.

## 7. Let code control workflows

**Why:** Fixed steps are predictable, testable, and cheaper. AI handles judgment
within a step and does not choose the next one.
**Revisit:** For a task whose steps can't be specified in advance.

## 8. Use PostgreSQL

**Why:** It handles relational data, JSON, and a simple job queue in one service.
**Revisit:** Only for a measured limitation.

## 9. Isolate each client's deployment and database

**Why:** A bug is much less likely to expose one client's data to another. Client
differences live in configuration, never in forked code.
**Cost:** More deployments to update and monitor.
**Revisit:** When maintaining them becomes painful, despite automation, or if we
commit to a multi-tenant SaaS product. See [DATA_MODEL.md](DATA_MODEL.md).

## 10. Run containers on one server, without K3s

**Why:** It fits the budget of about $50-100 a month for one client and leaves less to operate. Containers
keep a later move to K3s straightforward.
**Revisit:** When one server can't meet capacity or uptime needs.

## 11. Use Claude behind one internal module

**Why:** One place for logging, cost tracking, and model changes. Start with a
strong model, then test cheaper ones against the sample cases.
**Revisit:** If a client requires another provider, or costs don't fit.

## 12. Require human approval for outbound actions

**Why:** An invented price or promise could cost the owner money.
**Revisit:** For narrow, low-risk cases, once pilot data supports it.

## 13. Target childcare centers first

**Why:** The project owner chose this market. Home services remains a candidate for
the second solution, and the inquiry workflow suits both.
**Cost:** More sensitive data, and established competitors such as brightwheel,
Procare, and LineLeader.
**Revisit:** After the owner interviews, which must support it before it is accepted.

## 14. Sell consulting built on one shared core

**Why:** Custom work for individual businesses shows us what they need. Reusing one
core keeps each project from starting over.
**Cost:** Requests that don't fit the core must be declined, priced separately, or
built as an industry module. Client code is never forked.
**Rejected:** Starting with SaaS, which needs onboarding, billing, and support.
**Revisit:** When several clients need nearly the same solution.

## 15. Separate core, industry, and client layers

**Why:** The core can serve other industries only if it doesn't depend on childcare.
This is a boundary within one application, not a framework built in advance, so it
is consistent with decision 1.
**Rejected:** One application per industry, which duplicates work; a generic framework
first, which would be based on guesses.
**Revisit:** When the second solution shows which boundaries are wrong.

## 16. Use Django with server-rendered pages

**Why:** Login, admin, forms, and migrations are included, so there is less
security-sensitive code to write.
**Cost:** More conventions to learn and weaker typing. This would be expensive to
change later.
**Rejected:** FastAPI, which leaves those parts to us; React, which adds a second
codebase. See [TECH_STACK.md](TECH_STACK.md).
**Revisit:** If a client needs a highly interactive interface or a large public API.

## 17. Write workflows as Python state machines

**Why:** They can be typed, tested, debugged, and versioned in Git. Clients adjust
settings, not logic.
**Cost:** A new kind of workflow needs a code change.
**Rejected:** Workflows defined in YAML or the database, which become a programming
language without its tools; Temporal, which is another system to operate.
**Revisit:** If non-developers must create workflows, or workflows become long and
complex.

## 18. Use Procrastinate for background jobs

**Why:** It queues jobs in PostgreSQL, so a state change and its job are saved
together, with no extra service.
**Cost:** Smaller community than Celery. Python 3.14 support must be tested first.
**Revisit:** If that test fails, or job volume strains the database.

## 19. Limit the childcare data we collect

**Why:** Data we don't hold can't leak. Version 1 needs only parent contact details,
the child's age range, and the desired start and schedule.
**Cost:** Later enrollment features will need a separate security review.
**Revisit:** When a confirmed workflow needs more.

## 20. Use one intake path for every channel

**Why:** Web, email, voice, staff, and outside systems must follow the same rules and
approvals. Shared Python services guarantee that in one place.
**Rejected:** Separate logic per channel, which drifts apart; making our own pages use
an HTTP API, which adds work without a benefit yet.
**Revisit:** If a separate frontend or mobile app is needed.

## 21. Add voice after the web workflow, in stages

**Why:** Voice adds cost, delay limits, and legal questions. The web version proves the
workflow first. Voicemail then tests demand before an AI speaks to callers.
**Cost:** Centers that rely on phone calls get less value from version 1.
**Revisit:** If interviews show most inquiries are calls, move voicemail earlier.

## 22. Allow only pre-approved content in live AI calls

**Why:** Decision 12 can't apply to each sentence of a live call. The center would
approve the script and facts in advance, and people would still approve anything
consequential.
**Cost:** An AI could still say something wrong, so this accepts some risk that
decision 12 avoids. Decision 12 applies unchanged until this is accepted.
**Alternative:** Voicemail only, with no live AI.
**Revisit:** Before building live calls, using results from voicemail.

# Outstanding decisions

| Decision | Needed by |
|---|---|
| Hosting provider | Pilot |
| Email provider, and how to receive email | Pilot |
| How staff are notified of waiting drafts | Pilot |
| Second factor for staff login | Pilot |
| AI model, from sample inquiry results and data terms | End of Phase 2 |
| Data retention periods, agreed with the client | Pilot |
| Voice provider, and who runs the AI during a call | Phase 4 |
| Call recording, consent, and automated calling rules (legal advice) | Phase 4 |
