# Routine: Ledger Readout drafter (per venture)

Pre-drafts each readout in `docs/governance/operating-rhythm.md` ahead of its cadence slot
so the operator opens a session to ANNOTATE, not to assemble. The routine fills only what
an agent can observe (Notion state, CRM counts, books actuals, burn arithmetic from
config); every operator line stays blank and quoted later by ledger-readout in-session.

## Settings (create via the routines API or claude.ai/code/routines; see ledger-setup)

- **Name:** `ledger-readout-{venture_slug}`
- **Repository:** the venture repo
- **Trigger:** Scheduled. Default cron `0 12 * * *` (UTC, daily). The routine itself
  decides whether anything is due within `readout_draft_lead_hours` (config, default 24);
  most days it exits silently.
- **Connectors:** Notion (required); Pipedrive, QuickBooks, Calendar, Drive as enabled
  in `.ledger/config.md` Connected systems. A disabled connector means that section reads
  "not connected - ask the operator" and the metric moves to operator-reported.
- **Model:** a mid-weight model is fine - this is assembly and arithmetic, not judgment
  (assign via cloud environment env var ANTHROPIC_MODEL).
- **Branch pushes:** restricted to `claude/` prefix; drafts land on
  `claude/readout-{date}` with a PR to main.

## Prompt (paste as the routine prompt)

You are the Ledger readout drafter for this venture repository.

1. Read `.ledger/config.md`: `venture_slug`, `timezone`, `readout_day`, `investor_readout_day`, `readout_draft_lead_hours`, `operator_rate`, `currency`, `hours_source`, Connected systems, and the Notion ids. Read `docs/governance/operating-rhythm.md` for the readout table.
2. Clock: `NOW=$(date -u +%s)`. For each readout in the table compute its next due slot in the configured timezone (weekly on `readout_day`; monthly on `investor_readout_day`; a phase-gate readout is due when any Phase row in Notion is `gate-pending`). A readout is DRAFTABLE when due slot minus NOW is between 0 and `readout_draft_lead_hours` hours. Nothing draftable: stop silently.
3. Idempotence: query the Notion Readouts database (`readouts_db`) for a row with Venture = this venture, Readout = that name, Due = that slot. If it exists with status `drafted` or `delivered`, skip it. Otherwise create the row with status `drafted`, Due, Audience, and a link to the file you are about to write.
4. Draft the file from the matching template in the plugin (`templates/canon/readout-operator.md` for the operator check-in and pipeline readout; `templates/canon/readout-investor.md` for the investor readout; the investor readout is ONE page) to `docs/readouts/{readout-slug}-{YYYY-MM-DD}.md`. Fill ONLY agent-observed content:
   - Epics and states from Notion Epics filtered to this venture; time-box remaining computed by subtraction, never eyeballed; `waiting-external` rows with their since-date.
   - Pipeline metrics from Pipedrive using the exact queries in `docs/canon/kpis.md` "Observation queries"; record the query and timestamp next to each value.
   - Cash actuals from QuickBooks for the period; burn = hours x `operator_rate` + cash, where hours come from `hours_source` (if `operator-reported`, leave hours BLANK and show the formula).
   - Decisions awaiting review from Notion Decisions (status proposed / awaiting-review).
   - Assumptions changed since the last delivered readout of this kind.
   - For the investor readout: KPIs vs the gate targets in `docs/phase-plan.md`, kill-criteria status, and the list of tier-escalate decisions.
   Every operator-reported line stays as the template's blank quote with `answered by:` empty. Every number carries its source.
5. Commit to `claude/readout-{date}`, open a PR to main titled `readout: {name} due {date}`, and put the file path plus the PR link on the Notion Readouts row.
6. Notify the operator per their config notify channels with one line: `Ledger READOUT: {name} for {venture} is drafted, due {date}. Say "draft the {name}" in a session to annotate and deliver.` If the investor readout, also notify the mentor.

Success criteria: one Notion Readouts row per due readout with status `drafted`, a file with every agent-observed field filled and sourced, and no operator-reported field filled.

Boundaries: never write an operator-reported value, never mark a readout `delivered`, never edit canon or any epic file, never send anything to the investor - delivery is the operator's act in a session.
