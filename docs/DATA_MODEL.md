# Data Model

This is a **proposed** design. Fields will change as the first workflow is built.

## Core entities

| Entity | Purpose | Key fields |
|---|---|---|
| `User` | A staff member who signs in | Name, email, permissions |
| `Contact` | A person outside the business | Name, email, phone; each may be missing |
| `Request` | Something a contact asked for | Contact, type, channel, submission ID, original text |
| `WorkflowRun` | Progress of one request through a workflow | Request, workflow name and version, state |
| `Approval` | One person's decision | Run, user, decision, exact approved text, time |
| `Message` | One message in or out | Request, direction, recipient, body, delivery status |
| `AuditEvent` | Record of a significant action | Time, actor, action, affected record |

`Request` is deliberately general: a parent inquiry now, perhaps a repair request
for another industry later.

## Relationships

```
Contact 1 ──── * Request 1 ──── * WorkflowRun 1 ──── * Approval * ──── 1 User
                    │ 1
                    ├──── * Message
                    └──── 0..1 ChildcareInquiry   (childcare module)
```

An outbound `Message` also refers to the `Approval` that allowed it.

## Integrity rules

The database enforces these wherever it can, so a code bug can't break them.

- The combination of channel and submission ID is unique, which blocks duplicates.
- An outbound message must have an approval, and an approval can produce only one
  message. Alerts to staff are notifications, not `Message` records.
- The original request text is never edited. Corrections are stored separately.
- Application code only adds audit events. Audit events hold record IDs, not message
  text or contact details.
- Primary keys are UUIDs, so web addresses don't reveal counts and databases could be
  merged later.

## Industry extensions

Each industry module adds ordinary tables linked one-to-one with a core record:

| `ChildcareInquiry` field | Notes |
|---|---|
| `request` | One-to-one link to `Request` |
| `age_range` | A range, not a birth date |
| `desired_start` | Month is enough |
| `schedule` | Full time, part time, or unknown |

In C++ terms, this is composition rather than inheritance: the childcare record holds
a reference to the core one.

| Alternative | Why not |
|---|---|
| One JSON field for all industry data | Weak validation and typing; mistakes surface late |
| Key-value tables | Slow, untyped, and hard to query |
| Adding childcare columns to `Request` | Ties the core to one industry |

A small JSON field is still fine for data we only store and display.

## Clients and tenancy

Each client has a separate database ([decision 9](DECISIONS.md)), so tables have no
tenant column and a forgotten filter can't expose another client's data.

If this becomes a SaaS product, there are two routes:

1. **Automate separate deployments.** No model change; higher cost per client.
2. **Share one database.** Add a tenant column to every table, scope every query, and
   merge the data. This is a substantial project, so do it only when the number of
   clients justifies it.

## Not modeled yet

Employees, tasks, documents, transactions, classrooms, children as separate records,
and calls with their transcripts. Add each when a workflow needs it.

## Retention

Every table with personal data needs a deletion rule before the pilot. Periods will
be agreed with the client. Deleting a request must also delete its messages,
industry record, and approved text.
