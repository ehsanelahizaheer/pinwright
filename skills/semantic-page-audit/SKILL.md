---
name: semantic-page-audit
description: Scores one page of a local business website against 20 semantic SEO checks in six pillars — Central Entity (one page, one topic), Search Intent (the first line answers "do you do this, do you serve my area, how do I reach you"), Contextual Hierarchy (headings in the order the customer thinks), Contextual Bridges (links to the page the customer needs next), Entity Attribute Value (concrete facts instead of vague claims) and Cost of Retrieval (schema, broken links, image weight, duplicate content) — and drafts the fixes. Use when the user asks for a semantic SEO check, a page or content audit, "why isn't this service page ranking", a homepage or service page review, entity / topical SEO, or wants a page rewritten so it answers the customer faster.
argument-hint: "[client] [page URL] [--fix]"
---

# Semantic page audit

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: website URL, primary GBP category, priority services with their landing page URLs, main city and service areas, canonical NAP, business type (storefront / SAB), USPs, brand voice, languages. Ask only for what is missing. If the user gave no page, audit the homepage and the page for the #1 priority service.

One page is audited at a time. A page is judged against **its own** topic: a homepage's central entity is the business, a service page's is that service, a service-area page's is that service in that area.

## Why these checks matter for local SEO

A local page has two readers: Google, which has to work out what the page is about and which business and area it belongs to, and a customer with a problem who wants three answers fast. Each pillar below serves both. Score from what is visible on the page, never from what the business says about itself.

## Workflow

1. **Fetch the page** with WebFetch (and a connected crawler or SEO tool if one is available). Record: title tag, meta description, H1-H3 outline in order, the first 2 sentences of visible copy, internal and external links with anchor text, JSON-LD blocks, images (file names, alt text, and size or weight if a tool reports it), NAP shown on the page.
2. **Fetch the context**: the client's GBP (from the profile link) and 3-5 internal pages this page links to or should link to, so central entity, NAP and facts can be cross-checked.
3. **Score all 20 checks** below. Each check is `Pass` (1), `Partial` (0.5) or `Fail` (0), with one line of evidence (quote, heading or URL). If a check cannot be verified from this environment, mark it `Not verified`, leave it out of the denominator and say what tool would settle it.
4. **Score each pillar** as a percentage (points ÷ verified checks) and the page overall (points ÷ all verified checks). Do not compare this score with scores from other tools: it is Pinwright's own checklist.
5. **Order the fixes** by pillar order (Central Entity and Search Intent first, Cost of Retrieval last): a fast page about the wrong thing still loses.
6. **With `--fix`** (or when the user asks), draft the fixes: a new first line, a reordered heading outline, the vague sentences rewritten with real facts (ask the user for any fact you do not have; never invent one), the links to add with anchor text, and the technical tickets. Drafts only — editing the live site needs an explicit yes (conventions §4).

## The 20 checks

### 1. Central Entity — one page, one topic (4 checks)

