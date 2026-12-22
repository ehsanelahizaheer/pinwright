---
name: gbp-audit
description: Scores a Google Business Profile on five checks (missing services, primary category, review gaps, competitors, call blockers) plus a "what customers see" health card (rating, open now, call button, services listed, reviews replied, photos fresh), then builds a ranked optimize plan with ready-to-paste fixes. Works for signed clients and for prospects from just a business name and city, and saves the data the pitch-report skill turns into a client-facing report. Use when the user asks for a GBP audit, a Google Maps profile check, why a profile gets no calls, a prospect audit before a sales call, or a quick GBP score for a local business.
argument-hint: '[client | "Business name, City"] [--prospect] [--fix]'
---

# GBP audit: five checks and an optimize plan

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client (§2) or set up a prospect (step 0).

**Needs from profile**: public business name, city / service area, business type (storefront / SAB), GBP / Maps link, website, primary and secondary categories, priority services with landing pages, canonical phone, hours, top 3 competitors, main keyword (service + city), main goal. For a prospect, only name, city, main service and the GBP link or a screenshot are required; find the rest.

This skill audits and drafts. It never edits a live profile, replies to reviews or contacts anyone (conventions §4).

## 0. Prospect mode

Use it when the argument is a business that has no folder in `pinwright-clients/`, or with `--prospect`.

1. Ask in one message only for what you do not have: business name, city, main service, GBP / Maps link (or a screenshot of the profile), website, and up to 3 competitors (optional, you can find them).
2. Create `pinwright-clients/<slug>/profile.md` from `${CLAUDE_PLUGIN_ROOT}/skills/client-intake/references/profile-template.md`, fill what you know and set `Intake status: prospect`. Do not change `_active` unless the user asks.
3. A prospect is not a client yet: use only public information and what the user gives you. Run the full intake later if they sign.

## 1. Snapshot — what customers see

Collect the profile as a customer sees it on Google Maps. Sources in this order: a connected GBP or local SEO tool; WebFetch of the Maps link or a Google search for "name city"; a screenshot or pasted fields from the user. Maps pages often do not load for WebFetch: if the key fields are missing, ask for a screenshot instead of guessing.

Record, each with source and date: business name as shown, rating and review count, primary category (and secondaries if visible), open now / hours, phone and whether a CALL button shows, services listed (count and names), the latest 10 reviews (date, stars, owner reply yes/no), photo count and date of the newest owner photo, latest post date, website link target, booking link, attributes, "temporarily closed" or "permanently closed" labels.

Build the **health card** — six badges, each `Pass`, `Fix` or `Missing`:

| Badge           | Pass when                                                                                            |
| --------------- | ---------------------------------------------------------------------------------------------------- |
| Rating          | 4.5 or higher and at least the Map Pack median review count; `Fix` if below either                   |
| Open now        | Hours are set, match the website, cover evenings or weekends when competitors do, holiday hours set  |
| CALL NOW        | A local phone number shows and matches the website and canonical NAP                                 |
| Services listed | Every priority service is listed in GBP Services                                                     |
| Reviews replied | The owner replied to at least 8 of the latest 10 reviews, and to every review of 3 stars or fewer    |
| Photos fresh    | An owner photo was added in the last 30 days and the profile has real work, team and exterior photos |

## 2. The five checks (20 points each, 100 total)

Score each check 0-20 using its rubric. Every finding needs evidence (URL or screenshot, what you saw, date). Mark anything you could not see as `Not verified` and score it 10 (neutral), not 0 or 20, and say so.

### Check 1 — Missing services

1. List every service the business offers: website service pages and menus (WebFetch), the profile's priority services, and services competitors list for the same category.
2. Compare with GBP Services. List each service that is on the website or offered but missing from GBP, and each GBP service with no page on the site.
3. Flag services customers search for (from `/pinwright:local-keywords` output if present, else competitor profiles) that the business offers but does not show anywhere.

Rubric: 20 = every priority service listed with a description; 15 = all listed, descriptions missing; 10 = 1-2 priority services missing; 5 = 3+ missing; 0 = no services listed.

### Check 2 — Primary category

1. Find the primary category of the top 3 Map Pack results for the main keyword + city (WebSearch, a local rank tool, or screenshots).
2. Decide the most specific category that matches the service that brings the most revenue (for example "Emergency plumber" or "Cosmetic dentist" over "Plumber" or "Dentist" only when that is truly the main service).
3. Check that secondary categories cover the other real service lines, and that no category describes a service the business does not offer.

Rubric: 20 = primary is the most specific fit and secondaries cover all lines; 15 = primary right, secondaries incomplete; 10 = primary is too broad; 5 = primary is wrong for the main service; 0 = primary does not match the business.

Category changes can trigger a profile re-verification: say so in the fix.

### Check 3 — Review gaps

