---
name: monthly-report
description: Produces the monthly local SEO client report for a Pinwright client — optionally refreshing rankings first with the map-pack-analyst agent, then writing the report with the client-reporter agent. Use when the user runs /pinwright:monthly-report or asks for a client's monthly report, progress report or results summary.
argument-hint: "[client] [YYYY-MM] [--refresh-ranks]"
disable-model-invocation: true
---

# Monthly client report

1. Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md` and load the client (argument, else `pinwright-clients/_active`). Default period: the previous calendar month.
2. Check that `profile.md` has a report recipient, report language and KPIs; ask only for what is missing and save it.
3. Ask the user for any numbers only they have for the period (GBP Performance views / calls / direction requests, website leads, bookings). Accept "skip".
4. Say what will run and ask once for a yes:
   - With `--refresh-ranks` (or if the last rank check is older than 25 days): `pinwright:map-pack-analyst` refreshes rankings and competitor signals, then `pinwright:client-reporter` writes the report. That is two agents, run one after the other.
   - Otherwise: only `pinwright:client-reporter`.
5. On yes, run the agents in that order, passing the client slug, period and any numbers from step 3.
6. Show the report path and its 3-line summary. The report is a draft. Do not email or share it; if the user asks you to send it, show the recipient and full text and wait for an explicit yes.
