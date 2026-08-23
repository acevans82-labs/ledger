# Assumptions register: {{venture_name}}

<!-- docs/canon/assumptions.md. Brief section 4 and checklist section 9. Every claim the
plan depends on. Built from every "I don't know" in the interview and every number given
without a source. Mirrored to the Notion Assumptions database (one row per entry; the
file is authoritative, Notion is the reading surface). The critic checks every plan
against this register: leaning on an `unconfirmed` entry is an ESCALATE finding. -->

- Status counts: unconfirmed {{n}} | confirmed {{n}} | refuted {{n}}
- Read back to the operator on: {{date}} ("{{operator}}, these are the things the plan is
  betting on without proof.")

## Entry format

Each entry: id, claim, status (`unconfirmed | confirmed | refuted`), the evidence that
WOULD settle it, owner, which canon doc leans on it, which epic (if any) is testing it.
Ids are stable: never renumber; a refuted entry stays in the table with its evidence.

## Register

| Id | Claim | Status | Evidence that settles it | Owner | Leaned on by | Tested by |
|---|---|---|---|---|---|---|
| A-01 | {{claim}} | unconfirmed | {{e.g. three competitor quotes}} | {{name}} | {{offer.md}} | {{epic 0.2 | -}} |
| A-02 | {{claim}} | unconfirmed | {{...}} | {{...}} | {{...}} | {{...}} |
| A-03 | {{claim}} | confirmed ({{date}}) | {{the evidence actually obtained}} | {{...}} | {{...}} | {{...}} |
| A-04 | {{claim}} | refuted ({{date}}) | {{what was found instead}} | {{...}} | {{...}} | {{...}} |

## Status changes

<!-- Append-only. A status change also lands in the decision log if it changed a plan. -->

- {{date}} A-nn unconfirmed -> confirmed: {{evidence}}, recorded by {{name}}
- {{date}} A-nn unconfirmed -> refuted: {{evidence}}; consequence: {{replan | canon patch}}

## Critic passes

<!-- `## Critic Pass N` headings append below when the register itself is sparred. -->
