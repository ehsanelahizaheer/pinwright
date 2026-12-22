---
name: audit
description: Starts a full local SEO baseline audit for the active Pinwright client by handing it to the local-seo-auditor agent, after checking the client profile and confirming with the user. Use when the user runs /pinwright:audit or asks for a complete local SEO audit of a client.
argument-hint: "[client]"
disable-model-invocation: true
---

# Full local SEO audit

1. Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md` and load the client (argument, else `pinwright-clients/_active`). If there is no profile, run the client-intake skill first.
2. Check the fields the audit needs most: canonical NAP, website, GBP link, primary category, priority services, main city and service areas, 3+ competitors, 3-5 main keywords. Ask for any that are missing in one numbered message and save the answers to `profile.md`.
3. Tell the user in one line what will happen: the `pinwright:local-seo-auditor` agent will research the client's GBP (the five gbp-audit checks: missing services, primary category, review gaps, competitors, call blockers), citations, site, semantic page quality (homepage and top service page), reviews, competitors and indicative rankings, and write a scored audit with a 30/60/90-day plan; it only reads public pages and writes inside `pinwright-clients/`. Ask: "Start the audit?" and wait for yes.
4. On yes, delegate to the `pinwright:local-seo-auditor` agent with the client slug and today's date.
5. When it returns, show the overall score, the top 5 actions with the skill for each, the file path, and any missing information it reported. Offer to run the first recommended skill, or `/pinwright:pitch-report` for a client-facing version of the GBP findings.
