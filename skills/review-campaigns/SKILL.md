---
name: review-campaigns
description: Designs a compliant review generation campaign for a local business — when and how to ask, direct Google review link and QR code plan, email / SMS / WhatsApp / in-person request templates, follow-ups, staff script and monthly review target — without review gating or incentives. Drafts only, never sends. Use when the user asks to get more reviews, more 5-star reviews, a review request campaign, review invite templates, or a review QR code for a client.
argument-hint: "[client] [channel: email | sms | whatsapp | in-person | all]"
---

# Review generation campaign

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name, GBP link or Place ID, review platforms that matter, current rating and count, customer contact channels, consent status, the moment of best customer experience (job done, appointment ended, order delivered), brand voice, languages, who signs, country (for consent rules), competitor review counts (from `/pinwright:competitor-analysis` if present). Ask only for what is missing.

## Workflow

1. **Set the target**: compare the client's count and recent pace with the top competitors; propose a realistic monthly target that closes the gap steadily (steady pace looks natural; sudden spikes look suspicious).
2. **Build the review link**: the GBP "Ask for reviews" share link, or `https://search.google.com/local/writereview?placeid=<PLACE_ID>` if the Place ID is known. Recommend a QR code of that link for counter cards, invoices and vehicles.
3. **Map the touchpoints**: the best moment to ask, the channel, and who asks.
4. **Write the templates** in the client's voice and languages:
   - In-person staff script (2-3 lines).
   - Email request + one reminder after 3-5 days.
   - SMS / WhatsApp request + one reminder (short, with opt-out wording where needed).
   - Printed card / receipt line with QR.
   - Thank-you reply for after the review (feeds `/pinwright:review-replies`).
5. **Compliance check** (must pass before delivery):
   - Ask every customer the same way. No gating (no "happy? review us; unhappy? email us" routing).
   - No discounts, gifts or prize draws for reviews.
   - Messaging only to customers who gave consent; EU/Germany: review emails may count as advertising and need prior consent; US SMS needs prior express consent (TCPA). Flag gaps to the user.
   - Staff and family must not review the business.
6. **Tracking**: a simple monthly log (requests sent, reviews received, rating) and a note to rerun `/pinwright:rank-tracking` monthly to see impact.

Never send messages. Sending, or loading templates into a messaging tool, needs an explicit yes (conventions §4).

## Output template

```
# Review campaign — {{business}} — {{date}}
Summary: now {{rating}}★ / {{count}} | target {{n}}/month | channels {{list}} | compliance: {{pass / gaps}}

## Review link and QR
## Touchpoint plan
| Moment | Channel | Who asks | Template |
## Templates
## Compliance checklist
## Monthly tracker
| Month | Requests sent | New reviews | Avg rating | Notes |
```
