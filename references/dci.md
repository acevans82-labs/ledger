# DCI: decider, consulted, informed

Who decides what, in one table per venture. Plan decision 5, amendments 33, 34 and 35.
DCI replaces the 1.x DIC and RACI shapes. `docs/governance/raci.md` keeps its filename
for the 2.0 release only (so 1.x citations do not break) and holds the DCI table;
2.1 moves it to `docs/governance/dci.md`.

## The three columns

- **Decider (D).** Who decides. More than one decider means all must agree; one no is a
  no. A decision with two deciders is one gate row per decider, and it closes only when
  every row is answered yes.
- **Consulted (C).** Must be talked to before the deciders decide. Consultation is
  recorded (a comment, a meeting passage, a message) and cited on the decision.
- **Informed (I).** Told after. The decision log entry plus a mention is enough.

## The decision-type table

Filled at the first convene of any venture with more than one operator (the convene
script below). A solo venture gets the default tier rows below silently and skips only
the convene that fills it (amendment 33), so a mentor's review and escalate tiers keep
working exactly as in 1.x. An unmigrated `.bdlc` venture keeps its 1.x DIC or RACI doc
untouched (amendment 48).

| Decision type | Decider | Consulted | Informed | Always needs explicit human approval |
|---|---|---|---|---|
| Budget (above the decide-and-inform cap) | | | | yes |
| Hiring and contractors | | | | yes |
| Pricing | | | | yes |
| Goal change (add, drop, re-measure a goal) | | | | yes |
| Deadline change (re-date a milestone) | | | | no |
| Legal and contracts | | | | yes |
| Partner terms | | | | yes |
| Capital, entity, equity | | | | yes |
| Kill line reached on a bet | | | | yes |
| Phase or project gate | | | | yes |
| Spend under the cap | | | | no |
| Content and outreach | | | | no |

Rows can be added. Every row must name at least one decider before the convene closes.

**The tiers become default rows** (amendment 34). A venture migrating from 1.x starts
with: decide-and-inform = the operator decides, the mentor is informed, no flag;
decide-with-review = the mentor decides, the operator is consulted, flag yes;
escalate = the mentor and the investor decide together, flag yes. Spend thresholds and
graduation at closeout (`references/governance.md`) carry over unchanged: graduation
moves a decision type's decider, it does not create a tier.

## Overrides

Any goal, bet or project may override a row for itself ("on the Kiosk project, Paul
decides pricing"). The override lives on the node (`DCI override` in the goal tree) and
wins over the venture table for that node and its children. The doctor lists overrides
so nobody forgets they exist.

**Who may change a deadline is a DCI answer**, never a hard-coded rule. The forecast
ladder escalates to the deadline-change decider for the node (`references/helpers.md`).

## The flag and the meeting yes

A row with the flag always needs a decider's explicit yes; no helper may decide it, at
any confidence. A clear yes in a recorded meeting counts as that approval only when
every decider's yes is in the transcript or the notes, attributed to that speaker
(amendment 35). The meeting intake then:

1. closes each decider's gate row with the passage cited (meeting id, time, speaker);
2. writes the decision log entry;
3. notifies each decider with a one-step undo ("say `undo <decision id>` within 48 hours
   and it reverts").

A yes from one decider of two, a paraphrase, or a "sounds fine" from someone not named
as decider leaves the gate open, with the passage attached as context.

## The convene script (first multi-operator convene)

Run by `ledger-convene`. About 20 minutes. Every operator present, or the convene waits.

1. Read the decision-type table aloud with the defaults above.
2. For each row: who decides? Write names, not roles. Two names means both must agree;
   say so out loud.
3. For each row: who must be talked to first? Who is told after?
4. For each row: does it always need explicit approval? Default from the table.
5. Ask: "Is there any project where this table is wrong?" Record overrides.
6. Read back the deadline-change row specifically: it decides where every forecast
   escalation lands.
7. Every operator says yes to the table. The table is relocked and committed; the
   decision log records the relock.
