# Operating rhythm: {{venture_name}}

<!-- docs/governance/operating-rhythm.md. Brief section 4. The readout table: readout,
audience, cadence, purpose, format. ledger-readout drafts each one; the readout routine
pre-drafts on this cadence; the watchdog flags misses after readout_overdue_grace_hours
(config). Timezone and weekdays come from config. -->

- Status: {{draft | sparred | locked}}
- Timezone: {{timezone}}

## The readouts

| Readout | From -> to | Cadence | Purpose | Format | Drafted by | Template |
|---|---|---|---|---|---|---|
| Operator check-in | operator -> mentor | weekly ({{readout_day}}) | what moved, what is stuck, what I need | 10 lines, spoken or written | operator | readout-operator.md |
| Pipeline readout | operator -> mentor | weekly ({{readout_day}}) | agent-observed pipeline + operator annotation | table + notes | agent, operator annotates | readout-operator.md (pipeline section) |
| Investor readout | operator -> investor, mentor present | monthly (day {{investor_readout_day}}) + every phase gate | burn vs budget, KPIs vs gate, decisions needing the investor, asks | one page | agent drafts, operator owns | readout-investor.md |
| Phase gate | all three | per closeout | gate metrics vs targets; advance, extend, or kill | closeout.md + investor readout | ledger-closeout | closeout.md |

## What "missed" means

- A readout is `due` at its cadence slot, `overdue` after `readout_overdue_grace_hours`,
  and `missed` if the next slot arrives first. Misses are logged in the Notion Readouts
  database with `status: missed` and reported by ledger-reporting. Nobody backfills a
  missed readout with a fabricated one.

## Standing agenda additions

<!-- Items the mentor or investor asked to see every time. -->

- {{e.g. the assumptions register delta since last readout}}
- {{e.g. decisions awaiting with-review approval}}

## Meetings that are NOT readouts

<!-- Working sessions, partner calls, etc. Listed so the watchdog does not chase them. -->

- {{...}}

## Revision history

- {{date}} - {{phase N closeout}}: {{what changed}}
