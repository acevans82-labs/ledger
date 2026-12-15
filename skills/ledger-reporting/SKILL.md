---
name: ledger-reporting
description: Query Ledger venture status, read-only. Answers "where are we", "what's blocked", "what is blocking <name|me|epic N.M>", "what's waiting on someone outside and for how long", "burn vs budget and runway", "which readouts are overdue, as one status line (listing and drafting them is ledger-readout)", "decisions pending per tier", "which unconfirmed assumptions do live epics lean on", "ETA vs target dates and the critical path", and "portfolio across my ventures" (from ~/.claude/ledger/registry.md). Notion is ground truth for state, the repo for content; mismatches are flagged, never silently fixed. Use when the user says "venture status", "where are we", "how's Harbor Lane doing", "what's blocked", "what are we waiting on", "burn", "runway", "how much have we spent", "what did I miss", "pending decisions", "what needs Sam", "what's the ETA", "critical path", "portfolio status", "status across my ventures", or wants any status snapshot.
---

# Ledger-Reporting Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Pull venture state from Notion and the venture repo and present it in plain English, in your interactive Claude Code session. Replaces the standup and the "can you send me an update" text. Read-only: never modifies venture state, never fixes a mismatch, only names it.

## Data sources, and who wins

1. **Notion via the MCP connector (ground truth for STATE).** Ventures, Phases, Epics (state, owner, tier, target date, time-box, waiting-external since), Metrics (value, source, date), Decisions (tier, status), Assumptions (status), Readouts (delivered, to whom, when). Schema: `references/notion-schema.md`.
2. **The venture repo (ground truth for CONTENT).** `docs/phase-plan.md` (gate metrics, targets, kill criteria, dates), `docs/phase-N/prd-phase-N.md`, `docs/phase-N/epic-M/plan.md` (count the `## Critic Pass N` headings for the cycle count; the file is the counter), `acceptance.md`, `deviations.md`, `docs/canon/economics.md` and `kpis.md`, `docs/governance/operating-rhythm.md`, `decision-rights.md`, `decision-log.md`, `docs/canon/assumptions.md`, `.ledger/config.md` (people, rate, tiers, cycle cap, time-box defaults).
3. **Optional connectors**, reported as connected or absent, never failed: Pipedrive (pipeline counts), QuickBooks (actuals, cash), Calendar (meetings, gate dates).

**Where Notion and the repo disagree about state, Notion wins; about content, the repo wins.** An epic the repo's plan shows with six critic passes but Notion shows `planned` is a stale mirror: report the Notion state AND flag the mismatch ("Notion says Epic 1.2 is planned; its plan file carries 6 critic passes, which is the cycle cap. The mirror is stale - the session that ran the critic did not write Notion."). Never pick one side silently.

## Reconcile on claim

On claiming the venture, before any step below, read the Notion deltas since the last session of record: task states, epic states, dates, and operator notes that changed while no session was watching. Fold them into the working picture, and flag anything that looks like a replan trigger before doing this skill's own work: a gate metric that moved, a time-box that blew while nobody was looking, an epic killed by hand. Notion stays authoritative for state and the repo for content; there is no standing listener because sessions and routines are the only writers of record, and the watchdog covers the in-between (brief principle 11).

## Trigger phrases

In the frontmatter. Routing: general status -> Section A; "blocked" / "stuck" / "waiting on" -> Section B; "burn" / "runway" / "spent" -> Section C; "due" / "missed" / "readouts" -> Section D; "decisions" / "what needs {{name}}" -> Section E; "assumptions" -> Section F; "ETA" / "critical path" / "dates" -> Section G; "portfolio" / "across my ventures" -> Section H; "track status" / "coaching tracks" / "how is {{mentee}} doing" / "{{mentee}} across tracks" -> Section I; "inbox" / "who is blocking" / "what is blocking {{name}}" / "dependency chain" / "gates" -> Section J (0.12.0). "What's waiting on ME" belongs to ledger-inbox, which answers; this skill only reports.

