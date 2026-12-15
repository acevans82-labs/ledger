# Ledger venture registry (account-level: ~/.claude/ledger/registry.md)

One line per venture this account runs. ledger-setup appends; ledger-reporting's portfolio
view and the shared watchdog routine read it. Never holds content - pointers only.

| venture_slug | repo | local path | notion venture page | operator | mentor | investor | added | plugin version |
|---|---|---|---|---|---|---|---|---|
| {{slug}} | {{owner/repo}} | {{/abs/path/on/THIS/machine}} | {{notion url}} | {{name}} | {{name}} | {{name}} | {{YYYY-MM-DD}} | {{x.y.z}} |

The `plugin version` column (0.11.0) is the ledger plugin version installed on THIS machine
when the row was written or last refreshed: ledger-setup writes it, ledger-doctor check 13
refreshes it after every pull, and ledger-reporting's portfolio view reads it so the mentor
can see which machine is behind. A row without the column (written before 0.11.0) is
reported by the doctor and filled on the next run.

## Watchdog (0.12.0; account-level, written by ledger-setup item 17, read by ledger-doctor check 18)

- watchdog_trigger_id: trig_...
- watchdog_environment: ledger-cheap (env_...)
- watchdog_cron: 23 12-23,0-2 * * *
- watchdog_sources: <slug>, <slug>   (update when a venture is added or retired)
- routines_ui_last_read: YYYY-MM-DD   (the list API stops at 20 routines; a human read of claude.ai/code/routines is the ground truth for name clashes)