1. **One stated topic**: the title tag, H1 and URL name the same single topic (for a service page: the service; for a service-area page: the service + the area).
2. **Every section serves that topic**: no H2 section drifts into a different service or a general company story. List off-topic sections and where they belong instead.
3. **Matches the business entity**: the page's topic fits the client's GBP primary or secondary categories and services. A page about a service the GBP does not list weakens the link between site and profile — flag it, and suggest adding the service to the GBP if the client really offers it.
4. **No competing page**: no other page on the site targets the same topic and area (check the site's title tags or `site:` search, and `/pinwright:local-keywords` output if present). Name the cannibalising URL.

### 2. Search Intent — answer in the first line (3 checks)

5. **What**: the first sentence (or the H1 + first sentence together) says what the business does for this problem, in the customer's words.
6. **Where**: the first lines name the city or area served. For an SAB, the area — never an invented street address.
7. **How to reach**: the canonical phone (click-to-call on mobile) or a booking link is visible before the first scroll, and matches the profile NAP.

### 3. Contextual Hierarchy — headings in the order the customer thinks (3 checks)

8. **Customer order**: H2s follow the customer's question order. For most local services: the problem → how it gets fixed → what it costs → how long it takes → why this business → FAQ. For emergency services, "how fast can you come" moves up to second.
9. **Clean outline**: one H1; H2/H3 nest logically; no heading is used only for styling; headings are questions or plain statements, not slogans.
10. **Questions answered under their heading**: each heading is answered directly in the first sentence below it, not three paragraphs later.

### 4. Contextual Bridges — link to the page they need next (3 checks)

11. **Next-step links**: the page links to the page the customer most likely needs next (for example "signs of a roof leak" → "roof leak repair"; a service page → booking or the matching service-area page).
12. **Descriptive anchors**: link text names the destination topic ("roof leak repair in Dallas"), not "click here" or "learn more".
13. **Linked back**: at least one relevant page (a hub, the homepage or a related service) links _to_ this page, so it is not an orphan. Note how many clicks it is from the homepage.

### 5. Entity Attribute Value — real information, not claims (4 checks)

14. **Concrete attributes**: the page states real facts about the service — what exactly is done, materials or methods, brands, areas, response time, warranty, licences, years — e.g. "we repair shingle and metal roofs in Dallas" instead of "we provide the best service". Quote each vague claim you find.
15. **Numbers where customers expect them**: price range or "from" price, time to complete, coverage area, opening hours — where the client allows publishing them. If they do not, say so in the report rather than marking a fail.
16. **Facts are consistent**: NAP, hours, services and areas on the page match the profile, the GBP and the JSON-LD. List every mismatch with both values.
17. **Proof**: at least one piece of real local evidence — a named project, a photo of real work, a local review quoted with permission, a licence number. No fabricated testimonials (conventions §3).

### 6. Cost of Retrieval — technical work comes last (3 checks)

18. **Structured data**: valid `LocalBusiness` (most specific subtype) JSON-LD on the homepage / contact page, or `Service` + `areaServed` on service pages, matching the visible NAP. Use `/pinwright:local-schema` to build or fix it.
19. **No broken paths**: sample every internal link and up to 20 external links on the page; list any 4xx/5xx or redirect chains. Check the page is indexable (no `noindex`, a self-referencing or correct canonical).
20. **Light and unique**: no obviously heavy images (if a PageSpeed Insights / Lighthouse tool is connected, report LCP and image savings; otherwise mark weight `Not verified` and list images without size or modern format hints), and no copy duplicated from other pages on the site — the classic case is service-area pages with only the city swapped. Quote the duplicated passage and the other URL.

## Where to start

If the user asks where to begin, start with the homepage: Central Entity and Search Intent first (checks 1-7). Those decide whether Google and the customer understand the page at all; the rest gets easier once they pass.

## Output template

```
# Semantic page audit — {{business}} — {{page URL}} — {{date}}
Summary: overall {{x}}% ({{points}}/{{verified}} checks, {{n}} not verified) | Top 3 fixes | Needs from client: {{facts / approvals}}

## Pillar scores
| Pillar | Checks | Score | Weakest check |
| Central Entity | 1-4 | {{%}} | |
| Search Intent | 5-7 | {{%}} | |
| Contextual Hierarchy | 8-10 | {{%}} | |
| Contextual Bridges | 11-13 | {{%}} | |
| Entity Attribute Value | 14-17 | {{%}} | |
| Cost of Retrieval | 18-20 | {{%}} | |

## Checks
| # | Check | Result | Evidence |

## Fixes in order
| # | Fix | Pillar | Effort | Pinwright skill (if any) |

## Drafts (--fix)
First line: | Heading outline: | Fact rewrites (before → after): | Links to add (anchor → URL): | Technical tickets:
```

Save to `pinwright-clients/<slug>/outputs/semantic-page-audit/<YYYY-MM-DD>-<page-slug>.md`.