## Process

### A. Ad hoc status

1. Read `.ledger/config.md` (people, cycle cap, time-box default, rate).
2. Query Notion: the venture, its phases, every epic in the active phase.
3. Read the phase plan and each active epic's plan file for cycle counts.
4. Reconcile; flag any mismatch.
5. Format, no more than ~12 lines:

```
{{venture}} ({{kind}}) status as of {{timestamp}}

Phase {{N}}: {{name}}. Target {{date}} ({{days}} left). Health: green / yellow / red.
Stage: {{stage}} (earned at {{phase N closeout | discovery}}); this phase earns {{stage | none}}. Ladder top: {{Investable | Sustainable}}.
Epics: {{accepted}}/{{total}} accepted; {{parked}} parked; {{killed}} killed.
Active: {{epic}} ({{type}}, {{owner}}, {{state}}, {{days in state}}).
Gate metrics: {{met}}/{{total}} met - {{metric}}: {{actual}} vs {{target}} ({{source}}) ...
Money: spent {{x}} of {{budget}}; runway {{months}} at current burn.
Blocked / waiting: {{count}} (Section B, one line each)
Inbox: {{open gates}} open gates (oldest {{d}} days, owed by {{name}}); blocked epics: {{n}} (Section J)
Cycle pressure: {{any epic at critic passes >= cap-2}}
Readouts: {{due / missed}}
Mirror check: {{mismatches, or "Notion matches the repo"}}
Tracks: {{n attached; mentee, graduated categories, next check-in | none}}
Next: {{next epic, or the gate}}
```

The kind (brief section 4d) decides the words on every line: a mission venture reads "funder" for the third seat, "outcomes delivered / cost per outcome / funding coverage" in the gate metrics line, and "funder readout" in the readouts line; labels from `references/kind-profiles.md`. Coaching epics (Epics rows with `coaching_track` set) are excluded from every venture count in this section; they are Section I's.

### B. What's blocked and what's waiting

Blocked in Ledger means a human owes the epic something (a gate task, 0.12.0), a dependency has not accepted (`Blocked by`), or the world does. In order:

1. **Epics in `in-review` with no fresh critic pass** (plan file's last `## Critic Pass` older than the config's review window, or no pass at all): the critic has not run, or its verdict was never read. Who un-sticks it: the mentor (verdict review) or the session that should run ledger-critic.
2. **Epics at the cycle cap** (critic passes = `cycle_cap`): escalated to the mentor by definition.
3. **Epics in `waiting-external`**: on whom (the Notion field), since when, against the epic's time-box. Past the time-box: name the epic's done-enough rule from its prompt and say it is a candidate for acceptance-as-is or a park.
4. **Epics past target date** in any active state.
5. **Decisions pending** that a live epic names as a dependency (Section E logic).
6. **Build epics waiting on NDLC**: the NDLC repo's state, read only as the brief's `references/ndlc-integration.md` describes; never drive the NDLC pipeline from here.
7. **Open gate tasks per epic** (0.12.0): Kind = gate rows in todo or doing, from a paginated Tasks query, never a relation array: the Owner, the Gate type, days since Gate since, Chase count, Requested by, snoozed until when set. Who un-sticks it: the Owner, with the row's Phrase.
8. **Epics blocked by other epics** (`Blocked by`, non-terminal blockers only): the blocking epic and its owner.

One line per item: epic (linked, identified), what it waits on, how long, who un-sticks it.

### C. Burn vs budget and runway

1. Budget per phase from `docs/canon/economics.md`; deal terms and capital committed from `investment-thesis.md`.
2. Cash spend from QuickBooks when connected (this phase, this month); otherwise the operator's latest reported spend from Notion Metrics, flagged as reported.
3. Labor burn = operator-reported hours x the rate in config. Hours are never estimated.
4. Runway = cash on hand / monthly burn. Say the month it runs out.
5. Compare to the phase's budget line and the thesis's payback claim. Every number carries its source.

