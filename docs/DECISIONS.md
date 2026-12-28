# Decision Log

One entry per significant decision. When a decision changes, mark the old entry
as superseded and add a new one, so the reasoning is preserved.

**Accepted** means we are working this way. **Proposed** means it is the current
recommendation, still to be confirmed.

| # | Decision | Status |
|---|---|---|
| 1 | Build a product before a platform | Accepted |
| 2 | Start with inbound inquiries | Proposed |
| 3 | Target home services businesses | Proposed |
| 4 | Sell a productized service | Proposed |
| 5 | Use Python with strict typing | Accepted |
| 6 | Build one modular application | Accepted |
| 7 | Let code control workflows | Accepted |
| 8 | Use PostgreSQL | Accepted |
| 9 | Isolate each client's deployment and database | Accepted |
| 10 | Run containers on one server, without K3s | Accepted |
| 11 | Use Claude behind one internal module | Proposed |
| 12 | Require human approval for outbound actions | Accepted |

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

**Why:** Owners are often on a job when inquiries arrive. This also avoids the
added obligations of medical, dental, legal, and financial work.
**Revisit:** After the owner interviews.

## 4. Sell a productized service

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
**Revisit:** When maintaining them becomes painful, despite automation.

## 10. Run containers on one server, without K3s

**Why:** It fits the $50-100 monthly budget and leaves less to operate. Containers
keep a later move to K3s straightforward.
**Revisit:** When one server can't meet capacity or uptime needs.

## 11. Use Claude behind one internal module

**Why:** One place for logging, cost tracking, and model changes. Start with a
strong model, then test cheaper ones against the sample cases.
**Revisit:** If a client requires another provider, or costs don't fit.

## 12. Require human approval for outbound actions

**Why:** An invented price or promise could cost the owner money.
**Revisit:** For narrow, low-risk cases, once pilot data supports it.
