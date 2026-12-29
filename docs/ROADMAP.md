# Roadmap

Move on when the exit condition is met, not on a date.

**Current phase: 0.** Phase 1 is complete.

| Phase | Depends on |
|---|---|
| 0. Define | – |
| 1. Foundation | Approved architecture and stack |
| 2. Inquiry processing | Phase 1; interview findings for realistic samples |
| 3. Pilot | Phases 0 and 2; a willing childcare center |
| 4. Voice channel | Phase 3; evidence that phone calls matter |
| 5. Second solution | Phase 3 results; can come before Phase 4 |
| 6. Extract the framework | Phase 5 |
| 7. Client operations | Phase 3; more urgent with each new client |

## Phase 0: Define

- [x] Draft the [requirements](REQUIREMENTS.md)
- [x] Approve the architecture and [technology stack](TECH_STACK.md)
- [x] Review what common childcare software does and whether it offers an API
      ([findings](MARKET_RESEARCH.md))
- [ ] Interview three to five childcare owners or directors, using the
      [interview guide](INTERVIEW_GUIDE.md)
- [ ] Check any employment agreement for side work and intellectual property terms
- [ ] Update the requirements and confirm or replace the proposed decisions

**Exit:** Interviews support the problem and the chosen channels, and at least one
owner is interested in a pilot.

## Phase 1: Foundation

- [x] Test Procrastinate on Python 3.14
- [x] Project layout, locked dependencies, and Docker Compose with PostgreSQL
- [x] Formatting, linting, strict type checking, and tests
- [x] Automated checks on every push
- [x] Configuration loading and `.env.example`

**Testing milestone:** One test uses the real database, and one fails if `core`
imports an industry module or adapter.
**Exit:** A trivial change is checked and tested automatically.

## Phase 2: Inquiry processing

- [ ] Core models, childcare inquiry model, and migrations
- [ ] Workflow states, transitions, and audit log
- [ ] 10-20 invented inquiries with expected results, including hostile input
- [ ] Command-line version: inquiry in, validated summary and draft out
- [ ] Cost per inquiry, compared across models

**Testing milestone:** Every allowed transition and every failure in
[WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md) that applies so far has a test, with no AI
calls.
**Exit:** The drafts are good enough to send to a real parent after a quick review.

## Phase 3: Pilot

- [ ] Web form intake through the shared intake service
- [ ] Background worker and staff review page
- [ ] Approved replies sent by email
- [ ] Email intake, once the web workflow works from start to finish
- [ ] Deployment, monitoring, spending limits, and tested backups
- [ ] Work through the pilot checklist in [SECURITY.md](../SECURITY.md)
- [ ] Record the center's current response times for comparison

**Testing milestone:** An automated test follows an inquiry from form to sent reply,
and another confirms nothing is sent without approval.
**Exit:** One real center uses it for its inquiries, with measured results.

## Phase 4: Voice channel

See [CHANNELS.md](CHANNELS.md). Move voicemail earlier if interviews show that most
inquiries are calls.

- [ ] Choose a provider after comparing price, data terms, and AI options
- [ ] Get legal advice on recording and consent
- [ ] Voicemail: transcribe, then use the existing intake and workflow
- [ ] Decide whether to allow live AI calls ([decision 22](DECISIONS.md))
- [ ] If accepted, live intake with handoff to a person

Outbound AI calls need their own decision and legal review.

**Testing milestone:** The same invented inquiry, sent by web and by voicemail
transcript, follows the same workflow and approval steps.
**Exit:** Real voicemails become reviewed replies with no change to workflow or
approval rules.

## Phase 5: Second solution

- [ ] Choose it from pilot feedback: another childcare workflow, or inquiries for a
      different industry such as home services

A different industry tests the core better. Another childcare workflow may be easier
to sell.

**Exit:** It works for a real business, and the duplication is visible.

## Phase 6: Extract the framework

- [ ] Move proven common pieces into the core

**Testing milestone:** Both solutions pass their existing tests unchanged.
**Exit:** A third workflow is noticeably faster to build.

## Phase 7: Client operations

- [ ] Repeatable deployments, updates, monitoring, and support

**Exit:** A new client for an existing solution needs configuration, not new code.

## Deferred

Kubernetes, microservices, multi-agent systems, vector databases, a visual
workflow builder, multi-tenant SaaS, self-service billing, customer portals, and texting.
Reconsider one only when a real client need requires it.

## Possible project skills

Ideas for Claude Code skills, to build only once the task has been repeated by hand:

- `new-workflow`: scaffold states, tests, and documentation
- `new-client`: create and validate a client's configuration
- `ai-eval`: run the sample inquiries after a prompt or model change
- `record-decision`: add an entry to the decision log
