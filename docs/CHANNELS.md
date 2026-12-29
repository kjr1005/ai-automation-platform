# Interaction Channels

Status: the shared intake path is **confirmed**. The voice design is **proposed**, and
no voice feature will be built until the web workflow has been proven.

## Principle

A channel translates between the outside world and the application. It holds no
business rules, so every channel gets the same validation, workflow, and approvals.

```
Web form ──────┐
Email ─────────┤                ┌─ submit a request ─┐
Voice (later) ─┼─> Application ─┤                    ├─> Rules, workflow,
Outside API ───┤    services    └─ act on a request ─┘   approvals, audit log
Staff pages ───┘
```

"Application services" are ordinary Python functions in `core`. They are the unified
layer every channel uses. Web and staff pages call them directly; only outside systems
need HTTP. Making our own pages call an HTTP API would add work and failure points
without adding safety.

## Channels

| Channel | May do | When |
|---|---|---|
| Web form | Submit a request | Version 1, first |
| Staff pages | Review, edit, approve, reject, resolve | Version 1 |
| Email | Submit a request | Version 1, after the web form |
| Voice | Submit a request; ask for a person | Phase 4 |
| Outside API | Submit a request, with its own credentials | When an integration needs it |
| Customer portal | View and update their own requests | Later; needs customer login |

Permissions belong to the service, not the channel. Adding a channel never grants a
new way around an approval.

## Common intake format

Each channel converts its input into one typed structure:

| Field | Notes |
|---|---|
| `channel` | Web, email, voice, or API |
| `submission_id` | From the form, email, call, or API caller; blocks duplicates |
| `received_at` | With time zone |
| `contact` | Name, email, phone; at least one way to reply is needed |
| `original_text` | Message text or call transcript |
| `details` | Industry fields, validated by the industry module |

Missing details are normal and handled by the workflow. An input with no way to reply
is still saved, then goes to `needs_attention`.

## Voice

### How it fits

```
Caller <─> Voice provider <─> Voice adapter ─> Application services
                                    │
                                    └─> Handoff to a person, or voicemail
```

The adapter turns provider events into our own types. Core never sees provider names or
formats, so changing provider means writing a new adapter.

| Need | Approach |
|---|---|
| Speech recognition and speech output | The voice provider, behind the adapter |
| Understanding and extraction | AI output validated against the same industry fields as other channels |
| Conversation context | A call record with ordered turns, kept separate from workflow state |
| Actions | A short list of permitted service calls, checked by code |
| Human handoff | Transfer the call; if nobody answers, take a message |

The AI may *ask* to submit a request or hand off the call. Code decides whether to do
it. The AI cannot approve, send, change workflow state, or look up existing records. A
caller's phone number is not proof of identity.

### Stages

Each stage is useful alone and carries more risk than the one before.

| Stage | What it does | Approval impact |
|---|---|---|
| 1. Voicemail | Transcribe a message and process it like an email | None |
| 2. Live intake | AI answers, asks set questions, and takes details | Needs a decision |
| 3. Outbound calls | AI calls customers | Needs a decision and legal review |

**Start with stage 1.** It tests transcription, phone-based contacts, and demand
without letting an AI talk to parents.

### Rules for a live call

- Say at the start that the caller is speaking to an automated assistant.
- Give only facts the center approved in advance, such as hours and address.
- Never quote tuition, promise a place, or give medical or safety advice.
- Hand off when the caller asks, seems distressed, reports an emergency, or is not
  understood after two attempts.
- If a call drops or a service fails, save what was collected and alert staff.

### What a live call changes technically

- Replies are needed in about a second, so the conversation can't go through the
  background queue. It would probably run as a separate process from the same code.
  Everything after the call uses the normal workflow.
- Callers may not give an email address. The approved reply may need to become a task
  for staff to call back.

### Open decisions

1. **Live speech and human approval.** [Decision 12](DECISIONS.md) requires a person to
   approve every outbound message, but nobody can approve each sentence of a live call.
   Proposed answer: approve the script and facts in advance, and keep approval for
   anything consequential ([decision 22](DECISIONS.md)).
2. **Who runs the AI during a call.** Only our AI module may call the AI provider.
   Some voice products include their own AI, which would bypass its validation, logging,
   and cost limits. Prefer a provider that handles speech and lets us supply the AI.
3. **Call recording and consent.** Rules vary by state. Proposed default: keep the
   transcript for the agreed period and don't keep audio.
4. **Cost.** Voice is usually billed by the minute. Compare prices with expected call
   volume before choosing a provider.

## What we build now for later voice support

- One intake service and one common format
- `channel` and `submission_id` on every request
- Contacts that may have a phone number but no email
- Permission checks inside services rather than in web pages

We do not build a voice interface, call tables, or provider abstraction yet. Designing
those without a real provider would be guesswork.
