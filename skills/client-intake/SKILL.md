---
name: client-intake
description: Sets up or updates a local business client for Pinwright by asking every detail local SEO needs (business name, categories, full NAP, hours, GBP link, services, service areas, competitors, keywords, brand voice, review platforms, website access, citations, goals) and saving a reusable client profile that all other Pinwright skills read. Use when the user adds a new local SEO client, says "new client", "onboard a client", "set up a business", wants to switch the active client, list clients, or update a client's details.
argument-hint: "[new | update <client> | switch <client> | list]"
---

# Client intake

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md` first.

## Modes

- `list`: list folders in `pinwright-clients/` with each profile's business name, city and `Intake status`. Mark the active one.
- `switch <client>`: write the slug to `pinwright-clients/_active` and confirm the business name.
- `update <client>`: load the profile, ask what changed, edit only those fields, update `Last updated`.
- `new` (default): run the interview below.

## Interview (new client)

Ask in rounds. Each round is ONE message with numbered questions and a short example answer for each. Accept "skip" or "TBD" and move on. Never ask more than 10 questions in one round.

1. **Round 1 — Identity and NAP**: public business name exactly as on signage, website URL, GBP or Google Maps link, full address (or "service-area business, no public address"), primary phone, public email, main category / what they do.
2. Before Round 2, if a website or GBP link was given, use WebFetch / WebSearch to pre-fill what you can (categories, hours, services, rating, review count, other phones). Show what you found and ask the user to confirm or correct it, instead of asking those questions blind.
3. **Round 2 — Offer and area**: services with priority 1-3 and landing page URLs, cities / neighbourhoods / postcodes served in priority order, areas not served, hours and holiday hours, USPs, price level.
4. **Round 3 — Market**: target customers, top 3-5 local competitors, seed keywords, keywords to avoid, languages customers search in.
5. **Round 4 — Voice and reviews**: tone, words to use / avoid, who signs review replies, review platforms that matter, how customers can be contacted for review requests and whether they have consent, escalation contact.
6. **Round 5 — Access and goals**: CMS and who edits the site, Search Console / Analytics access, GBP access level, directories already listed on, local partners / associations / sponsors, old names / addresses / phones, main goal and KPIs, report recipient, language and frequency, regulated-industry notes.

If the user is in a hurry, Rounds 1 and 2 are the minimum. Mark the profile `partial` and list what is missing; later skills will ask only for the gaps they need.

## Save

1. Build the slug: business name + city in kebab-case. If the folder exists, ask before overwriting, unless it holds a prospect profile (step 6).
2. Copy `${CLAUDE_PLUGIN_ROOT}/skills/client-intake/references/profile-template.md` to `pinwright-clients/<slug>/profile.md` and fill it. Keep the exact NAP the client uses publicly; this is the canonical NAP every other skill checks against.
3. Create `outputs/`, `rankings/` and `citations/` inside the client folder.
4. Write the slug to `pinwright-clients/_active`.
5. If `pinwright-clients/_agency.md` does not exist, ask once for the agency name, report sign-off and brand colour, and save it. The contact line, logo URL, call-to-action link and services the agency sells (for `/pinwright:pitch-report`) are optional; ask for them only when a pitch report is first made.
6. If the folder already holds a profile with `Intake status: prospect` (made by `/pinwright:gbp-audit`), keep its answers, fill the rest, and change the status to `complete` or `partial`.

## Finish

Reply with: the profile path, a 5-line summary (name, category, city, top service, main goal), what is still `TBD`, and a suggested next step — usually `/pinwright:audit` for a full baseline or `/pinwright:gbp-optimization` if the GBP needs work first.
