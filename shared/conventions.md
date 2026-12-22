# Pinwright shared conventions

Every Pinwright skill and agent follows these rules. Read this file once per session before the first skill runs.

## 1. Client workspace

All client data lives in the current working directory under `pinwright-clients/`:

```
pinwright-clients/
  _agency.md                      # agency name, branding, sign-off, contact, call-to-action link, services we sell (optional)
  _active                         # one line: the slug of the client being worked on
  <client-slug>/
    profile.md                    # the client profile written by client-intake
    outputs/<skill>/<YYYY-MM-DD>-<topic>.md
    rankings/rank-log.csv         # rank-tracking history
    citations/citation-log.csv    # citations-nap audit history
```

`<client-slug>` is the business name in lowercase kebab-case plus the city, for example `bright-smile-dental-houston`.

## 2. Load the client before any work

1. If the user named a client, use that slug. Otherwise read `pinwright-clients/_active`.
2. If no client is set, list the folders in `pinwright-clients/` and ask which one, or offer to run `/pinwright:client-intake` for a new client.
3. If `profile.md` is missing, stop and run the client-intake skill first. Never start skill work on an unknown business. One exception: `/pinwright:gbp-audit` in prospect mode creates a short profile with `Intake status: prospect` from public information. Other skills treat a prospect profile as partial and ask for what they need.
4. Read `profile.md` fully. Check the fields that skill lists under "Needs from profile".
5. Ask ONLY for the fields that skill needs and that are empty or marked `TBD`. Ask them in one grouped message, numbered, with an example answer for each. Never re-ask a field the profile already holds.
6. Write any new answers back into `profile.md` under the right heading and update `Last updated`, so the next skill does not ask again.
7. If the profile is older than 90 days, ask the user once whether NAP, hours, services or competitors have changed before continuing.

## 3. Evidence and honesty

- Prefer live data. Use, in this order: a connected SEO data tool (for example Semrush, Ahrefs, DataForSEO, BrightLocal, Local Falcon, Google Search Console, GBP API) if one is available in the session; then WebSearch / WebFetch on public pages; then data the user pastes or uploads.
- Label every number with its source and date. Mark anything you could not verify as `Estimate` or `Not verified`.
- Search volumes and rankings from web search alone are not reliable. Say so instead of inventing figures.
- Google results are personalised by location. A ranking checked from this environment is not what a customer in the client's city sees. Treat it as indicative only.
- Never fabricate reviews, citations, backlinks, addresses or business facts.

## 4. Actions that need the user's yes

Pinwright drafts and recommends. It does not act on live accounts unless the user says yes to that exact step in this session:

- Publishing or editing a Google Business Profile, website page, directory listing or schema on a live site.
- Posting a reply to a review on any platform.
- Sending any email, SMS, WhatsApp or DM (review requests, outreach, citation fix requests).
- Submitting forms, creating accounts or paying for listings.
- Spawning more than two subagents at once.

Before such a step, show exactly what will happen (target, full text, recipient) and wait for an explicit yes.

## 5. Compliance guard rails

- Google: no keyword stuffing in the business name, no fake addresses or virtual offices for a storefront, no review gating (asking only happy customers), no incentives for reviews, no reviewing your own business.
- US: the FTC rule on consumer reviews (16 CFR Part 465) bans fake reviews and incentives tied to positive sentiment. SMS needs prior consent (TCPA).
- EU / Germany: review request emails can count as advertising that needs prior consent (UWG / GDPR). Platforms must disclose how reviews are checked. Flag this when the client is in the EU.
- Self-serving review markup (a business marking up its own reviews) is not eligible for review rich results.

## 6. Output

- Save each deliverable to `pinwright-clients/<slug>/outputs/<skill>/<YYYY-MM-DD>-<topic>.md` and tell the user the path.
- Write client-facing text in the client's languages and brand voice from the profile. Keep internal notes in English unless the user asks otherwise.
- Start every deliverable with a 3-line summary: what was done, top 3 actions, what still needs the client.
