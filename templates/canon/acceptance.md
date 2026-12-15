# Acceptance: epic {{N}}.{{M}} {{title}} - {{venture_name}}

<!-- docs/phase-N/epic-M/acceptance.md. Written by ledger-acceptance. Scored criteria
(AUTOMATED) are computed by the agent with the query shown; reported criteria (REPORTED)
are filled ONLY from what the operator said, quoted, with `answered by:`. The approver
comes from the epic's type and tier. "accept" flips the Notion state to accepted. -->

- Epic type: {{type}} | Tier: {{tier}} | Owner: {{name}}
- Approver(s) for this type: {{operator | mentor | mentor + investor | NDLC merge + operator}}
- Started: {{date}} | Time-box ended: {{date}} | Within time-box: {{yes | no, by n days}}
- Result: {{accepted | kicked back | parked | killed}} on {{date}} by {{name}}

## Scored criteria (AUTOMATED - agent-observed)

| # | Criterion | Query run | Observed value | Pass |
|---|---|---|---|---|
| AC-1 | {{text}} | {{connector + exact query, run {{timestamp}}}} | {{value}} | {{yes | no}} |
| AC-3 | {{text}} | {{file check / URL + status}} | {{...}} | {{...}} |

<!-- A criterion the agent could not observe (connector off, query failed) is NOT
scored as pass; it is marked `unobservable` and routed to the operator as REPORTED
for this run, with the reason. -->

## Reported criteria (REPORTED - operator-reported, mentor reads)

| # | Criterion | Operator's report (quoted) | Answered by | Mentor read |
|---|---|---|---|---|
| AC-2 | {{text}} | "{{exact words}}" | {{name}}, {{date}} | {{ok | question: ...}} |

## Type-specific acceptance

<!-- Keep the matching block. -->

- Build: NDLC PR {{url}} merged on {{date}} (AUTOMATED); operator walkthrough: "{{quote}}"
- Outreach: pipeline metrics above + operator report on conversations that are not in the CRM
- Research: document at {{path}}; mentor review: {{approve | revise: ...}}
- Setup: walkthrough checklist - {{n}}/{{m}} steps demonstrated
- Content: artifact at {{path/url}}; metric {{KPI}} = {{value}} ({{source}})
- Finance/Legal: document at {{path}}; mentor sign-off {{date}}; investor sign-off {{date}}

## Gate contribution

- {{KPI}}: before {{value}} -> after {{value}} ({{source}}, {{date}})

## Live fixes made during acceptance (documents only, within the guardrail)

- {{file}}: {{what changed}} - {{why}}

## Deviations surfaced (from deviations.md)

- {{item}} -> {{closeout patch candidate | decision D-nnn | dropped}}

## What the operator learned (operator's own words)

"{{quote}}" - answered by {{name}}

## Kick-back (if not accepted)

- Reason: {{...}} | Back to state: {{in-progress | planned}} | Next check: {{date}}
