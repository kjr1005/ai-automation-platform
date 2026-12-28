# Roadmap

Move on when the exit condition is met, not on a date.

**Current phase: 0.** Phase 1 can run alongside it, because the foundation is
useful whatever the interviews show.

## Phase 0: Define

- [x] Draft the [product brief](docs/BRIEF.md)
- [ ] Interview three to five business owners
- [ ] Check any employment agreement for side work and intellectual property terms
- [ ] Update the brief and confirm or replace the proposed decisions

**Exit:** Interviews support the problem and the chosen channels, and at least one
owner is interested in a pilot.

## Phase 1: Foundation

- [ ] Project layout and dependency management
- [ ] Formatting, linting, strict type checking, and tests
- [ ] Automated checks on every push
- [ ] Configuration loading and `.env.example`

**Exit:** A trivial change is checked and tested automatically.

## Phase 2: Core inquiry processing

- [ ] Inquiry data models and states
- [ ] 10-20 sample inquiries with expected results, including hostile input
- [ ] Command-line version: inquiry in, validated summary and draft out
- [ ] Cost per inquiry, compared across models

**Exit:** The drafts are good enough to send to a real customer after a quick
review.

## Phase 3: Pilot

- [ ] Web form and email intake
- [ ] Database, background worker, and owner review page
- [ ] Deployment, monitoring, spending limits, and tested backups
- [ ] Work through the pilot checklist in [SECURITY.md](SECURITY.md)
- [ ] Record the business's current response times for comparison

**Exit:** One real business uses it for its inquiries, with measured results.

## Phase 4: Second solution

- [ ] Choose it from pilot feedback; automated reporting is a candidate

**Exit:** It works for a real business, and the duplication is visible.

## Phase 5: Extract the platform

- [ ] Move proven common pieces into shared modules

**Exit:** A third workflow is noticeably faster to build.

## Phase 6: Client operations

- [ ] Repeatable deployments, updates, monitoring, and support

**Exit:** A new client needs configuration, not new code.

## Deferred

Kubernetes, microservices, multi-agent systems, vector databases, a visual
workflow builder, self-service billing, phone calls, and texting. Reconsider one
only when a real client need requires it.
