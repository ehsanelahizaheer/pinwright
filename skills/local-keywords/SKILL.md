---
name: local-keywords
description: Researches the local keywords a business's customers search for — "near me", service + city, neighbourhood and postcode terms, emergency and cost queries, multilingual variants — then clusters them by intent and maps each cluster to a GBP field or a website page. Use when the user asks for local keyword research, geo keywords, "near me" keywords, keyword mapping, or what a local client should rank for.
argument-hint: "[client] [service or area focus]"
---

# Local keyword research

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: services with priorities, main city and service areas in priority order, seed keywords, keywords to avoid, languages, competitors, website URL and existing landing pages. Ask only for what is missing.

## Workflow

1. **Build the seed grid**: each priority service × modifiers:
   - Geo: city, each neighbourhood / suburb / postcode served, "near me", "nearby", "in [area]".
   - Intent: emergency / 24 hour / same day, cost / price / cheap / best, reviews, open now, for [audience].
   - Language variants customers actually use (from the profile).
2. **Expand with live sources**: Google autocomplete and "People also ask" seen through WebSearch, competitor page titles and headings, and a connected keyword tool if one is available (preferred for volume and difficulty).
3. **Score each keyword**: volume (only from a real tool, else `Not verified`), intent (transactional / commercial / informational), local pack presence (does a Map Pack show for it?), and current client ranking if known.
4. **Cluster** keywords that one page can rank for together. Name each cluster by its head term.
5. **Map** each cluster to a target: GBP primary/secondary category, GBP service, GBP post topic, existing page (URL), new service-area page, or blog / FAQ. Flag cannibalisation where two pages target the same cluster.
6. Recommend the top 10 clusters to work on first: high intent, Map Pack present, achievable versus the listed competitors.

## Output template

```
# Local keyword research — {{business}} — {{date}}
Summary: {{n}} keywords in {{n}} clusters | Top 3 targets | Data source: {{tool or "web only, volumes not verified"}}

## Priority clusters
| Rank | Cluster (head term) | Example keywords | Intent | Map Pack? | Volume (source) | Target (GBP / URL / new page) |

## Full keyword list
| Keyword | Cluster | Intent | Volume (source) | Notes |

## Gaps and new pages to create
## Keywords to avoid
```

Also save the full list as `keywords-{{date}}.csv` next to the report.
