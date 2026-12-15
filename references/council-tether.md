# The council tether

The Ledger and the council are separate products; each works alone and each detects the
other (plan decisions 24 to 27, amendment 43). The council's half is its `skills/tether`
(council engine 1.4.0, `acevans82-labs/council`). This is the Ledger's half. Skill:
`ledger-council`.

## Detecting the council

The council is present for this person when either is true:
- a council workspace is on this machine: a folder with `council.md` and an `engine/`
  submodule whose `.claude-plugin/plugin.json` version is 1.4.0 or later; the path is
  recorded once in `~/.claude/ledger/council.md` (personal);
- the council plugin is installed and its skills list includes `tether`.

Engine older than 1.4.0: say "your council engine predates the tether; update it from
your council workspace" and stop. No council: offer ledger-validate or ledger-critic
instead. The Ledger never edits a council workspace's `engine/` folder.

## Convening on a node

Any node: a goal, bet, project, milestone, scenario, or an escalated assumption. The
brief is written into the council workspace as a new effort's `brief.md` with a
`## Tether` block (shape in the council's `skills/tether`), and the person then runs the
council's own intake and run planning there (budget first, the person's go). The Ledger
never fires a council round itself.

**Context proposal.** The Ledger lists the context that bears on the node, each item
include or exclude with a reason, drawn only from what the launching person can see. The
person says "ignore <item>" or "include <item>"; their word wins. Vault items are listed
separately and marked local only.

**Vault material** (amendment 43). If any included item comes from a vault, the brief
says `vault material: present`; the round runs locally only and writes into that vault.
Nothing reaches the venture until ledger-vault's promotion interview.

## The return

Findings come back as evidence, never a verdict (decision 25): the council writes
`docs/validation/<date>-council-<effort>.md` in the venture repo (or the vault, when
vault material was present) and one evidence line per assumption id. The Ledger adds
those lines to the assumptions register's evidence column and to the Goals row's bet
fields; the critic or the convene decides what they mean. The council never changes a
Ledger state, never writes a critic pass, never closes a gate.
