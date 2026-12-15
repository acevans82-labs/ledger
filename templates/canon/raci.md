# Roles and decisions (DIC or RACI): {{venture_name}}

<!-- docs/governance/raci.md. Brief section 4 and checklist section 12. The filename
stays raci.md whatever the shape, so citations never break. The shape comes from
decision_model in .ledger/config.md (references/governance.md, "The decision model"):
dic (default) = Decide / Inform / Consult, for the common case where the doer and the
owner are the same person; raci = the full table, only for real teams where they are
different people. Generate ONE of the two tables below and delete the other. One row per
domain. Epic owners come from here - ledger-scoping will not assign an owner this table
does not support. Discovery cannot finish without this doc. -->

- Status: {{draft | sparred | locked}}
- Decision model: {{dic | raci}} (from `.ledger/config.md`)
- People: operator {{name}} | mentor {{name}} | investor {{name}} | other {{names or none}}

## The table (dic mode, the default)

<!-- Decides = one name, makes the call and does or directs the work. Consulted = asked
BEFORE it goes live (the decide-with-review mentor seat lives here, with a veto).
Informed = told after, usually via the decision log or a readout. -->

| Domain | Decides | Consulted (before live) | Informed (after) | Notes |
|---|---|---|---|---|
| Lead generation | {{name}} | {{name or none}} | {{name}} | {{...}} |
| Partner relationships | {{...}} | {{...}} | {{...}} | {{...}} |
| Property / product operations | {{...}} | {{...}} | {{...}} | {{...}} |
| Finance and books | {{...}} | {{...}} | {{...}} | {{...}} |
| Websites / tech | {{...}} | {{...}} | {{...}} | {{Build epics: agent-drafts/operator-approves unless a human Decides}} |
| Legal | {{...}} | {{...}} | {{...}} | {{...}} |
| Investor relations | {{...}} | {{...}} | {{...}} | {{...}} |
| {{add domains}} | | | | |

## The table (raci mode; only when decision_model: raci)

<!-- R = Responsible (does it), A = Accountable (answers for it, one name only),
C = Consulted, I = Informed. Use only when the doer and the owner are different
people - a real team. -->

| Domain | R | A | C | I | Notes |
|---|---|---|---|---|---|
| Lead generation | {{name}} | {{name}} | {{name}} | {{name}} | {{...}} |
| Partner relationships | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| Property / product operations | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| Finance and books | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| Websites / tech | {{...}} | {{...}} | {{...}} | {{...}} | {{Build epics: agent-drafts/operator-approves unless a human is R}} |
| Legal | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| Investor relations | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| {{add domains}} | | | | | |

<!-- Default when the operator does not know: operator Decides (dic) or is R and A
(raci); record "default - skill's" in Notes and flag it. -->

## Decision tier holders

<!-- The tiers map onto DIC directly (references/governance.md): decide-and-inform =
operator Decides, mentor Informed; decide-with-review = operator Decides, mentor
Consulted with a veto before live; escalate = mentor + investor Decide. -->

| Tier | Holder(s) | Override from config? |
|---|---|---|
| decide-and-inform | {{operator}} | {{no}} |
| decide-with-review | {{operator}} proposes, {{mentor}} approves | {{no}} |
| escalate | {{mentor}} + {{investor}} | {{no}} |

## Gaps: roles with no human

<!-- A named gap is a hiring or partnering assumption in assumptions.md. -->

| Gap | Covered by (interim) | Assumption |
|---|---|---|
| {{e.g. websites/tech has nobody who Decides}} | {{agent drafts, operator approves}} | {{A-nn}} |

## Epic owner eligibility

dic mode: an epic owner must be the Decides name for the epic's domain. raci mode: an
epic owner must be R or A for the epic's domain. Exceptions are logged in the decision
log with tier `decide-with-review`.

## Revision history

- {{date}} - {{closeout / replan}}: {{what changed}}
