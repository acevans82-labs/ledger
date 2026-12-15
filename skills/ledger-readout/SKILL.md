---
name: ledger-readout
description: Draft every readout in the venture's Operating Rhythm table (docs/governance/operating-rhythm.md) - the operator check-in, the pipeline readout, the investor readout, and the phase-gate readout. Pre-fills every agent-observed field from Notion (epics, metrics, decisions), Pipedrive (pipeline counts, if connected), QuickBooks (actuals and burn, if connected), and Calendar (dates), then walks the operator through every operator-reported field one question at a time and never fills those itself. Produces docs/readouts/YYYY-MM-DD-<kind>.md plus a Notion Readouts row, formats the investor readout as a one-page brief (burn vs budget, KPIs vs gate metrics, decisions needing the investor, asks), and logs who it was delivered to and when - the operator delivers it; the skill never sends on anyone's behalf without an explicit ask. Also answers "what readout is due" and "which readouts did I miss". Use when the user says "draft the investor readout", "draft the check-in", "pipeline readout", "weekly readout", "prep the readout", "what readout is due", "which readouts did I miss", "readout for Sam", "investor update", "phase gate readout", or when the optional scheduled readout routine fires on cadence.
---

# Ledger-Readout Skill

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Turn the Operating Rhythm (the readout table in `docs/governance/operating-rhythm.md`: which readout, to whom, how often, why, in what shape) from a promise into a habit. The skill does the half an agent can do honestly: it pulls every number it can observe, lays out the draft, and pre-fills the dates. Then it stops and asks the operator for the half only a human knows (how the showing went, what the contractor actually said, what they are worried about). The operator answers in plain words; the skill writes them down with `source: operator-reported` and never guesses at them. This is principle 3 of the brief, "agents score, humans report", applied to the venture's weekly and monthly heartbeat.

A readout is a teaching artifact as much as a status artifact. The operator writes the narrative, reads their own burn against budget, and decides what to ask for. The skill makes that ten minutes of structured work instead of an hour of blank-page dread.

## Trigger phrases

See the frontmatter. Routing:

- A named readout ("draft the investor readout", "prep the check-in", "pipeline readout") runs the full flow (Steps 1-6) for that kind.
- "What readout is due" / "what's due this week" runs Step 0 only and reports.
- "Which readouts did I miss" / "what readout is due" runs Step 0 and lists every missed readout with its age and a one-line "draft it now?" offer per row.
- A scheduled routine run (see "Scheduled form" below) runs Steps 0-3 and parks the draft for the operator; it never runs Step 4's interview unattended.

## Inputs

- `docs/governance/operating-rhythm.md` - the readout table. Each row: readout, audience, cadence, purpose, format. This is the only place a readout kind is defined; the skill does not invent kinds.
- `.ledger/config.md` - `kind:` (business | mission; the profile in `references/kind-profiles.md` decides the labels: for a mission the third seat is the funder, the third readout is the **funder readout**, and the KPI block leads with outcomes delivered, cost per outcome, and funding coverage), people and roles (who is operator, mentor, investor or funder, by name), the operator's hourly rate for burn, connector list, and the `## Coaching tracks` lines (an attached track adds a section to the operator check-in).
- `docs/canon/kpis.md` and `docs/phase-plan.md` - each KPI with its `source` tag; the current phase's gate metrics, targets, and kill criteria.
- `docs/canon/economics.md` and `docs/canon/investment-thesis.md` - budget per phase, runway, deal terms (for the investor readout only).
- `docs/governance/decision-log.md` and `docs/canon/assumptions.md` - decisions pending by tier; assumptions changed since the last readout.
- Notion, via the Notion MCP connector: Epics (state, owner, target date, waiting-external since), Metrics (latest values with source), Decisions (pending, by tier), Readouts (the log of what was delivered, to whom, when). Schema: `references/notion-schema.md`.
- Optional connectors, each reported as connected or absent, never failed: Pipedrive (deal and contact counts by stage), QuickBooks (expenses, revenue, cash), Calendar (the next meeting with the audience, to date the readout and detect misses).
- The previous readout of the same kind under `docs/readouts/` - the skill reads it so this one can say "since last time".

## Reconcile on claim

On claiming the venture, before any step below:

1. Pull first: `git pull --ff-only origin main` (`references/sync-discipline.md`).
2. Read the Notion deltas since the last session of record (task states, epic states, dates, and notes that changed while no session was watching) and fold them into the working picture.
3. A gate this skill opened (a Tasks row with Kind `gate`) that is now `done` with an `Answered` date means its step continues from where it stopped, with the recorded answer; `todo` means say so in one line and stop again; `dropped` means treat it as declined.
4. Flag anything that looks like a replan trigger before doing this skill's own work (design brief principle 11).

## Process

### Step 0: What is due, what was missed

