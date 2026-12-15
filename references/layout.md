# Layout: 1.x or 2.0, and what each skill does on each

The Ledger 2.0 ships into live 1.x ventures (total-recall, ASS, Harbor Lane, SP Sliders).
Pulling 2.0 must change nothing for them until their operator runs the migration (plan
amendments 44, 48, 53). Every skill and routine applies this rule first.

## Detecting the layout

1. `.ledger/config.md` exists and has `layout: 2.0` -> **2.0 layout**.
2. Else `.ledger/config.md` exists without `layout:` -> 2.0 file paths, 0.12.0 behavior
   (a half-migrated venture; ledger-doctor flags it and offers to finish ledger-migrate).
3. Else `.bdlc/config.md` exists -> **1.x layout**. Read every config path from `.bdlc/`
   instead of `.ledger/`.
4. Else no venture here.

Personal files follow the same order: `~/.claude/ledger/` first, `~/.claude/bdlc/`
second (registry, update snooze).

## What changes on a 1.x layout

On a 1.x layout a 2.0 skill runs 0.12.0 behavior:

- no 2.0 database is read or written (Seats, Goals, Milestones, Scenarios, Decision
  Types, Helpers, Helper log);
- `docs/governance/raci.md` is never regenerated as the DCI table; the DIC or RACI shape
  in config stands;
- no forecast ladder, no helper register, no vaults, no convene;
- every 0.12.0 trigger phrase and gate Phrase still works (they are carried in the 2.0
  skills' descriptions);
- the critic ruleset's 2.0 checks (DCI, scenarios, goal tree) are skipped
  (`references/critic-ruleset.md`, "2.0 checks").

The one 2.0 behavior a 1.x venture does get: ledger-doctor offers the migration once per
session in one line ("This venture is on the 1.x layout. Say `migrate to the ledger`
when you are ready."), and check 13 reports lost repo access instead of going silent.

## Routines

The 0.12.0 critic, readout and watchdog routine prompts on live accounts name
`bdlc-critic`, `bdlc-readout`, read `.bdlc/config.md` and the plugin's reference files.
They keep working: the two alias skills stay callable by exact name until 2.1, and every
2.0 addition to the shared reference files is gated on the 2.0 layout. ledger-migrate
rewrites a venture's routine prompts from the 2.0 templates in the same run.
