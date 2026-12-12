---
name: local-link-building
description: Finds realistic local backlink opportunities for a local business — chambers of commerce, business associations, community and charity sponsorships, local news and blogs, suppliers and partners, schools and events, resource pages — and drafts personalised outreach for each. Drafts only, never sends. Use when the user asks for local link building, local backlinks, link prospects, PR or sponsorship ideas, or outreach emails for a local client.
argument-hint: "[client] [city or niche focus]"
---

# Local link building

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name, city and areas, industry, USPs, local partners / associations / sponsors / suppliers, past press, competitors, website and key pages, budget for sponsorships, brand voice, who outreach comes from. Ask only for what is missing.

## Workflow

1. **Find prospects** with WebSearch, grouped by type:
   - Memberships: chamber of commerce, trade association, BNI / business groups, BBB (US).
   - Relationships: suppliers, manufacturers ("where to buy" pages), partners, clients that list vendors.
   - Community: charities, sports clubs, schools, events, meetups to sponsor or volunteer at.
   - Local media: news sites, local blogs, podcasts, "best of [city]" lists, community calendars.
   - Resource pages: "[city] resources", "moving to [city]", "[service] guide" pages.
   - Competitor links: links the competitors have that the client could also earn (use a connected backlink tool if available).
2. **Qualify** each: relevant to the area or industry, real site with real traffic signs, not a link farm or paid-link network. Skip anything that sells dofollow links (Google spam policy risk).
3. **Score** Impact (1-3) × Ease (1-3) and note cost (free / membership fee / sponsorship).
4. **Pick a link-worthy angle** per prospect: local data or survey, a guide, scholarship only if genuine, expert quote, event, case study.
5. **Draft outreach** for the top 10: short, personal, references something specific on their site, clear ask, in the client's language and voice. Include one follow-up.

Never send outreach. Sending requires an explicit yes per message (conventions §4).

## Output template

```
# Local link plan — {{business}} — {{date}}
Summary: {{n}} prospects | top 10 drafted | est. cost {{range}}

| # | Prospect | URL | Type | Angle | Impact | Ease | Cost | Contact page |

## Outreach drafts
### {{Prospect}}
Subject:
Body:
Follow-up (day 7):

## Content assets to create to earn links
```