1. Read the Operating Rhythm table. For each row compute the next due date from the cadence and the last delivered date in the Notion Readouts database (fall back to the newest matching file under `docs/readouts/` when Notion is absent; say so).
2. A readout is **due** when its next date falls within the current cadence window, **missed** when the window closed with no Readouts row marked delivered. Phase-gate readouts are due only when a phase is `gate-pending` in Notion.
3. Report in one tight block: each readout kind, last delivered (date, to whom), next due, status (on time / due / missed N days). If Calendar is connected, name the next meeting with that audience so the draft can be dated to it.
4. If the entry was a "what readout is due" or "which readouts did I miss" query, stop here with the next-step footer (offer to draft the most overdue one).

### Step 1: Pick the kind and read its row

Confirm which readout is being drafted and read its row: audience, purpose, format. The format column decides the template below. If the human names a readout not in the table, say so and offer to add a row through a decision-log entry at the operator's tier (the table is governance canon; it changes explicitly, never as a side effect of drafting).

### Step 2: Pull the agent-observed data

Pull only what can be observed. Every value carries its source inline.

- **Epics** (Notion): per epic in the active phase - state, owner, target date, days in `waiting-external` and on whom, accepted since the last readout, parked or killed since the last readout.
- **Gate metrics** (Notion Metrics, `docs/phase-plan.md`): current value vs target, source tag, trend since the last readout of this kind.
- **Pipeline** (Pipedrive, if connected): deals and contacts by stage, new since last readout, stale (no activity past the time-box in config). Absent: leave the pipeline section with a one-line "Pipedrive not connected; operator reports this".
- **Money** (QuickBooks, if connected): spend this period vs the phase budget line in `docs/canon/economics.md`; cash on hand; runway at current burn. Operator hours x rate (from config) for the labor component of burn - hours are operator-reported, rate is config. Absent: ask the operator for spend and hours in Step 4.
- **Decisions** (Notion Decisions + decision-log): pending by tier, with the person who holds the tier named in plain words ("needs Sam, the investor, because it is an escalate-tier spend").
- **Assumptions** (Notion Assumptions): any that flipped confirmed or refuted since last time, and any `unconfirmed` one that a live epic leans on.
- **Dates** (Calendar, if connected): the meeting this readout is for; the phase target date and days remaining.

### Step 3: Pre-fill the draft

Write `docs/readouts/YYYY-MM-DD-<kind>.md` from the template for its kind, with every agent-observed field filled and every operator-reported field left as a visible placeholder (`[operator: ...]`). The four default kinds:

**Operator check-in** (operator -> mentor, weekly): what I did, what I learned, what I am stuck on, what I want from the mentor this week. Almost entirely operator-reported; the agent supplies the epic list and dates only.

**Pipeline readout** (operator -> mentor, weekly, agent-drafted): counts by stage, movement since last week, stale deals, next actions per epic of type Outreach. Mostly agent-observed when Pipedrive is connected; the operator adds the story behind any number the agent cannot see (the verbal yes, the showing that went badly).

**Investor readout** (operator -> investor with mentor present, monthly and at every phase gate): the one-page brief - see Step 5. For `kind: mission` this row is the **funder readout** (operator -> funder): same page, the profile's words (funding coverage beside burn vs budget; outcomes delivered and cost per outcome as the KPI block; "decisions needing the funder"; asks). The template `templates/canon/readout-investor.md` is reused with the labels swapped; no separate template.

**Coaching track section** (attached tracks only): when a venture's `.ledger/config.md` lists tracks, the operator check-in gains one section per track, "Coaching track: {{slug}}", with the track's epics touched and state, decision-log entries since last time with tier, the goals by horizon with current readings and sources, one thing learned, one ask of the mentor. The Readouts row stays the venture's; the track is named in the summary. A standalone track's **check-in** and optional **observer readout** are their own kinds (Notion `Readout` = coaching-check-in, observer), drafted from the track's `docs/tracks/<slug>/operating-rhythm.md` to `docs/tracks/<slug>/readouts/`; see the ledger-coach skill for what they contain.

**Phase gate** (all three, at closeout): the gate metrics vs targets, kill-criteria check, and the go/no-go. ledger-closeout owns the decision; this skill only drafts the readout document that closeout presents.

### Step 4: Walk the operator through the reported fields

One question at a time, addressed to the operator by name (driver may differ from operator during a mentor-driven session; record who answered). For each `[operator: ...]` placeholder:

1. Ask the plain-English question ("How did the two contractor calls go? What did they actually say?").
2. Write the answer verbatim or tightly paraphrased, tagged `source: operator-reported`, with the answerer's name.
3. Never infer, round up, or soften. "He seemed interested" stays "he seemed interested"; it does not become "verbal commitment".
4. If the operator does not know, the field reads "not reported" - an honest gap is a finding, not a failure.

No question cap. When the operator says "that's everything", move on.

### Step 5: Format (investor readout, or funder readout for a mission)

