# Workflow Engine

This is a **proposed** design. "Engine" means a small amount of shared code, not a
general-purpose workflow product.

## Definitions

A workflow is a Python module containing:

- a name and version
- a list of states
- a table of allowed transitions
- a function for each automated step

Core applies transitions and records them. The industry module supplies the states
and steps. Clients adjust values such as templates and retry limits, not the steps
themselves ([decision 17](DECISIONS.md)).

## Triggers

| Trigger | Version 1 |
|---|---|
| Form submitted or email received | Yes |
| Staff decision | Yes |
| Background step finished or failed | Yes |
| Schedule, such as a follow-up after three days | Later |
| Voicemail or call finished | Later |
| Webhook from another system | Later |

A trigger reports what happened, not which channel it came from. Workflows don't branch
on the channel, except when choosing how to deliver an approved reply.

## Parent inquiry states

```
received ──> drafted ──> approved ──> sending ──> sent
    │           │                        │
    │           └──> rejected            │
    └─────────> needs_attention <────────┘
```

| From | To | Cause |
|---|---|---|
| `received` | `drafted` | Rules and AI finished; output is valid |
| `received` | `needs_attention` | Retries used up, or AI spending limit reached |
| `drafted` | `approved` | Authorized person approves, with or without edits |
| `drafted` | `rejected` | Authorized person rejects |
| `approved` | `sending` | Worker is about to contact the email provider |
| `sending` | `sent` | Provider accepted the message |
| `sending` | `approved` | Provider clearly did not accept it; safe to retry |
| `sending` | `needs_attention` | Outcome unclear, or retries used up |
| `needs_attention` | `received` | Person asks to process it again, if nothing was sent |
| `needs_attention` | `drafted` | Person writes the reply by hand, for normal approval |
| `needs_attention` | `approved` | Person confirms it was not sent and retries |
| `needs_attention` | `sent` | Person confirms it was sent |
| `needs_attention` | `closed` | Person handled it another way |

Any other transition is an error. `sent`, `rejected`, and `closed` are final.

## Applying a transition

In one database transaction:

1. Lock the run, so two processes can't change it at once.
2. Check that the transition is allowed from the current state.
3. Save the new state and an audit event.
4. Queue the next background job.

Because the job queue is also in PostgreSQL, a job can't be queued for a change that
was rolled back, and a saved change can't lose its job.

## Conditions

Conditions are ordinary Python functions with typed inputs, tested without AI. AI
output may be *data* that a condition examines after validation, but AI never picks
the next state.

## Approval

- Only a signed-in user with permission can approve. The server checks this on every
  request, not just when showing the button.
- The approval stores the exact text and recipient. The worker sends only that.
- Changing the text after approval requires a new approval.
- "Request information" is not a separate action in version 1, because the drafted
  reply already asks the parent for missing details.
- Escalation and multiple approvers are deferred.

## Error recovery

| Failure | Response |
|---|---|
| AI provider unavailable | Retry with increasing delays, then `needs_attention` |
| AI response refused, cut off, or invalid | Retry a limited number of times, then `needs_attention` |
| AI spending limit reached | Stop AI calls; `needs_attention` with the original text |
| Same submission received twice | Keep the first; the database rejects the second |
| Job runs twice | The state check makes the second run do nothing |
| Worker stops while processing | A periodic check finds runs that are stuck and requeues them |
| Worker stops while sending | `needs_attention`; **never resend automatically** |

Sending is the one step that can't be made fully safe: the provider may accept a
message just before we lose the connection. The separate `sending` state makes that
uncertainty visible so a person can decide.

Staff are alerted when a run enters `needs_attention`. Nothing should wait there
unseen.

## Versioning

Each run records the workflow version it started with. For small changes, existing
runs continue on the new code. If a change removes or redefines a state, include a
migration for unfinished runs. Running several versions side by side is deferred
until a long-lived workflow needs it.

## When to reconsider

Look at a dedicated workflow system if workflows commonly run for weeks, wait on
several outside events, or need compensating steps across several systems.
