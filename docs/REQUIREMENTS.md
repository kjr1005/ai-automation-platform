# Requirements

Status: **draft**, to be tested through childcare owner interviews.

- **Confirmed:** decided by the project owner.
- **Assumed:** believed but untested. Interviews may overturn it.
- **Proposed:** a design suggestion that follows from the other two.

## Goal

Reusable business automation, sold first as consulting and implementation for
individual small businesses. Childcare and early learning centers come first; the
core must be able to support other industries later. *(Confirmed)*

We build working solutions first and extract the framework from them
([decision 1](DECISIONS.md)). *(Confirmed)*

## First solution: parent inquiries

- **User:** Director or owner of a childcare center.
- **Problem:** Inquiries wait while staff are with children, and families enroll
  wherever replies first. *(Assumed)*
- **Solution:** Capture each inquiry, summarize it, and draft a reply that asks for
  missing details. The director approves it before it is sent. *(Proposed)*
- **Success:** Faster replies and fewer missed inquiries, measured against the
  center's own numbers from before the pilot. *(Proposed)*

## Functional requirements for version 1

All are *Proposed* unless marked otherwise.

| ID | Requirement |
|---|---|
| F1 | Accept inquiries from a web form first, then from email |
| F2 | Save every inquiry before processing it |
| F3 | Detect repeated submissions of the same inquiry |
| F4 | Validate and normalize fields, and list what is missing |
| F5 | Use AI to extract details, summarize, and draft a reply |
| F6 | Let authorized staff approve, edit and approve, or reject a draft |
| F7 | Never send an outbound message without approval *(Confirmed)* |
| F8 | Send exactly the text that was approved, and record the outcome |
| F9 | Show staff anything that failed or needs a decision |
| F10 | Record each state change with its time, cause, and actor |
| F11 | Set templates, approvers, and center details through configuration |
| F12 | Pass every channel through the same intake, rules, workflow, and approvals *(Confirmed)* |

## Nonfunctional requirements

| Area | Requirement | Status |
|---|---|---|
| Security | Follow [SECURITY.md](../SECURITY.md); treat childcare data as sensitive | Confirmed |
| Isolation | One client's data is never reachable from another's deployment | Confirmed |
| Reliability | An AI or email outage never loses an inquiry | Proposed |
| Testability | Business rules are tested without calling the AI provider | Confirmed |
| Quality | Type hints everywhere; unit and integration tests | Confirmed |
| Cost | About $50-100 a month for one client; flexible if justified | Confirmed |
| Usability | Reviewing a draft works well on a phone | Assumed |

## Scope

The original brief describes nine component areas. This is how they are phased.

| Area | Version 1 | Later, when a client needs it |
|---|---|---|
| Intake | One form, email | Voice, outside APIs, customer portal, form builder |
| Data | Contacts, requests, messages | Employees, tasks, documents, transactions |
| Workflow | One workflow, states, retries | More workflows, timeouts, schedules |
| Business logic | Validation, missing details | Tuition, capacity, eligibility |
| AI | Extract, summarize, draft | Other uses, other providers |
| Approval | Approve, edit, reject | Escalation, multiple approvers |
| Communication | Email reply, staff alert | Follow-ups, texting |
| Integrations | Email | Accounting, CRM, scheduling, payments |
| Monitoring | Logs, health check, audit log | Dashboards and analytics |

### Out of scope for version 1

- Enrollment decisions, tuition calculation, waitlists, and capacity
- Document collection, billing, payments, and staff scheduling
- Medical, custody, or subsidy information
- Voice, which is designed for in [CHANNELS.md](CHANNELS.md) and planned for Phase 4
- Customer portal, public API, and texting
- Multi-tenant SaaS, self-service signup, and a visual workflow builder

## Assumptions to test

1. Centers lose enrollments to slow or missed replies.
2. Enough inquiries arrive by web form or email. **If most are phone calls or
   walk-ins, version 1 needs to be rethought**, and voicemail intake may need to come
   sooner.
3. Directors will review drafts promptly.
4. Their existing software (such as brightwheel, Procare, or LineLeader) does not
   already solve this well enough. **This is the largest market risk.**
5. Centers will pay for setup plus ongoing support.

## Interview questions

Talk to three to five owners or directors. Ask about what they do now, not whether
they like the idea.

1. How do new families usually contact you, and how many do each month? How many of
   those are phone calls, and how many go to voicemail?
2. What happens when one arrives while you're busy?
3. Think of the last family you lost touch with. What happened?
4. Walk me through the steps from first contact to a child's first day.
5. Which software do you use? What do you still do by hand or in spreadsheets?
6. Which administrative task takes the most time each week?
7. What have you already tried or paid for?

Keep names and contact details out of this repository when recording findings.
