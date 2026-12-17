---
name: service-area-pages
description: Plans and writes unique location / service-area landing pages for each city, neighbourhood or suburb a local business serves — with real local proof, internal links, FAQ and matching schema — while avoiding thin doorway pages. Use when the user asks for service area pages, location pages, city pages, neighbourhood pages, "[service] in [city]" pages, or local landing pages for a client.
argument-hint: "[client] [area(s)] [service]"
---

# Service area pages

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: services with priorities and URLs, service areas in priority order, business type, NAP, USPs, brand voice, languages, CMS, existing location pages, keyword clusters (from `/pinwright:local-keywords` output if present). Ask only for what is missing.

For each area, also ask the user for real local proof if the profile lacks it: jobs done or customers served there, local landmarks / roads they work around, a local testimonial, local team member, typical local problems (housing type, climate, regulations). Pages without real local detail become doorway pages; say so and suggest fewer, stronger pages instead.

## Workflow

1. **Choose pages**: one page per area × priority service only where there is search demand and real local proof. Merge low-demand areas into a hub "Areas we serve" page. Check existing pages to avoid duplicating them.
2. **Plan URL and hierarchy**: for example `/service-areas/[city]/` or `/[service]/[city]/`. Each page links to the main service page, the hub page, and 2-3 nearby area pages.
3. **Write each page** (aim for unique content, not a template with the city swapped):
   - Title tag (≤60 chars) and meta description (≤155 chars) with service + area.
   - H1, then a first line that answers the customer at once: what you do, that you serve this area, and how to reach you (phone or booking link).
   - Headings in the customer's order: the problem, how it gets fixed, what it costs, how long it takes. Then services offered in this area, local proof (jobs, photos to add, testimonial), response time / coverage, pricing guidance if the client allows.
   - Local FAQ (3-5 questions real customers in that area ask).
   - Call to action with the canonical phone and booking link.
   - Embedded map suggestion and image alt text ideas.
4. **Schema**: point to `/pinwright:local-schema` or include a `Service` + `areaServed` JSON-LD block.
5. **Quality check** each page against the 20 checks in `${CLAUDE_PLUGIN_ROOT}/skills/semantic-page-audit/SKILL.md` (draft mode: score the draft text, not a live URL), plus: unique wording vs the other pages, no fake addresses (an SAB must not invent a street address per city), NAP matches the profile, no keyword stuffing.

Deliver drafts only. Publishing to the client's CMS needs an explicit yes (conventions §4).

## Output template

```
# Service area pages — {{business}} — {{date}}
Summary: {{n}} pages planned | {{n}} written | Local proof still needed for: {{areas}}

## Page plan
| URL | Area | Service | Target keyword cluster | Local proof available? |

## Page: {{URL}}
Title: | Meta: | H1:
{{body copy}}
FAQ:
Internal links:
Image / alt text ideas:
Schema: (JSON-LD or link to local-schema output)
```
