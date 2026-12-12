---
name: competitor-analysis
description: Analyzes a local business's nearby competitors in the Google Map Pack and local organic results — categories, review count and velocity, rating, photos, posts, website pages, citations and links — and identifies the gaps and ranking opportunities the client can win. Use when the user asks for local competitor analysis, who outranks the client on Google Maps, Map Pack comparison, or how to beat a nearby competitor.
argument-hint: "[client] [keyword] [competitors]"
---

# Nearby competitor analysis

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name, GBP link, primary/secondary categories, priority services, main city and areas, top competitors, target keywords (or `/pinwright:local-keywords` output), website. Ask only for what is missing. Ask the user for 3-5 main keywords if none are on file.

## Workflow

1. **Find who competes**: for each main keyword + city, WebSearch to see which businesses appear in the Map Pack and top organic results. Merge with the competitors in the profile. Keep the 3-5 that appear most. Note that results from this environment are not localised to the client's area (conventions §3); prefer a connected local rank tool if available.
2. **Collect for the client and each competitor**:
   - GBP: primary / secondary categories, rating, review count, recent review pace (reviews in the last 90 days if visible), photo count, last post date, attributes, business name (flag keyword-stuffed names; they can be reported through Google's redressal form).
   - Proximity: distance from the main searched area (approx.).
   - Website: page for the service, location pages, title tags, schema present, page speed impressions, content depth.
   - Authority signals: notable citations, local links, press, sponsorships found via search.
3. **Compare** in a table and mark where the client leads, trails or is level.
4. **Find opportunities**: categories competitors use that fit the client, services or areas competitors have pages for and the client does not, review gap and the monthly review pace needed to close it, link sources competitors have, quick wins in GBP.
5. **Prioritise** into Quick wins (this month), Medium (1-3 months) and Long term. Link each to the Pinwright skill that does it.

## Output template

```
# Competitor analysis — {{business}} — {{date}}
Summary: main keyword {{kw}} | biggest gap: {{gap}} | top 3 actions

## Who ranks (as seen {{date}}, not localised unless a tool was used)
| Keyword | Map Pack 1-3 | Client position |

## Head-to-head
| Signal | Client | Comp A | Comp B | Comp C | Gap |

## Opportunities
| Priority | Action | Why (evidence) | Pinwright skill |

## Competitor guideline violations found (optional to report)
```
