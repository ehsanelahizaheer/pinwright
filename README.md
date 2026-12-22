# Pinwright — Local SEO for agencies

**Build once. Put every client on the map.**

Pinwright is a Claude Code plugin for agencies and freelancers who do local SEO for local businesses (dentists, plumbers, salons, restaurants, law firms, trades). You set each client up once with a guided intake; every skill then reads that client profile and only asks for what is still missing.

## What's inside

### Setup

| Command                    | What it does                                                                                                                                                                                                                                        |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/pinwright:client-intake` | Interviews you for every detail local SEO needs (NAP, categories, GBP, services, areas, competitors, keywords, voice, reviews, access, goals) and saves `pinwright-clients/<client>/profile.md`. Also `list`, `switch <client>`, `update <client>`. |

### The 14 local SEO skills

| #   | Command                          | What it does                                                                           |
| --- | -------------------------------- | -------------------------------------------------------------------------------------- |
| 1   | `/pinwright:gbp-optimization`    | Audits the Google Business Profile and drafts description, services, posts, photo list |
| 2   | `/pinwright:review-replies`      | Writes on-brand replies to reviews (drafts only)                                       |
| 3   | `/pinwright:local-keywords`      | "Near me", service + city and neighbourhood keywords, clustered and mapped to pages    |
| 4   | `/pinwright:citations-nap`       | Finds and fixes NAP inconsistencies and missing directory listings                     |
| 5   | `/pinwright:service-area-pages`  | Plans and writes unique location pages per city / neighbourhood                        |
| 6   | `/pinwright:local-schema`        | Generates LocalBusiness JSON-LD and checks existing markup                             |
| 7   | `/pinwright:competitor-analysis` | Map Pack head-to-head with nearby competitors and the gaps to win                      |
| 8   | `/pinwright:local-link-building` | Local link prospects (chamber, sponsors, press, partners) plus outreach drafts         |
| 9   | `/pinwright:review-campaigns`    | Compliant review request campaign: link, QR, templates, targets                        |
| 10  | `/pinwright:rank-tracking`       | Logs Map Pack and local organic rankings over time and explains changes                |
| 11  | `/pinwright:semantic-page-audit` | Scores a page on 20 semantic SEO checks in six pillars and drafts the fixes            |
| 12  | `/pinwright:gbp-conversion`      | Finds why GBP views don't become calls, drafts photo posts from a folder, plans a calendar |
| 13  | `/pinwright:gbp-audit`           | Scores a GBP on five checks plus a "what customers see" card and builds the fix plan; works for prospects too |
| 14  | `/pinwright:pitch-report`        | Turns the audit into a branded report for the business owner (HTML to print as PDF, plus Markdown) that pitches GBP optimization and the add-ons the findings support |

Claude also picks these skills up automatically when you ask in plain words ("reply to these reviews for Bright Smile").

### Agents and workflows

| Name                                                      | What it does                                        |
| --------------------------------------------------------- | --------------------------------------------------- |
| `/pinwright:audit` → `pinwright:local-seo-auditor`        | Full scored baseline audit with a 30/60/90-day plan |
| `pinwright:map-pack-analyst`                              | Rank check + competitor movement + likely causes    |
| `/pinwright:monthly-report` → `pinwright:client-reporter` | Client-friendly monthly report from the saved work  |

## GBP audit and pitch report

`/pinwright:gbp-audit` scores a Google Business Profile out of 100 on five checks, 20 points each:

| Check | What it asks |
| ----- | ------------ |
| Missing services | Is every service on the website listed on the profile? |
| Primary category | Is it the most specific fit, and what do the Map Pack leaders use? |
| Review gaps | Rating, count and recent pace vs the Map Pack, and are reviews answered? |
| Competitors | Where does the business trail the top 3 on the map? |
| Call blockers | Phone, hours, website button, booking link, photos, posts: what stops a call? |

It also fills a "what customers see" card: rating, open now, CALL NOW, services listed, reviews replied, photos fresh. Then it ranks the fixes, drafts the top three and names the skill for each. Give it a business name and city instead of a client to audit a prospect before a sales call (`--prospect`); it saves a short prospect profile.

`/pinwright:pitch-report` turns that audit into a short, branded report the owner can read: score, the card, the five findings in plain words ("what we saw, why it matters, what we will do"), a competitor table, and a plan with GBP optimization as the core offer plus up to three add-ons the findings support (review campaign, citation cleanup, area pages, landing page fixes, rank tracking). It writes self-contained HTML (open it and Print → Save as PDF) and Markdown, in the client's language, right-to-left for Urdu and Arabic. Add your services, prices, logo and booking link to `pinwright-clients/_agency.md`. Every number comes from the audit, and the report never promises rankings. It is a draft: Pinwright does not send it.

## Semantic page audit

`/pinwright:semantic-page-audit` scores one page in the order that matters most:

| Pillar | Checks | What it asks |
| ------ | ------ | ------------ |
| Central Entity | 1-4 | Is the page about one topic, and does it match the GBP categories? |
| Search Intent | 5-7 | Does the first line say what you do, where, and how to reach you? |
| Contextual Hierarchy | 8-10 | Do the headings follow the customer's questions: problem, fix, cost, time? |
| Contextual Bridges | 11-13 | Does it link to the page the customer needs next, and is it linked to? |
| Entity Attribute Value | 14-17 | Real facts ("we repair shingle and metal roofs in Dallas"), not "best service" |
| Cost of Retrieval | 18-20 | Schema, broken links, image weight, duplicate content |

Add `--fix` to get a new first line, a reordered outline, fact rewrites and the links to add. The score is Pinwright's own checklist, not a Google metric.

## GBP conversion: views → calls

`/pinwright:gbp-conversion` works in five modes (`full` runs the first four):

| Mode | What it does |
| ---- | ------------ |
| `sync` | Compares the website's services, pages, phone and hours with the GBP and drafts the fixes |
| `leaks` | Reads the GBP Performance numbers (impressions, calls, website clicks, directions, bookings) and checks 12 common reasons views don't turn into calls |
| `posts <folder>` | Looks at each photo in a folder, skips unusable ones, matches the rest to services and drafts posts with a CALL / BOOK / LEARN MORE button |
| `calendar` | 4 or 8 weeks of posts, leak fixes and review pushes, with owners |
| `publish` | Posts one draft at a time after your yes; without API access it gives a ready-to-paste pack |

Posting through the Google Business Profile API needs approved API access and manager rights on the profile, and post photos must be at a public URL. Pinwright never posts on its own or on a schedule.

## Install

**Try it for one session** (from the folder that contains `pinwright/`):

```bash
claude --plugin-dir ./pinwright
```

**Install it permanently from a local copy** (the folder is also a marketplace):

```bash
claude plugin marketplace add ./pinwright
claude plugin install pinwright@pinwright-local-seo
```

**From GitHub** (no download needed):

```bash
claude plugin marketplace add ehsanelahizaheer/pinwright
claude plugin install pinwright@pinwright-local-seo
```

Inside Claude Code you can do the same with `/plugin marketplace add ehsanelahizaheer/pinwright` and `/plugin install pinwright@pinwright-local-seo`.

Check it with `claude plugin validate ./pinwright`. The report renderer's tests run with `python3 tests/test_render_report.py` (Python 3.9+, standard library only).

## How to use

1. Open Claude Code in an agency work folder (client data is saved in `./pinwright-clients/`).
2. Run `/pinwright:client-intake` and answer the rounds of questions (Rounds 1-2 are the minimum).
3. For a prospect, run `/pinwright:gbp-audit "Business, City"` and then `/pinwright:pitch-report` before the sales call. For a client, run `/pinwright:audit` for a baseline, then the skills the audit recommends. To check one page, run `/pinwright:semantic-page-audit <url>`; start with the homepage.
4. Each month: `/pinwright:monthly-report --refresh-ranks`.

## Client folder

```
pinwright-clients/
  _agency.md          agency name, sign-off, brand colour, services for pitch reports
  _active             current client slug
  <client-slug>/
    profile.md
    outputs/<skill>/<date>-<topic>.md
    rankings/rank-log.csv
    citations/citation-log.csv
```

Keep this folder private: it holds client data. Add it to `.gitignore` if the work folder is a git repo.

## Data sources

Pinwright works with web search and public pages out of the box. For reliable search volumes, backlinks and localised Map Pack (geo-grid) rankings, connect a data tool such as Semrush, Ahrefs, DataForSEO, BrightLocal or Local Falcon, or upload their exports. Without one, Pinwright labels volumes as not verified and rankings as indicative.

## Safety by design

Pinwright drafts; you decide. It never publishes to a GBP (posts included) or website, posts review replies, sends emails / SMS / WhatsApp, submits directory forms or pays for listings without your explicit yes for that exact step. Review campaigns are checked against Google's review policy (no gating, no incentives), the FTC review rule (US), TCPA (US SMS) and consent rules for review emails in the EU / Germany.

## License

MIT
