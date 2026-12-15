# Decision log: {{venture_name}}

<!-- docs/governance/decision-log.md. Brief section 4. What, why, tier, who decided,
date. Append-only; never rewrite an entry - add a new one that supersedes it. Mirrored
to the Notion Decisions database (one row per entry; file authoritative), by
ledger-discovery Stage 2 step 8 for the seed entries and by whichever skill writes a later
entry in the same step it writes it (ledger-critic on an escalation, ledger-acceptance on an
approval, ledger-closeout, ledger-replan, and ledger-inbox for every gate answered from a
person's own machine). The `Category:` line (0.11.0) must match an option
of the Decisions database's Category select so the mirrored row is never blank. The operator
learns from reading this, so the "why" is written for a learner, not as a receipt. -->

- Entries: {{n}} | proposed {{n}} | awaiting review {{n}} | decided {{n}} | superseded {{n}}

## Entry format

```
## D-{{nnn}} {{short title}}
- Date: {{YYYY-MM-DD}}
- Tier: {{decide-and-inform | decide-with-review | escalate}}
- Category: {{one of the categories in docs/governance/decision-rights.md, spelled as the Notion Decisions database's Category select spells it}}
- Status: {{proposed | awaiting-review | decided | superseded by D-nnn}}
- Proposed by: {{name}}
- Decided by: {{name(s)}} on {{date}}
- Epic: {{N.M title | none}}
- Cost: {{amount or none}} | Reversible: {{yes cheaply | yes at cost | no}}
- What: {{the decision in one or two sentences}}
- Why: {{the reasoning, including the option NOT taken and why}}
- Leans on: {{A-nn, A-nn | none}}
- Review note (mentor, with-review and escalate only): {{approve | revise: ... | escalate: ...}}
- What the operator learns: {{one line, written for the learner}}
```

## Entries

## D-001 {{title}}
- Date: {{...}}
- Tier: {{...}}
- Category: {{...}}
- Status: {{...}}
- Proposed by: {{...}}
- Decided by: {{...}}
- Epic: {{...}}
- Cost: {{...}} | Reversible: {{...}}
- What: {{...}}
- Why: {{...}}
- Leans on: {{...}}
- Review note: {{...}}
- What the operator learns: {{...}}

<!-- next entry appends here -->
