---
name: ledger-council
description: Convene the council (the separate council product, not the Board personas of ledger-critic's consult mode) on any node of a Ledger venture's plan - a goal, bet, project, milestone, scenario or escalated assumption - and bring its findings back as evidence on the assumptions register, never as a verdict. Detects the council workspace or plugin on this machine, proposes what venture context to include and exclude from what this person can see, takes "ignore" and "include" instructions, writes the tethered brief into the council workspace, keeps vault material local, and files the returned evidence. Use when the user says "convene the council on <node>", "ask the council about bet B-2", "send A-07 to the council", "council this assumption", "bring back the council's findings", or "file the council evidence".
---

# Ledger-Council Skill

Doctrine: `references/council-tether.md` (read it first). Works on both layouts: on a 1.x layout the nodes are assumptions and Research epics only (the 0.12.0 touch points); on 2.0 any node.

## Convene

1. **Detect** the council (`references/council-tether.md`, "Detecting the council"). Not present or engine older than 1.4.0: say so in one line and offer ledger-validate.
2. **Name the node.** Resolve it in the goal tree (2.0) or the assumptions register. Collect the assumption ids it leans on.
3. **Propose context.** List canon files, goal-tree neighbours, milestones and forecasts, scenarios, recent decisions, each marked include or exclude with a one-line reason. List this person's vault items separately as local only (from `~/.claude/ledger/vaults.md`; never shown to anyone else, never written to the venture). Ask once: "Anything to ignore or include?" Apply the answer.
4. **Write the brief** into the council workspace: a new effort folder under the bench the person names (or the venture's bench, created once from the `founder-venture` preset by the council's own bench skill), `brief.md` with the question, the `## Tether` block, and the included material copied into `documents/` with source paths. Vault material present: set `vault material: present` and tell the person the round must run locally.
5. **Hand over.** Tell the person to continue in the council workspace with the council's intake and run planning (the council plans budget and gets their go). The Ledger does not fire the round.

## Bring back

When the round closes, the council has written `docs/validation/<date>-council-<effort>.md` (in the venture, or in the vault when vault material was present). On "file the council evidence":
1. Read the report; for each assumption id, add its evidence line to `docs/canon/assumptions.md` (evidence column, citing council ledger IDs) and, on 2.0, to the bet's Goals row (as evidence text; Forecast untouched).
2. Never change an assumption's status, a forecast, a gate or a state from council output. Create one Tasks row for the node's owner: "Council evidence filed on <node>: review at the next convene or critic pass".
3. Commit and push (`references/sync-discipline.md`). If the report sits in a vault, run ledger-vault's promotion interview instead of steps 1 and 2.