The investor readout is one page, in this order, nothing else (mission: the funder readout, same order, with funding coverage added to line 1 and outcomes delivered plus cost per outcome leading line 2):

1. **Burn vs budget** - spend this period and phase-to-date against the phase budget, runway in months at current burn, with sources.
2. **KPIs vs gate metrics** - each gate metric: target, current, trend, source; the kill criteria and whether any is near.
3. **Decisions needing the investor** - every escalate-tier decision pending, each with the question in one sentence, the options, and the operator's recommendation. Each one also exists as a tier-decision gate owned by the investor (created idempotently here when missing through ledger-inbox's create-gate helper, phrase `decide <task name>`), so the investor can answer before or after the meeting from their own machine.
4. **Asks** - what the operator wants from the investor this month (a decision, an introduction, capital, nothing).

Longer material goes in an appendix section the brief links to; the page itself stays one page.

### Step 6: Log, hand over, footer

1. Create the Notion Readouts row: kind, date, audience, delivered (empty until the operator says so), doc path, a one-line summary. Pointers and state; the content stays in the repo file.
2. Tell the operator the doc is ready and how to deliver it (paste into the meeting, read it aloud, share the file). The skill does not email, message, or share it unless the operator explicitly says "send it to Sam" - then, and only then, use the matching connector and confirm the recipient first.
3. When the operator says it was delivered ("delivered", "sent it", "we went through it"), set the Readouts row to delivered with the date and audience, and note any decisions or asks that were answered in the meeting as decision-log entries at their tier, each with its `Category:` line and a Decisions row, and close the matching gate rows (Answered = the meeting date, Notes = "answered in the readout meeting, reported by <operator>").
4. **Commit and push twice** (0.11.0): once when the draft is parked at its doc path (step 1) and once when it is marked delivered (step 3), each time with the commit-and-push block from `references/sync-discipline.md`; the Readouts row write and the push are one step. The mentor reads the readout on another machine from origin, not from this laptop.

## Scheduled form (optional)

The Operating Rhythm can be backed by a scheduled routine that runs Steps 0-3 on cadence (the morning of each readout's due day), parks the pre-filled draft at its doc path and as an undelivered Readouts row, and notifies the operator that a draft is waiting. The interview (Step 4) and delivery (Step 6) always happen in a live session with the operator. Setting the routine up is a ledger-setup item, not something this skill does unasked; mention it once when the operator has missed two readouts of the same kind.

## Hard rules

1. **Agents score, humans report.** Every field is tagged `agent-observed` or `operator-reported`. The skill never fills an operator-reported field, never converts a hedge into a commitment, and never rounds a number it did not observe.
2. **The readout table is the only source of kinds.** No invented readouts; new kinds are a governance change logged at the operator's tier.
3. **The operator delivers.** No sending, sharing, or posting on anyone's behalf without an explicit ask naming the recipient, confirmed in the same turn.
4. **Notion is written by the session, read by humans.** The Readouts row is state and a pointer; the repo file is the content. A venture with no Notion connector degrades to repo-only with a loud one-line warning at the top of every run.
5. **Optional connectors are reported, never failed.** "Pipedrive not connected; operator reports pipeline" is the whole message. No errors, no red.
6. **Plain English.** The operator may be new to business. Define every term on the page from `references/plain-english.md` (burn, runway, gate metric, kill criterion, tier) the first time it appears in the draft and whenever asked.
7. **No em-dashes.**
7a. **Drafted and delivered both push** (`references/sync-discipline.md`). `git add -A` only after `git status --short` was printed and read.
8. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): End every human-facing turn with the single next human action as the absolute last content - one action, a copy-paste fence for anything they will say, an explicit "Next: nothing" (plus what will ping them) when idle is correct. Turns ending in buttons are exempt.
9. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, criterion number, or rule name in prose for the human: every epic mention is a link plus a one-clause identity, every gate metric carries its target and source, every named rule its briefest gist - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).

## Outputs

- `docs/readouts/YYYY-MM-DD-<kind>.md` - the readout, every field source-tagged
- A Notion Readouts row (kind, date, audience, delivered, doc path, summary)
- For the investor readout: the one-page brief in the order above
- Decision-log entries for anything decided in the readout meeting (after the operator reports back)
- For "what readout is due" / "which readouts did I miss": a chat block only, no files

## What this skill does NOT do

- Does not decide the phase gate (ledger-closeout runs the go/no-go with the three gates; this skill drafts the document closeout presents).
- Does not change gate metrics, budgets, or the Operating Rhythm table (ledger-replan for the plan; a logged decision for governance docs).
- Does not send, share, or post a readout without an explicit, recipient-named ask.
- Does not fill operator-reported fields, ever, including "reasonable guesses".
- Does not patch canon (ledger-closeout) or critique the readout adversarially (ledger-critic can be asked to spar an investor brief before delivery; this skill does not call it unasked).
