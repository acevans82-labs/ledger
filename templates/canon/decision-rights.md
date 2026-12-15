# Decision rights: {{venture_name}}

<!-- docs/governance/decision-rights.md. Brief section 4. Three tiers; spend thresholds
and categories per tier mirror .ledger/config.md (config is the machine copy, this is the
human one - ledger-doctor diffs them). Every epic and every decision-log entry carries a
tier. Closeout asks what graduated from decide-with-review to decide-and-inform: that
table at the bottom is the mentorship progress bar. -->

- Status: {{draft | sparred | locked}}
- Holders: operator {{name}} | mentor {{name}} | investor {{name}}

## The three tiers

| Tier | Who decides | Before or after | Spend up to | Categories |
|---|---|---|---|---|
| `decide-and-inform` | operator alone | decide, then log it | {{amount}} | {{e.g. supplies, listing copy, software under {{x}}/month}} |
| `decide-with-review` | operator proposes, mentor approves | approval BEFORE live | {{amount}} | {{e.g. pricing, partner terms, contracts, contractor hires}} |
| `escalate` | mentor + investor | approval BEFORE live | no cap | {{e.g. capital, entity, equity, kill criteria, phase gates}} |

Defaults: any spend above the `decide-with-review` cap is `escalate`. Anything not listed
in a category is `decide-with-review` until this table says otherwise.

## How a decision moves through a tier

1. Operator writes the decision (what, why, cost, reversibility) in the decision log
   with `status: proposed` and the tier.
2. `decide-and-inform`: status -> `decided`; the mentor reads it in the next check-in.
3. `decide-with-review`: the session notifies the mentor (per config); mentor replies
   approve / revise / escalate; status updates; only then does the operator act.
4. `escalate`: the session notifies mentor and investor; both must approve; it is an
   agenda item at the next investor readout if not resolved sooner.

## Reversibility rule

A decision that is cheap to reverse may drop one tier with the mentor's standing consent
recorded here: {{list or "none yet"}}.

## Graduation log (the mentorship progress bar)

<!-- Closeout appends. A category moving DOWN a tier is progress; moving UP is a
regression and gets a reason. -->

| Date | Category | From | To | Decided by | Why |
|---|---|---|---|---|---|
| {{date}} | {{category}} | decide-with-review | decide-and-inform | {{mentor}} | {{evidence: n decisions of this kind made well}} |

## Assumptions this doc leans on

- {{A-nn}} - {{claim}}