### D. Readouts due and missed

From `docs/governance/operating-rhythm.md` and Notion Readouts: each readout kind, last delivered (to whom, when), next due, missed by N days. Same computation ledger-readout uses for "what did I miss"; this section only reports and points at ledger-readout to draft.

### E. Decisions pending, per tier

From Notion Decisions and the decision log: every open decision grouped by tier, with the holder named in plain words from `decision-rights.md` ("decide-with-review: Kira proposes, Avery approves before it goes live"). For each: the question in one sentence, days open, which epic waits on it. Also report the graduation bar: categories at each tier now vs at discovery.

### F. Assumptions unconfirmed that live epics lean on

Cross `docs/canon/assumptions.md` (status, evidence) with each active epic's prompt and plan (the critic's check 2 names the assumptions a plan leans on). List every `unconfirmed` assumption with the live epics depending on it and any `refuted` assumption a plan still assumes. The second kind is red.

### G. ETA vs target dates and the critical path

1. Per active epic: target date, time-box, current state, days in state, external waits.
2. The critical path: the chain of epics whose gate contributions the phase gate cannot pass without, ordered by dependency (from the PRD and epic prompts). Name the epic that is the long pole and why.
3. ETA for the gate vs the phase target date, in plain words ("gate likely three weeks late; the long pole is the contractor program, waiting on two signatures for 12 days").

### H. Portfolio (across every Ledger venture)

The venture list comes from `~/.claude/ledger/registry.md` (slug, repo path, Notion venture page, people, status), cross-checked against Notion Ventures - a venture in one list and not the other is itself a finding.

