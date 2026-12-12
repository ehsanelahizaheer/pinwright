---
name: review-replies
description: Writes friendly, on-brand replies to a local business's customer reviews (positive, mixed, negative, fake-looking) in the client's voice and language, with local keywords used naturally and safe handling of complaints. Drafts only, never posts. Use when the user pastes reviews or asks to reply to, respond to or answer Google, Yelp, Facebook, Trustpilot or other reviews for a client.
argument-hint: "[client] [paste reviews or a review link]"
---

# Local review replies

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name, brand voice (tone, words to use / avoid), who signs replies, languages, priority services, city / neighbourhoods, escalation contact, regulated-industry notes. Ask only for what is missing.

## Workflow

1. Get the reviews: the user pastes them, uploads a file, or gives a link you can read. For each, capture reviewer first name, star rating, date, text, and platform.
2. Classify each review: 5★ praise, 4★ praise with a note, mixed 3★, negative 1-2★, suspected fake / not a customer, or legal / health / safety risk.
3. Draft one reply per review following these rules:
   - Open with the reviewer's first name and thanks. Mention one specific detail they wrote.
   - Positive: 2-4 sentences. Naturally mention the service and, at most once, the area (for example "our team in Midtown"). Never stuff keywords.
   - Negative or mixed: apologise for the experience without admitting legal fault, do not argue or reveal private details, offer to take it offline with the escalation contact, keep it under 80 words.
   - Suspected fake: polite, factual note that you cannot find a record of them and an invitation to get in touch. Recommend the user flag it through the platform's report process.
   - Regulated industries (medical, legal, finance): never confirm the person was a patient or client, never mention treatment or case details.
   - Match the review's language. Sign with the name and role from the profile.
4. Give two variants for every negative review (shorter and warmer). Flag any review that needs the owner's personal attention.

Never post replies. If a posting tool is connected and the user asks you to post, show each reply with its target review and wait for a yes (conventions §4).

## Output template

```
# Review replies — {{business}} — {{date}}
Summary: {{n}} reviews | {{n}} need owner attention | {{n}} to report as suspected fake

| # | Platform | Stars | Reviewer | Type | Status |

## Review 1 — {{name}}, {{stars}}★
> {{review text}}
**Reply:** ...
(**Alt reply:** ... for negative)
**Note:** escalate / report / none
```
