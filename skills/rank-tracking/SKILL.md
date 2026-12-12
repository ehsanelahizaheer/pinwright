---
name: rank-tracking
description: Tracks a local business's rankings in the Google Map Pack / Google Maps and local organic results for its target keywords, logs each check to a history file, shows changes since the last check, and explains what moved. Works with a connected local rank tool (geo-grid) or with exports the user uploads, and labels unverified checks honestly. Use when the user asks to track, check or report local rankings, Map Pack position, Google Maps ranking, a geo-grid, or ranking changes for a client.
argument-hint: "[client] [check | import <file> | trend]"
---

# Local rank tracking

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name exactly as on GBP, GBP link, website, target keywords (or `/pinwright:local-keywords` priority clusters), main city and the points / areas to check from, competitors. Ask only for what is missing. Keep the tracked keyword list stable between checks; ask before changing it.

## Data sources (choose the best available, say which was used)

1. **Connected local rank tool** (for example Local Falcon, BrightLocal, DataForSEO local pack, Semrush position tracking / map rank tracker): run a geo-grid or location-set check for each keyword. This is the only fully reliable method.
2. **User export**: CSV / screenshots from such a tool, or Google Search Console query positions for organic results. Run `import <file>`.
3. **Indicative web check**: WebSearch "keyword + city". Mark every value `Indicative — not localised`. Never present it as the customer's view.

## Workflow

1. Load `pinwright-clients/<slug>/rankings/rank-log.csv` (create it if missing) with columns: `date,keyword,location,source,map_pack_position,organic_position,grid_avg_rank,grid_top3_share,top_competitor,notes`.
2. Run or import the check for every tracked keyword and location. Use `not found` when the client does not appear (record as 21 for averages and say so).
3. Append rows to the log. Never overwrite history.
4. Compare with the previous check and with the first check: improved, dropped, new, lost. For a geo-grid, report average rank and the share of grid points in the top 3.
5. Explain likely causes using what is on file: recent GBP changes, new reviews, new pages or citations, competitor moves, Google updates (search for dated news if a large drop happened). Mark causes as likely, not certain.
6. Recommend the next 3 actions and the skill for each.

## Output template

```
# Local rankings — {{business}} — {{date}}
Summary: source {{tool/import/indicative}} | {{n}} up | {{n}} down | avg Map Pack {{x}} (prev {{y}})

| Keyword | Location | Map Pack | Δ | Organic | Δ | Grid avg | Top-3 share | Top competitor |

## What moved and why (likely)
## Next actions
## Method note
```
