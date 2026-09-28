# BDLC venture registry (account-level: ~/.claude/bdlc/registry.md)

One line per venture this account runs. bdlc-setup appends; bdlc-reporting's portfolio
view and the shared watchdog routine read it. Never holds content - pointers only.

| venture_slug | repo | local path | notion venture page | operator | mentor | investor | added | plugin version |
|---|---|---|---|---|---|---|---|---|
| {{slug}} | {{owner/repo}} | {{/abs/path/on/THIS/machine}} | {{notion url}} | {{name}} | {{name}} | {{name}} | {{YYYY-MM-DD}} | {{x.y.z}} |

The `plugin version` column (0.11.0) is the bdlc plugin version installed on THIS machine
when the row was written or last refreshed: bdlc-setup writes it, bdlc-doctor check 13
refreshes it after every pull, and bdlc-reporting's portfolio view reads it so the mentor
can see which machine is behind. A row without the column (written before 0.11.0) is
reported by the doctor and filled on the next run.
