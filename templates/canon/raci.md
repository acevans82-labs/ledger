# Roles and responsibilities (RACI): {{venture_name}}

<!-- docs/governance/raci.md. Brief section 4 and checklist section 12. One row per
domain; a name in R and A for every domain. Epic owners come from here - bdlc-scoping
will not assign an owner this table does not support. Discovery cannot finish without
this doc. R = Responsible (does it), A = Accountable (answers for it, one name only),
C = Consulted, I = Informed. -->

- Status: {{draft | sparred | locked}}
- People: operator {{name}} | mentor {{name}} | investor {{name}} | other {{names or none}}

## The table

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

<!-- Default when the operator does not know: operator is R and A; record "default -
skill's" in Notes and flag it. -->

## Decision tier holders

| Tier | Holder(s) | Override from config? |
|---|---|---|
| decide-and-inform | {{operator}} | {{no}} |
| decide-with-review | {{operator}} proposes, {{mentor}} approves | {{no}} |
| escalate | {{mentor}} + {{investor}} | {{no}} |

## Gaps: roles with no human

<!-- A named gap is a hiring or partnering assumption in assumptions.md. -->

| Gap | Covered by (interim) | Assumption |
|---|---|---|
| {{e.g. websites/tech has no R}} | {{agent drafts, operator approves}} | {{A-nn}} |

## Epic owner eligibility

An epic owner must be R or A for the epic's domain. Exceptions are logged in the decision
log with tier `decide-with-review`.

## Revision history

- {{date}} - {{closeout / replan}}: {{what changed}}