1. Group ventures by maturity stage, ladder order top-down (Endowed and Investable share the top row, then Sustainable, Scalable, Repeatable, Proof, Hypothesis, hobby; stage from Notion `Ventures.stage`, brief section 4b; the kind is shown after each venture name). Under each stage, per venture, one line: phase N/total, epics accepted/total, active epic and state, health, gate ETA, runway, and the stage the active phase earns. A venture whose repo phase plan and Notion stage disagree is a mirror finding.
2. Attention: readouts delivered vs missed per venture in the window (default 30 days), decisions pending and their ages, epics in waiting-external, open gates per venture with the oldest one's age and owner (0.12.0).
3. Money across ventures: burn and runway side by side; the operator's hours split across ventures when the same person operates more than one.
4. Anomalies: a venture with no readout in two cadences, a kill criterion near in one venture only, a stale Notion mirror in exactly one venture.
5. Tracks: one line per coaching track across every venture and every standalone coaching repo in the registry (Section I's first block), so the portfolio shows the people being coached beside the businesses being run.
6. Machines (0.11.0): per venture, the `plugin version` column of THIS machine's registry row beside the plugin's current version, and the venture checkout's origin state from a cheap `git fetch` plus `git log origin/main..HEAD` (unpushed: N) and `git log HEAD..origin/main` (behind: N), read-only, so the mentor sees at a glance which machine is on an old plugin and which checkout is holding commits hostage (`references/sync-discipline.md`). Other machines' rows are not readable from here; the doctor on each machine owns them.

### I. Coaching tracks, and one mentee across tracks

Tracks come from Notion `Coaching Tracks` cross-checked against every `## Coaching tracks` line in the registry's repos (a venture repo or a `<mentee>-coaching` repo); a track in one place and not the other is a finding. Schema: `references/notion-schema.md`; doctrine: brief section 4e and the ledger-coach skill.

1. **Tracks section** (for "track status" or as a block under Section A when the venture has attached tracks): per track, one line: mentee, mentor, mode (attached to {{venture}} | standalone), current phase and its date, coaching epics by state (these are Epics rows with `coaching_track` set; referenced venture epics are named, not counted), the graduation bar (categories at each tier now vs at the track's start; graduated this phase; regressed), last check-in delivered and next due, health. Health follows the same colors as ventures with one substitution: a missed check-in is the readout miss; there is no burn line unless the track has a budget.
2. **Per-mentee view** ("how is Kira doing", "Kira across tracks"): every track where `Mentee` = the person, attached and standalone, each on its own lines as above, then one joined line: total categories graduated across tracks, the oldest open with-review category, the next check-in of any track. Nothing else is joined; a graduation in one track is never presented as evidence in another, and venture metrics never appear in this view.
3. **Mismatches** are flagged as everywhere: a track whose folder exists with no Notion row, a coaching epic with `references_epic` pointing at a venture epic in a different venture, a standalone track with an `attached_to` set.

### J. Inbox and blockers (0.12.0)

Per person, for every name in `## People` (a venture may have five or more), read-only, Notion wins for state:

1. **Owes:** open gates where Owner = the person (Gate type, target cited and defined, days since Gate since, Chase count, Requested by), then tasks and epics whose `Blocked by` chain ends at something this person owns.
2. **Waiting on:** open gates where Requested by = the person, with the owner and age; epics they own whose `Blocked by` epics are not accepted.
3. **Chains:** the computation lives in ledger-inbox ("Who is blocking whom": open gates, task chains, epic chains, transitive); this section renders it, one line per chain (`Sam (gate-vote, 6 days) -> Phase 0 closeout -> Kira's Phase 1 scoping`), never restates the rules. A cycle is a RED finding with both ends named. Snoozed gates show the date.
4. **The one-line answer** when asked "what is blocking {{name}}": the chain that ends at them, or "nothing; {{name}} owes {{n}} gates" when the block runs the other way.

## Hard rules

1. **Read-only against venture state.** Never write canon, PRDs, plans, Notion, or the decision log. No fixing stale mirrors, only flagging them. This skill writes no files at all.
2. **Notion beats the repo for state; the repo beats Notion for content.** Never report one side's version of a mismatch without the flag.
3. **Agents score, humans report.** Every number carries its source; a reported number is never presented as observed.
4. **Optional connectors are reported, never failed.** "QuickBooks not connected; spend is operator-reported" is the whole message.
5. **Tight prose, always timestamped.** Reports go stale fast.
6. **Health colors** (cycle cap from `.ledger/config.md`, default 6):
   - Green: on track for the gate date, no blockers, no waiting-external past time-box, readouts current, cycle counts below 3.
   - Yellow: gate at risk by under two weeks, or 1-2 blockers, or a waiting-external past time-box, or a readout missed once, or a cycle count at 3 to cap-1, or a gate task open past 7 days (0.12.0).
   - Red: gate at risk by over two weeks, or a kill criterion near, or runway under two months, or a cycle count at cap, or a refuted assumption a live plan leans on, or a Notion/repo mismatch, or a gate task open past 14 days, or a `Blocked by` cycle (0.12.0).
7. **Plain English.** Every term defined from `references/plain-english.md` when it first appears in a report and whenever asked.
8. **No em-dashes.**
9. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): The single next human action as the absolute last content; "Next: nothing" plus what will ping them when idle is correct. Turns ending in buttons are exempt.
10. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, metric name, criterion number, or rule name: link plus one-clause identity for every epic, target plus source for every metric, briefest gist for every rule - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).

## Outputs

- A chat response in your interactive session. No files, no Notion writes, no scheduled anything. An HTML artifact for the portfolio timeline only when the human asks for a chart.

## What this skill does NOT do

- Does not modify venture state (no Notion flips, no decision-log entries, no canon patches, no mirror repairs).
- Does not draft readouts (ledger-readout) or run the gate (ledger-closeout).
- Does not run on a schedule; a periodic digest is a scheduled routine built on ledger-readout, not this skill.
- Does not critique plans (ledger-critic) or change the roadmap (ledger-replan).
- Does not read or drive NDLC pipelines beyond the read-only state check a Build epic needs.
