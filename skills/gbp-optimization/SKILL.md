---
name: gbp-optimization
description: Audits and optimizes a client's Google Business Profile (business name, primary and secondary categories, description, services, products, attributes, hours, photos, posts, booking links) to boost local discovery and Map Pack visibility, and drafts ready-to-paste copy. Use when the user asks to optimize, audit or set up a Google Business Profile / GBP / Google Maps listing, improve Map Pack visibility, or write GBP posts or descriptions.
argument-hint: "[client] [audit | posts | description | full]"
---

# Google Business Profile optimization

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: public business name, primary/secondary categories, business type (storefront/SAB), NAP, hours, GBP link, services with priorities, service area, USPs, brand voice, languages, top competitors. Ask only for what is missing.

## Workflow

1. **Collect the current state.** Open the GBP / Maps link with WebFetch if it is reachable. If not, ask the user to paste the profile fields or a screenshot. Record: name, categories, description, services, products, attributes, hours, photo count, latest post date, rating, review count, Q&A / booking links.
2. **Benchmark categories.** Check the primary and secondary categories of the top 3 competitors from the profile (WebSearch / Maps). The primary category is the strongest relevance signal: recommend the most specific one that matches the client's main service.
3. **Score each element** Good / Fix / Missing against these checks:
   - Name matches signage exactly, no added keywords or cities (guideline risk).
   - Primary category is the most specific fit; secondary categories cover every real service line.
   - Description uses the full allowed length well, leads with the main service and city, contains no URLs, phone numbers or promotions.
   - Every priority service is listed under Services with a short description.
   - Hours and holiday hours are complete; SAB has a service area and no public address.
   - Attributes relevant to the category are set (accessibility, payments, women-owned, etc.).
   - Photos: logo, cover, exterior, interior, team, work samples; recent uploads.
   - Posts: at least one in the last 30 days.
   - Website link points to the matching landing page; booking / appointment link set where relevant.
   - NAP matches the canonical NAP in the profile.
4. **Draft the fixes**: a new description, service descriptions, 4 GBP posts (offer, update, event or tip, social proof) with a call to action, a photo shot list, and 5 FAQ-style questions with answers the client can add to the website.
5. For a scored five-check audit (missing services, primary category, review gaps, competitors, call blockers), a prospect audit before a sales call, or the data for a client-facing report, use `/pinwright:gbp-audit`; it reuses this step's drafting rules for its fixes.
6. For the numbers behind "views but no calls", posts drafted from the client's photo folder and a posting calendar, hand over to `/pinwright:gbp-conversion`.
7. Save and report. Do not edit the live profile. If the user asks you to apply changes and a GBP tool is connected, show each change and wait for a yes per change (see conventions §4).

## Output template

```
# GBP audit — {{business}} — {{date}}
Summary: {{done}} | Top 3 actions: {{1,2,3}} | Needs client: {{access, photos...}}

## Scorecard
| Element | Current | Status | Recommended change |

## Category plan
Primary: ... (why) | Secondary: ... | Competitor categories seen: ...

## Ready-to-paste copy
### Description
### Services
### Posts (4)
### Photo shot list
### FAQ for website

## Guideline risks found
```
