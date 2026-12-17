---
name: gbp-conversion
description: Turns Google Business Profile views into calls and bookings for a local client. Syncs the website's services and pages with the GBP (categories, services, description, links), diagnoses "call leaks" (why views don't become calls, website clicks or direction requests), picks photos from an image folder and drafts GBP posts with a call to action, and plans a posting and fix calendar. Drafts only; publishing needs an explicit yes per post, with a manual-paste pack when there is no API access. Use when the user asks why a GBP gets views but no calls, wants more calls or bookings from Google Maps, asks for GBP posts from a photo folder, a GBP posting calendar, a website vs GBP sync, or a GBP conversion audit.
argument-hint: "[client] [sync | leaks | posts <image-folder> | calendar | publish | full]"
---

# GBP conversion: views → calls

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile. Read `${CLAUDE_PLUGIN_ROOT}/skills/gbp-conversion/references/gbp-api-notes.md` before any step that uses GBP data or publishes.

**Needs from profile**: public business name, primary/secondary categories, business type (storefront / SAB), canonical NAP incl. tracking numbers in use, hours, GBP link, GBP access level, website URL, priority services with landing page URLs, service area, booking / appointment link, main goal (calls, bookings, walk-ins, form leads), brand voice, languages, photo folder for posts. Ask only for what is missing.

Default mode is `full` (sync → leaks → posts → calendar). `publish` is never part of `full`; it runs only when the user asks for it.

Skip `sync` and `leaks` checks already covered by a `gbp-optimization` or `audit` output from the last 30 days: read that file and reuse its findings, citing the file.

## 1. Sync — website ↔ GBP

1. Fetch the homepage, the services / menu page and each priority service landing page (WebFetch or a connected crawler). Record every service the site offers, its page URL, prices or ranges shown, the phone number shown, hours and booking links.
2. Collect the GBP state: from a connected GBP tool if available; else WebFetch the Maps link; else ask the user to paste the profile fields or a screenshot.
3. Build a mismatch table, each row with evidence:
   - Service on the site but missing from GBP Services (and the reverse).
   - Service with no matching secondary category, or a category with no page on the site.
   - GBP website link pointing at the homepage when a better landing page exists (for example a UTM-tagged service page).
   - Phone, hours or address on the site differ from GBP or from the canonical NAP.
   - Description does not name the main service and area, or names services the site does not offer.
4. Draft the fixes as ready-to-paste text (services list, service descriptions, description, link changes). Do not change the live profile here.

## 2. Leaks — why views don't become actions

1. **Get the numbers** for the last 28 or 90 days and the same period before it. Sources in this order: a connected GBP Performance tool; the GBP "Performance" screen the user pastes or exports; nothing (then run the checklist without the funnel and say so).
   Record: impressions (Search + Maps, mobile + desktop), calls (call clicks), website clicks, direction requests, bookings, messages.
