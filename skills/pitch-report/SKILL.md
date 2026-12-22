---
name: pitch-report
description: Turns a Pinwright GBP audit (and the full local SEO audit if one exists) into a short, branded report a business owner can read — score, what customers see, the five findings in plain words, how competitors compare, and a recommended plan that pitches GBP optimization and the local SEO services that fix the other gaps. Writes a self-contained HTML file (print to PDF from the browser) plus a Markdown copy, in the client's language. Draft only; never sends. Use when the user wants a client-facing audit report, a prospect report for a sales call, a report to pitch GBP optimization, or to upsell local SEO services from an audit.
argument-hint: "[client] [--lang <code>] [--format html | md | both]"
disable-model-invocation: true
---

# Pitch report: audit → a report the owner reads

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client or prospect. Read `${CLAUDE_PLUGIN_ROOT}/skills/pitch-report/references/report-data.md` for the data fields.

**Needs from profile**: business name, city, report language (default: the client's first language, else English), report recipient. **Needs from `pinwright-clients/_agency.md`**: agency name, contact line, brand colour, logo URL (optional), call-to-action text and link (for example a booking page), and the services the agency sells with optional prices. Ask once for what is missing and save it to `_agency.md` under `## Services we sell`.

Default format is `both`.

## 1. Gather

1. Use the newest `outputs/gbp-audit/*-gbp-audit.json`. If there is none, or it is older than 30 days, offer to run `/pinwright:gbp-audit` first and stop until it has run.
2. If `outputs/audit/*-baseline-audit.md` exists from the last 60 days, read it too: it adds citations, website, service area pages and links findings for the upsell plan.
3. Use only what those files say. Do not research again here and do not add numbers that are not in them.

## 2. Write for the owner

Write in the report language, in plain words for a busy owner. Explain any term once ("Map Pack: the 3 businesses Google shows on the map").

- **Summary**: one or two sentences: what works, what costs them calls.
- **Health card**: the six badges from the audit, values in plain words.
- **Each check**: `found` (what we saw, with the real number), `impact` (why it costs customers, without fear tactics), `fix` (what we will do). Keep each to one or two sentences.
- **Competitors**: the audit's table, with the note that positions are indicative when they were not checked from the client's area.
- **Opportunity**: one line built only from evidence ("Main Street Dental has 271 more reviews"). Give a lost-calls or revenue figure only if the user gives the average job value and the GBP calls numbers; then show the formula and label it an estimate.
- **Plan**: map findings to the agency's services. The core offer is GBP optimization. Add an upsell only when a finding supports it:

  | Finding                                                           | Service to offer                 | Pinwright skill                  |
  | ----------------------------------------------------------------- | -------------------------------- | -------------------------------- |
  | Missing services, wrong category, weak description, call blockers | GBP optimization (core)          | gbp-optimization, gbp-conversion |
  | Rating or count below the Map Pack, no recent reviews             | Review campaign                  | review-campaigns                 |
  | Unanswered reviews                                                | Review reply management          | review-replies                   |
  | NAP differs across site and directories                           | Citation cleanup                 | citations-nap                    |
  | No page for a service or area                                     | Service and area pages           | service-area-pages               |
  | Website button lands on a weak page                               | Landing page fixes               | semantic-page-audit              |
  | Few local links                                                   | Local link building              | local-link-building              |
  | No tracking of progress                                           | Rank tracking and monthly report | rank-tracking, monthly-report    |

  Use the agency's service names and prices from `_agency.md`; leave prices out if none are given. Offer at most 3 upsells, in order of impact.

- **Next 30 days** and **What we need from you** (access, photos, offer terms).
- **Disclaimer**: the score is the agency's checklist, not a Google metric, and nobody can guarantee Google rankings. Never promise "#1 on Google" or guaranteed calls.

## 3. Render

1. Save the report data to `pinwright-clients/<slug>/outputs/pitch-report/<YYYY-MM-DD>-pitch.json`.
2. Run:
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/pitch-report/scripts/render_report.py" \
     "pinwright-clients/<slug>/outputs/pitch-report/<YYYY-MM-DD>-pitch.json" \
     "pinwright-clients/<slug>/outputs/pitch-report/<YYYY-MM-DD>-pitch.html" --md
   ```
   `--md` also writes `<YYYY-MM-DD>-pitch.md`. Leave out the HTML step for `--format md` (run with an `.md` output path only). If Python is not available, write the Markdown yourself from the same data.
3. If the script reports an error, fix the JSON and run it again.

## 4. Check before showing

- Every number in the report appears in the audit files. Remove anything you cannot trace.
- No customer names, review text or photos the client did not make public. Quote a review only if it is public and short.
- No guarantee of rankings, calls or revenue.
- The language and headings match the report language (set `labels` for languages other than English).

## 5. Hand over

Reply with the file paths, the 3-line summary, the core offer and the upsells chosen. Tell the user to open the HTML file in a browser and use Print → Save as PDF to share it. The report is a draft: do not email, message or upload it. If the user asks you to send it, show the recipient and full message and wait for an explicit yes (conventions §4).
