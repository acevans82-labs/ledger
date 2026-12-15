# Phase {{N}} closeout: {{phase_name}} - {{venture_name}}

<!-- docs/phase-N/closeout.md. Written by ledger-closeout when every epic of the phase is
accepted, parked, or killed. The phase GATE is decided here by its holders (mentor +
investor, tier escalate) on gate metrics, never on epic count. Produces: the gate
decision, the investor brief, canon patches for human approval, decision-rights
graduation, and the look-back/look-forward that feeds the next phase's scoping. -->

- Phase state: gate-pending -> {{closed | extended to {{date}} | killed}}
- Gate holders: {{mentor}}, {{investor}} | Decided on: {{date}} | Decision: D-{{nnn}}
- Started: {{date}} | Target end: {{date}} | Actual: {{date}} ({{on time | n days late}})

## Gate metrics vs targets

| KPI | Target | Actual | Source | Met |
|---|---|---|---|---|
| {{K1}} | {{...}} | {{value}} | agent-observed ({{query}}, {{date}}) | {{yes | no}} |
| {{K2}} | {{...}} | "{{quote}}" | operator-reported by {{name}} | {{yes | no}} |

Kill criteria checked: {{none triggered | TRIGGERED: ...}}

## Gate decision

{{advance | extend | kill}} - because {{reasoning written for a learner}}. Dissent, if
any: {{name}}: "{{quote}}".

## Stage decision

<!-- Brief section 4b. Decided right after the go/no-go, by the same gate holders, on
the gate evidence above. promote = the phase's earns_stage is now the venture's stage;
hold = stage unchanged (a hardening phase, or the gate passed on conditions that do not
yet cover the stage's "what must be true"); demote = a fired kill criterion or a refuted
assumption invalidated an earlier gate. Scalable and Investable need the investor's
explicit button. Recorded in the decision log at escalate and in Notion Ventures.stage. -->

- Phase declared earns_stage: {{stage | none}}
- Stage before: {{stage}} (earned at {{phase N closeout | discovery}})
- Decision: {{promote to {{stage}} | hold at {{stage}} | demote to {{stage}}}}
- Gate evidence for the stage's "what must be true": {{metric: value vs target (source)}}, ...
- Confirmed by: {{mentor}} + {{investor}} (investor's button required for Scalable / Investable) on {{date}} | Decision: D-{{nnn}}
- Stage after: {{stage}}

## Money

| Line | Budget | Actual | Source |
|---|---|---|---|
| Cash spend | {{...}} | {{...}} | {{quickbooks | operator-reported}} |
| Operator hours x rate | {{...}} | {{n}} h x {{rate}} = {{...}} | {{hours_source}} |
| Total burn | {{...}} | {{...}} | computed |
| Runway remaining | - | {{n}} months | economics.md arithmetic |

## Epics

| Epic | Title | Type | Result | Time-box | Deviations |
|---|---|---|---|---|---|
| {{N}}.1 | {{...}} | {{...}} | {{accepted | parked | killed}} | {{within | over by n}} | {{n items}} |

## Assumptions register delta

- Confirmed this phase: {{A-nn}} ({{evidence}}), ...
- Refuted this phase: {{A-nn}} ({{evidence}}) -> consequence: {{...}}
- Still unconfirmed and load-bearing for Phase {{N+1}}: {{A-nn}}, ...

## Canon patches (proposed; human-approved before applied)

| Doc | Change | From epic / deviation | Approved by |
|---|---|---|---|
| {{docs/canon/offer.md}} | {{price basis updated to ...}} | {{N.2 / dev-3}} | {{pending | name, date}} |

## Decision-rights graduation (the mentorship progress bar)

| Category | From | To | Evidence | Approved by |
|---|---|---|---|---|
| {{...}} | decide-with-review | decide-and-inform | {{n decisions of this kind, all sound}} | {{mentor}} |

## Look-back

- What worked: {{...}}
- What did not: {{...}}
- What the operator learned (their words): "{{quote}}"
- What the mentor would coach differently: {{...}}
- Missed readouts this phase: {{n}} (from Notion Readouts)

## Look-forward (feeds ledger-scoping for Phase {{N+1}})

- Proof the next phase must produce: {{...}}
- Bottleneck that will break first: {{from operations.md}}
- Capital needed and what it buys: {{from investment-thesis.md}}
- Replan needed? {{no | yes: ...}} -> {{ledger-replan}}

## Investor readout

Filed at {{docs/phase-N/readout-investor-{{date}}.md}}; Notion Readouts row {{url}}.
