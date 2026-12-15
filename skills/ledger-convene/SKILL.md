---
name: ledger-convene
description: The convene, where the humans of a multi-operator Ledger venture revisit and relock the plan. Runs the first convene's DCI script (fills the decision-type table, overrides, relocks it), and every regular convene after: reads the convene prep package, walks forecasts at risk, open decisions with their DCI, fired scenario triggers and held items, records what was decided (applying the meeting-yes rule), optionally asks the council to stress-test the changes, and relocks the goal tree with a dated revision. Hands any roadmap surgery to ledger-replan. Use when the user says "convene the ledger", "start the convene", "run the convene", "weekly convene", "fill the DCI table", "first convene", "relock the plan", "stress-test the changes with the council", or answers the "Attend the first convene" gate.
---

# Ledger-Convene Skill

## Purpose

The plan is canonical only because humans relock it on a rhythm (plan decision 6, default weekly). This skill runs that meeting. It is for multi-operator ventures on the 2.0 layout (`references/layout.md`). A solo venture has no convene: say so in one line and offer ledger-replan instead.

Doctrine: `references/dci.md` (the table and the convene script), `references/structure.md` (goal tree, roll-up, scenarios), `references/helpers.md` (confidence rule, the forecast ladder), `references/vaults.md` (held items stay held).

## Who must be there

Every operator, or the convene waits (DCI cannot be filled or relocked for absent deciders). An absent operator gets a gate row (ledger-inbox create-gate) with the relock summary and the phrase `relock the plan`; the relock completes when they answer.

## First convene (the DCI script)

Run `references/dci.md`, "The convene script", exactly: seven steps, one decision type per turn, names not roles, two deciders means both must agree, read the deadline-change row back aloud. Write the table to `docs/governance/raci.md` (titled "Decisions: decider, consulted, informed"; template `templates/canon/dci.md`) and to the Decision Types database with Relocked = today. Decision log entry: "DCI table relocked at first convene", tier escalate, deciders = every operator. Commit and push (`references/sync-discipline.md`). Close each operator's "Attend the first convene" gate.

## Regular convene

1. **Open the package.** Find the convene prep package (a Readouts row of kind convene-prep dated within 2 days, or the page linked from the invite). Missing: run ledger-helpers "Convene prep" now, by hand, in this session.
2. **Forecasts.** Walk every milestone at risk or miss, owner first: keep the date, re-date (only the deadline-change decider for that node, `references/dci.md`), drop, or add a dependency. Every change is a row update with evidence "convene <date>" and a Helper log row under the person who made it.
3. **Open decisions.** For each, show D, C, I. Consulted not yet consulted: it waits. Deciders present and every one says yes: record it (decision log plus Decisions row). Flagged types need each decider's own yes; nobody relays.
4. **Scenarios.** Any trigger fired since the last convene: read the case's response, decide whether the venture is now living in that case. Switching base is a goal change under DCI.
5. **Held items.** Remind each person of their held count. Promotion happens in ledger-vault on the person's own machine, never in the shared meeting.
6. **Stress-test (optional, when asked).** "Stress-test the replan with the council": if the council is detected (`references/council-tether.md`), convene it on the changed nodes with the tether's context offer; findings return as evidence on the assumptions register, never as a verdict. If not detected, run ledger-critic on the changed nodes instead.
7. **Relock.** Read back every change in one list. Each operator says yes. Write `docs/canon/goal-tree.md` "Last relocked" and a revision-log line, commit and push. Roadmap surgery beyond re-dating (reorder, kill, move, rescope) is handed to ledger-replan with the convene's decisions as its input.

## The meeting yes

When the convene is recorded, the meeting intake applies `references/dci.md`, "The flag and the meeting yes" afterwards. This skill never treats an unrecorded verbal yes as approval of a flagged type: it records the decision with each decider's yes typed by that decider at their own keyboard or via the recording.

## Outputs

`docs/governance/raci.md` (first convene), `docs/canon/goal-tree.md` revision, decision-log entries, Notion row updates, Helper log rows, gates for absent operators, a one-paragraph relock summary printed at the end.
