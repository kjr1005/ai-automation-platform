# Market Research: Childcare Inquiry Software

Checked on 2026-12-28 using public web pages. Features are what vendors claim; none
were tested. "Not found" doesn't prove something doesn't exist.

## Main finding

**A general "never miss an inquiry" product would enter a crowded market.** Major
childcare systems already track inquiries, and some products already use AI to answer
or process calls. Our stronger position is probably custom work around the software a
center already has.

## Products

| Product | Inquiry features | AI for inquiries | API |
|---|---|---|---|
| [brightwheel](https://mybrightwheel.com/crm-and-enrollment-forecasting/) | Website inquiries, pipeline, tour booking, waitlist, email templates | [Assistant](https://mybrightwheel.com/ai-assistant/) answers staff questions; no replies to parents found | No public API found; [one review](https://providers.apievangelist.com/providers/brightwheel/) says there is none |
| [Procare](https://www.procaresoftware.com/blog/how-procare-helps-you-grow-your-child-care-centers-enrollment/) | Tracks leads from inquiry to enrollment | Not found for replies; [RoomRunner](https://www.procaresoftware.com/about-us/press-room/procare-solutions-launches-roomrunner-the-first-ai-powered-enrollment-planning-tool-for-child-care-centers/) uses AI for enrollment planning | [Public documentation](https://api-docs.procareconnect.com/); see below |
| [LineLeader](https://lineleader.com/platform/enroll) | Web forms, voicemail, Facebook, automated follow-up, tour booking | Not found | API access advertised; no public documentation found |
| [IntelliKid](https://www.intellikidsystems.com/) | Lead management, waitlists, enrollment forms | Call AI turns calls into lead profiles | Not checked |
| [illumine](https://illumine.app/blog/ai-enrollment-agent-childcare) | Lead tracking and enrollment | AI answers calls, books tours, and updates records | API access advertised; not checked |

General AI phone services also sell to preschools. For example,
[Frontdesk](https://www.myaifrontdesk.com/pricing) lists call answering from $99 a
month.

## Procare API

The [Procare Connect documentation](https://api-docs.procareconnect.com/) covers
Procare Online customers' own accounts.

- **Can read:** leads, lead status, and lead history, plus rooms, students, contacts,
  staff, and billing.
- **Documented webhooks** cover attendance only, so we would need to check for new
  leads regularly.
- **No documented way to create or update** leads.
- **Still unknown:** cost, how a center gets access, and whether the terms allow a
  consultant to use it on the center's behalf. Ask Procare before planning around it.

This API also exposes children's and billing data. Any use needs a security review,
and we should request the narrowest access available.

## What this means for us

**Weaker ideas**

- Competing on lead tracking, tour booking, or waitlists
- A general AI phone receptionist, which affects the plan for Phase 4
- Anything that depends on a brightwheel API

**More promising ideas, all untested**

1. **Connect tools that don't work together,** such as email, voicemail,
   spreadsheets, and accounting. This suits a consulting business.
2. **Draft personal replies for a director to approve.** The products above mostly
   describe templates, automated campaigns, or AI that speaks directly to parents. This
   may be a real difference, or may show that centers don't ask for it.
3. **Serve centers without this software,** if they have the budget and the need.
4. **Automate a different task** that existing software handles badly.

The shared core supports all four, so the architecture doesn't need to change. The
first workflow might.

## To find out

- Which software do the centers we interview use, and what do they pay?
- Do they use its inquiry features? If not, why not?
- What do they copy by hand from one system to another?