1. Compare the client's rating and review count with each Map Pack competitor and with the median and the leader.
2. Count reviews in the last 90 days (from visible dates) for the client and, where visible, the competitors.
3. Owner reply rate on the latest 10 reviews; list unanswered reviews of 3 stars or fewer.
4. Note whether reviews mention the priority services and the area (customers' own words, never written for them).
5. Set a monthly review target that closes the gap to the Map Pack median in 6-12 months at a steady pace.

Rubric: start at 20; minus 5 if the count is below the Map Pack median, minus 5 if no review in the last 30 days, minus 5 if the reply rate is under 80% or any low review is unanswered, minus 5 if the rating is under 4.3. Minimum 0.

### Check 4 — Competitors

1. Take the top 3 Map Pack results for the main keyword + city (plus up to 2 named competitors from the profile).
2. For each, record rating, review count, primary category, services listed (count), photo count or freshness, last post date, open hours and distance from the searched area if known.
3. Mark where the client leads, trails or is level, and name the one gap that most explains why a competitor wins.

Rubric: 20 = the client is in the Map Pack and leads or is level on most signals; 15 = in the Map Pack, trails on 2+ signals; 10 = not in the Map Pack, trails on 1-2 signals; 5 = not in the Map Pack, trails on most signals; 0 = not found for the main keyword at all.

Rankings checked from this environment are not localised (conventions §3): label them indicative.

### Check 5 — Call blockers

Check each, `Blocker`, `OK` or `Not verified`:

1. No phone, a wrong phone, or a number that differs from the website and citations.
2. Hours missing or wrong, closed when customers search (evenings, weekends), no holiday hours, a "temporarily closed" label.
3. Website button goes to the homepage instead of the matching service page, or the page has no click-to-call button on mobile.
4. No booking or appointment link when the main goal is bookings.
5. Description gives no reason to call now (same-day, free quote, emergency, price range) or breaks the guidelines (URLs, phone numbers, promotions).
6. No owner photos in 90 days, or only logos and stock.
7. No post in 30 days.
8. Service-area business showing a street address, or a storefront hiding it.
9. Unanswered customer questions or recent unanswered 1-2 star reviews near the top.

If GBP Performance numbers are in the profile or the user gives them, add calls ÷ impressions and actions ÷ impressions for the last 28 or 90 days, and use the leak checklist in `${CLAUDE_PLUGIN_ROOT}/skills/gbp-conversion/SKILL.md` (step 2) instead of repeating it.

Rubric: 20 = no blockers; minus 4 per blocker for items 1-4, minus 2 per blocker for items 5-9. Minimum 0.

### Total and grade

Total = sum of the five checks (0-100). Grade: A 85-100, B 70-84, C 55-69, D 40-54, F under 40. The score is Pinwright's own checklist, not a Google metric: say so wherever the score is shown.

## 3. Optimize — the fix plan

1. Rank every `Fix`, `Missing` and `Blocker` by likely calls gained ÷ effort. Give each: the exact change, who does it (agency / client), what the client must provide, and the Pinwright skill that does it:
   - Services, description, categories, photo list, posts → `/pinwright:gbp-optimization`
   - Call leaks, website ↔ GBP sync, photo posts, calendar → `/pinwright:gbp-conversion`
   - Unanswered reviews → `/pinwright:review-replies`; review target and request templates → `/pinwright:review-campaigns`
   - Competitor deep-dive → `/pinwright:competitor-analysis`; NAP mismatches → `/pinwright:citations-nap`
   - Landing page that does not convert → `/pinwright:semantic-page-audit`; missing area pages → `/pinwright:service-area-pages`
2. Draft ready-to-paste text for the top 3 fixes (for example the missing services with 1-2 line descriptions, the category plan, the new description, the review target). With `--fix`, draft every fix, using the drafting rules in `${CLAUDE_PLUGIN_ROOT}/skills/gbp-optimization/SKILL.md` (step 4).
3. Add a 30-day plan: week 1 call blockers, week 2 services and categories, weeks 3-4 photos, posts and the review push.

## 4. Save

1. Write `pinwright-clients/<slug>/outputs/gbp-audit/<YYYY-MM-DD>-gbp-audit.md` using the template below.
2. Write the same findings as data to `pinwright-clients/<slug>/outputs/gbp-audit/<YYYY-MM-DD>-gbp-audit.json` with the fields `business`, `date`, `score`, `grade`, `health_card`, `checks`, `competitors`, `fixes`, `sources` (see `${CLAUDE_PLUGIN_ROOT}/skills/pitch-report/references/report-data.md` for field shapes). `/pinwright:pitch-report` reads this file.
3. Update `profile.md` with the rating, review count, categories and services you saw, and `Last updated`.
4. Reply with: score and grade, the health card, the top 3 fixes with their skill, what was `Not verified`, the file path, and offer `/pinwright:pitch-report` to turn it into a report the business owner can read.

## Output template

```
# GBP audit — {{business}} — {{date}}
Score: {{x}}/100 ({{grade}}) — Pinwright checklist, not a Google metric
Summary: {{what was checked}} | Top 3 fixes: {{1, 2, 3}} | Needs from client: {{access, photos, offer terms...}}

## What customers see
| Badge | Status | What we saw | Source, date |

## Scores
| Check | Score /20 | One-line reason |
| Missing services | | |
| Primary category | | |
| Review gaps | | |
| Competitors | | |
| Call blockers | | |

## Findings
### 1. Missing services
### 2. Primary category
### 3. Review gaps
### 4. Competitors
| Business | Rating | Reviews | Primary category | Services | Newest photo | Last post |
### 5. Call blockers

## Optimize plan
| # | Fix | Check | Impact | Effort | Owner | Client provides | Skill |

## Ready-to-paste fixes

## 30-day plan

## Not verified / missing information
```
