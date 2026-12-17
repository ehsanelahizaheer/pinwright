# Changelog

## 1.1.0 — 2026-12-17

### Added
- `/pinwright:semantic-page-audit`: scores one page on 20 semantic SEO checks in six pillars (Central Entity, Search Intent, Contextual Hierarchy, Contextual Bridges, Entity Attribute Value, Cost of Retrieval), with evidence per check and `--fix` drafts. Adds local checks: the page topic must match the GBP categories, NAP and facts must match the profile, GBP and JSON-LD, and service-area pages must not be city-swapped copies.

### Changed
- `local-seo-auditor` agent and `/pinwright:audit`: new "semantic page quality" section (homepage + top service page). Score weights are now GBP 25%, reviews 20%, NAP/citations 15%, on-site/schema 10%, semantic page quality 10%, service area pages 10%, competitors gap 5%, links 5% (on-site/schema was 15%, competitors gap was 10%), so overall scores are not directly comparable with 1.0.0 audits.
- `service-area-pages`: the intro now answers what / where / how to reach in the first line, headings follow the customer's order, and each draft is checked against the semantic page audit.
- README, plugin and marketplace descriptions: ten → eleven skills.

## 1.0.0

- First release: client intake, ten local SEO skills, audit / map-pack / report agents.