2. **Funnel maths**: actions ÷ impressions, calls ÷ impressions, and each action's share of the total. Compare with the previous period and with the client's main goal. There is no official benchmark: compare the client with its own history and with what competitors visibly offer, and say so.
3. **Leak checklist** — mark each `Leak`, `OK` or `Not verified`, with evidence:
   | # | Leak | Check |
   |---|------|-------|
   | 1 | Phone | Missing, wrong, a tracking number that differs from site / citations without a plan, or a number that rings out after hours |
   | 2 | Hours | Missing, wrong, closed at the times people search (evenings, weekends), no holiday hours, "Open 24 hours" when not true |
   | 3 | Booking path | No booking / appointment link when the goal is bookings; link broken or going to a generic page |
   | 4 | Website link | Goes to the homepage, not the matching service page; landing page has no click-to-call or booking button above the fold on mobile |
   | 5 | Category / service fit | Primary category is not the service people want; key services missing (users don't see what they came for) |
   | 6 | Description and CTA | No clear offer, no reason to call now (same-day, free quote, emergency), promotional text that breaks the guidelines |
   | 7 | Photos | Low count vs top 3 competitors, none added in 90 days, no real work / team / exterior photos, only stock or logos |
   | 8 | Posts | None in the last 30 days, no CTA buttons on posts |
   | 9 | Reviews | Rating or count well below the Map Pack competitors, no recent reviews, unanswered reviews (especially negative ones) |
   | 10 | Trust signals | Attributes not set, unanswered customer questions shown on the profile, no prices or ranges where competitors show them |
   | 11 | NAP mismatch | Name, address or phone differs between GBP, site, schema and top citations (link to `/pinwright:citations-nap` for the cleanup) |
   | 12 | Action mix | Many direction requests but few calls (SAB showing an address? hours?), many website clicks but few leads (landing page problem, link to `/pinwright:semantic-page-audit`) |
4. Rank the leaks by likely lost calls ÷ effort and give the top 3 with the exact fix and the Pinwright skill that does it.

## 3. Posts — from an image folder

1. **Find the images.** Use the folder the user gave (argument or profile). List `.jpg`, `.jpeg` and `.png` files with Glob. Read each image to see what it shows; use the file name as a hint only. Skip and list anything that is not usable:
   - Outside Google's photo rules for profiles (JPG or PNG, 10 KB to 5 MB, at least 250×250 px; 720×720 px recommended). Check size with `ls -l` / `file` where you can; otherwise mark `Not verified`.
   - Stock-looking, mostly text, blurry, or a logo only.
   - Shows customers' faces, homes, number plates or medical details without a note that consent exists. Ask before using these.
2. **Match** each usable image to a priority service and, if visible, an area. Check `outputs/gbp-conversion/post-log.csv` and do not reuse an image posted in the last 90 days.
3. **Draft one post per chosen image** (default 4, at most 8 per run), in the client's voice and language:
   - One idea per post: a job just done, a tip, an offer, an event, social proof (quote a real review only if the user pasted it).
   - First sentence names the service and the area naturally; no keyword stuffing, no phone number or URL in the text (the button carries it).
   - Under 1,500 characters (Google's post limit); keep it short enough to read on a phone.
   - A call-to-action button that fits the goal: `CALL` for calls, `BOOK` for bookings, `LEARN_MORE` / `ORDER` / `SIGN_UP` with the matching landing page URL (UTM-tagged, e.g. `?utm_source=google&utm_medium=gbp&utm_campaign=post`).
   - Offers need real terms from the client; never invent a discount.
4. Append each drafted post to `outputs/gbp-conversion/post-log.csv` with status `draft`:
   `date,image_file,service,area,post_type,cta,landing_url,status,published_url`

## 4. Calendar — posts and fixes

Plan 4 or 8 weeks (ask if not given; default 4):

- 1-2 posts a week, rotating post types and services, priority-1 services most often, seasonal and local events from the profile.
- The leak fixes from step 2 placed in the first two weeks, biggest first, each with an owner (agency / client) and what the client must provide (photos, offer terms, booking link).
- A review request push timed after busy job days (link to `/pinwright:review-campaigns`).
- A check-in date: re-pull the numbers from step 2 after 28 days and compare.

Save as a table: `| Week | Date | Type (post / fix / review / check) | Service | Image | Status |`. The calendar is a plan: Pinwright does not run in the background or publish on a date by itself. Say so, and suggest the user's own scheduler (the GBP dashboard, a social scheduler, or a scheduled task they set up) if they want posts to go out on the dates.

## 5. Publish — only on an explicit yes

Never publish as part of `full`, and never on a general "go ahead" given earlier. For each post:

1. Show the exact post: text, button type and URL, image file, the profile it goes to.
2. Ask "Publish this post to {{business}}'s profile now?" and wait for yes for that post.
3. **With a connected GBP tool or API access** (see the notes): the API needs the image at a public HTTPS URL. If the image is only local, ask where to host it (the client's website media library is best). Do not upload it anywhere without a yes for that upload. Then publish, read the post back, and update the log row to `published` with the link.
4. **Without API access** (the usual case): give the manual-paste pack instead — post text, button choice and URL, the image file path, and the steps: Google Search or Maps → the profile → "Add update" → paste → add photo → add button → Post. Log the row as `ready-to-paste`.

## Output

Save `pinwright-clients/<slug>/outputs/gbp-conversion/<YYYY-MM-DD>-<mode>.md`:

```
# GBP conversion — {{business}} — {{date}}
Summary: {{done}} | Top 3 actions: {{1,2,3}} | Needs client: {{photos, offer terms, access...}}

## Funnel (source, period)
| Metric | This period | Previous | Change |
## Call leaks (ranked)
| # | Leak | Evidence | Fix | Skill |
## Website ↔ GBP sync
| Item | Website | GBP | Fix |
## Posts (drafts)
### Post 1 — {{service}} — image: {{file}}
Text: ... | Button: CALL / BOOK / LEARN_MORE → {{url}}
## Calendar
| Week | Date | Type | Service | Image | Status |
## Skipped images and why
## Not verified / data needed
```
