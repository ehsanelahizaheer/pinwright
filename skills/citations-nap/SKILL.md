---
name: citations-nap
description: Audits a local business's citations and NAP (name, address, phone) consistency across Google, Apple, Bing, Yelp, Facebook, data aggregators and country or industry directories, finds duplicates and old details, and builds a prioritised fix and new-listing plan with exact correct values. Use when the user asks for a citation audit, NAP cleanup, directory listings, duplicate listings, fixing an old address or phone, or local citation building.
argument-hint: "[client] [audit | build | recheck]"
---

# Citations and NAP cleanup

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: canonical NAP (exact formatting), website, hours, categories, country, business type (SAB hides address), known old names / addresses / phones, directories already listed on, industry. Ask only for what is missing.

## Workflow

1. **Pick the directory set** for the client's country and industry:
   - Core everywhere: Google Business Profile, Apple Business Connect, Bing Places, Facebook, Yelp, Foursquare.
   - US: data aggregators (Data Axle, Neustar Localeze, Foursquare), BBB, Nextdoor, Angi, Yellow Pages, Manta, chamber of commerce.
   - UK: Yell, Thomson Local, Scoot, FreeIndex, Cylex.
   - Germany: Gelbe Seiten, Das Örtliche, Das Telefonbuch, 11880, GoLocal, Cylex, meinestadt.de, Werkenntdenbesten.
   - Industry: for example Healthgrades / Zocdoc / Jameda (medical), Avvo / Justia (legal), Houzz / HomeAdvisor (trades), TripAdvisor (hospitality).
   - Ask before adding paid listings.
2. **Find existing listings**: WebSearch the business name, the phone number (in every format), the current and old addresses, and `site:` searches on the key directories. Use a connected citation tool if available.
3. **Compare each listing to the canonical NAP** field by field: name, street, suite, city, postcode, phone, website URL, categories, hours. Normalise formats (St vs Street) before marking a mismatch; flag only real differences.
4. **Classify** each listing: Correct, Wrong NAP, Old details, Duplicate, Unclaimed, Closed by mistake, Missing (should exist).
5. **Prioritise**: Google duplicates and wrong Google / Apple / Bing data first, then aggregators (they feed many sites), then high-authority directories, then the rest.
6. **Write the fix plan** with the exact values to enter and, for each, how it is fixed (claim and edit, suggest an edit, contact support, aggregator update). Draft any support or removal requests; do not send them (conventions §4).
7. Append results to `pinwright-clients/<slug>/citations/citation-log.csv` (`date,directory,url,status,issue,action,owner`) so `recheck` mode can show progress.

## Output template

```
# Citation & NAP audit — {{business}} — {{date}}
Summary: {{n}} listings checked | {{n}} correct | {{n}} to fix | {{n}} missing | Consistency: {{%}}

## Canonical NAP (use exactly)
## Critical fixes (do first)
| Directory | URL | Problem | Correct value | How to fix |
## Other fixes
## New listings to create (free first)
| Directory | Why | Category to choose | Cost |
## Duplicates to merge or remove
## Draft support / removal messages
```
