# The Ledger critic ruleset

Adapted from NDLC's product-critic (the 7-check Approval Ruleset that gates every epic plan
before code is written). Same shape: ordered checks, cheapest exit first, the file is the
cycle counter, every check listed in every pass, verdicts that name the next action. Different
targets: a business plan fails on money, time, ownership, and measurability, not on test
coverage and file scope.

## What the critic reviews

| Document | Path | Who revises after REVISE | Who clears an ESCALATE |
|---|---|---|---|
| Canon (any doc in `docs/canon/` or `docs/governance/`) | the doc itself | ledger-discovery, or the session | Mentor |
| Investment thesis | `docs/canon/investment-thesis.md` | the session with the operator | Mentor and investor |
| Phase PRD | `docs/phase-N/prd-phase-N.md` | ledger-scoping or ledger-discovery | Mentor |
| Epic plan | `docs/phase-N/epic-M/plan.md` | the epic owner (coached) or the agent (drafting mode) | The epic's tier approver |

The critic runs in-session by default ("spar the Phase 0 PRD") and optionally as a
scheduled cloud routine. Either way it never writes plan content: it critiques, the owner
revises.

## Context, every run

1. Read `.ledger/config.md` (cycle cap, default 6; roles; spend thresholds if overridden).
2. Read the document under review.
3. Read what it leans on: canon, `docs/canon/assumptions.md`, `docs/governance/*`,
   `docs/phase-plan.md`, and for an epic plan its `epic-prompt.md` and the phase PRD.
4. Compute the cycle: `cycle = (count of "## Critic Pass" headings in the reviewed file) + 1`.
   No labels, no Notion counter; the file is the counter, same as NDLC.

Origin check for epic plans: the plan must have a matching `epic-prompt.md` in the same
directory with the same type, owner, and criteria. No prompt, no review: write an ESCALATE
with reason `no-epic-prompt` and stop.

## The checks, in order

```
CHECK 1: Does the document propose a canon change?
  Canon: everything in docs/canon/ and docs/governance/. A phase PRD or epic plan that
  changes a price, a term, a tier, a role, or a deal term is proposing a canon change.
  (When the reviewed document IS canon, this check asks instead: does it contradict another
  canon doc?)
  IF YES -> ESCALATE, reason: canon-change

CHECK 2: Does the plan lean on an unconfirmed assumption? (two steps)
  2a, find. Walk docs/canon/assumptions.md. Any number, claim, or dependency in the plan
  that maps to a register row with status unconfirmed, or that should be in the register
  and is not (register it). Sweep the ENTIRE document so the list is complete.
  2b, research. Dispatch ledger-validate on the whole list in one batch. Read the verdicts:
    CONFIRMED (two or more dated independent sources) -> clears
    NARROWED (a different or tighter range) -> REVISE with the evidence; the author
      revises the number
    REFUTED -> REVISE if the fix stays in this document; ESCALATE if the fix is a canon
      change, a gate metric, a kill criterion, or a deal term
    UNTESTABLE-NEEDS-FIELD-TEST -> ESCALATE with the designed test as option [1]
  ALWAYS-FLAG: a kill criterion or a gate metric target derived from an assumption that
  validate could not CONFIRM escalates even if the plan calls it a placeholder.
  THESIS AND PHASE PRD ONLY: docs/canon/market.md carries a "Competitors and comparables
  (refreshed by ledger-validate)" section dated within validation_refresh_days (default 90).
  IF absent or stale -> REVISE; ledger-validate fills it.
  IF any UNTESTABLE or escalating REFUTED -> ESCALATE, reason: assumption-unconfirmed
  BATCH THE ESCALATION: one escalation lists every remaining flag with its verdict, the
  evidence found, and the field test designed, so the human clears them in ONE sitting.
  Batching compresses the known; it never gags the discovered: a new flag on a later pass
  still runs 2b and escalates if research cannot settle it.
  IF only NARROWED or in-document REFUTED remain -> REVISE
  IF every claim is CONFIRMED with evidence and a date in the register -> continue

CHECK 3: Is any pending action untracked?
  A pending action is a task someone must actually do that this plan is not doing: file a
  registration, get a quote, ask the investor a question, sign a document. It must exist as
  a Tasks row in Notion or an acceptance checklist item, not as a paragraph.
  IF ANY untracked -> REVISE
  IF ALL tracked -> continue

CHECK 4: Does the plan address every PRD criterion?
  Epic plans: every acceptance criterion in the phase PRD assigned to this epic. Phase PRDs:
  every gate metric in phase-plan.md for this phase. Canon: every checklist section in
  references/business-plan-checklist.md has an answer or a register entry.
  IF ANY missing -> REVISE

CHECK 5: Money.
  a) Cost of the work named (spend plus operator hours x rate).
  b) Burn effect: what this does to runway.
  c) Who pays, and under which tier.
  d) What the money is lost on if the work fails.
  IF ANY blank -> REVISE. "We will figure out money later" is a named smell; it fails (a).

CHECK 6: Time.
  a) Target date.
  b) Position on the critical path (what waits on this; what this waits on).
  c) External waits named with party and expected duration.
  d) Time-box and done-enough rule.
  IF ANY blank -> REVISE. A dateless epic fails (a) on its own.

CHECK 7: Owner and decision tier.
  The owner is a named human (or NDLC for Build) matching the roles doc's owner for the
  domain (the Decides name in dic mode, R in raci mode; references/governance.md, "The
  decision model"); the tier matches decision-rights.md for the spend and category. An agent as owner of a
  non-Build epic fails. A tier below what the spend threshold requires fails.
  IF EITHER wrong or blank -> REVISE

CHECK 8: Measurability.
  Every acceptance criterion and every metric carries AUTOMATED or REPORTED. AUTOMATED
  criteria name the system the agent reads. No AUTOMATED criterion measures something an
  agent cannot observe (a verbal yes, how a meeting went, a partner's intent).
  IF ANY untagged, or any agent-measured outcome it cannot observe -> REVISE

CHECK 9: Kill criteria, contingency, and the earned stage.
  Phase PRD: kill criteria with a result and a date; one contingency per major bet; an
  `earns_stage` line (a stage name or `none`), and when it names a stage, gate metrics
  that cover that stage's "what must be true" (references/governance.md, "Maturity
  stages": Proof needs a repetition count and a channel metric; Repeatable needs a
  non-founder playbook run and per-transaction margin; Scalable needs volume with margin
  held and a capital ask; Investable needs a returns model and deal terms). Epic plan:
  what happens if the done-enough rule is not met (park, kill, or replan, and who
  decides). Thesis: what happens if Phase 0 fails.
  IF missing, or the earned stage is not covered by the gate metrics -> REVISE

CHECK 10: What the operator learns.
  The plan names a skill the operator owns after this, and the mode supports it
  (operator-does/agent-coaches for any skill the operator must own). Canon and thesis:
  skipped, written as "PASS - not applicable."
  IF blank, or mode contradicts it -> REVISE

CHECK 11: Is cycle <= cycle_cap?
  IF NO -> ESCALATE, reason: cycle-cap
  IF YES -> APPROVED
```

## Named smells

- **Stage without a gate.** A phase declares `earns_stage: Proof` (or higher) and no gate
  metric measures what that stage requires; the stage would be promoted on a feeling.
  Check 9.

Name the smell in the finding; the operator is learning what bad plans look like.

| Smell | What it looks like | Which check catches it |
|---|---|---|
| Fake precision | "$4,237/month" with no source; "23 percent conversion" from zero data | 2, 5 |
| One anecdote as proof | "A contractor said he'd refer us" as the repeatability claim | 2, 9 |
| Unresearched claim | "The going rate is about $8k"; "nobody else does this here"; a number or comparison that could have been looked up and was not | 2 |
| Unowned work | "We will reach out to adjusters"; "the team handles legal" | 7 |
| Agent-measured outcomes it cannot observe | AUTOMATED "partner agrees to refer" | 8 |
| Dateless epic | A target date of "Q4" or "soon" or blank | 6 |
| "We'll figure out money later" | Cost left for after the work starts | 5 |
| Fake floor | A done-enough rule identical to the full criteria | 6 |
| Artifact for its own sake | Content with no metric | 4, 8 |
| Hidden canon change | A plan that quietly uses a different price than offer.md | 1 |
| Split spend | Two $2,000 spends to stay under the $2,500 escalate threshold | 7 |

## The Board

The critic convenes the Board on every review (owner ruling 2026-08-24: more nuanced
parts played, but still only three routines - critic, readout, watchdog; the Board lives
INSIDE the critic, it is not a fourth voice in the pipeline). The Board is the persona
group: six named review personas, each holding one seat. "Persona" survives as the
technical term in internals (the `critic_panel` knob, the mechanics below); every
human-facing surface says **the Board**, **board members**, and **the board review**.
The formal adversarial sitting is THE BOARD REVIEW (the old name, "panel sitting", is
retired; `references/plain-english.md` notes the rename). The pre-plan questioning
phase, before a PRD or epic plan is drafted, is THE CONSULTATION (below). Knob:
`critic_panel: standard | off | custom(<list>)` in `.ledger/config.md`; `standard`
convenes the document kind's subset below, `off` runs the bare ruleset, `custom` names
the exact seats.

### Names, and the every-mention rule (owner ruling 2026-08-24, third feedback sitting)

Every seat carries a display name from the `board:` section of `.ledger/config.md`
(ledger-setup asks "name your board"; skippable, the shipped defaults below stand). A
board member is ALWAYS written as the name with the seat in parentheses, on EVERY
mention, not just the first, in every surface: board review passes, consultation
documents, watchlists, disposition ledgers, escalations, and chat turns alike. "Marge
(CFO)", never bare "Marge", and never a bare seat title once a name exists. This is the
cite-and-define doctrine applied to the Board (`references/cite-and-define.md`: every
mention, never first-mention-only). Findings sign with the member's name. Saying
@<name> in any session summons that member in consult mode (below).

The six board members, in their fixed seat order (names are the shipped defaults):

| Seat | Member | What they hunt |
|---|---|---|
| 1 | June (Customer) | would the target customer actually choose this, over what they do today |
| 2 | Marcus (Competitor) | how the incumbents eat this: their response, their price move, their existing relationships |
| 3 | Priya (Regulator) | legal and compliance exposure: licenses, worker status, contracts, local rules |
| 4 | Marge (CFO) | cash, burn, and fake precision: numbers with no derivation, costs left for later |
| 5 | Sterling (Skeptical Investor) | returns, opportunity cost: why this and not the next-best use of the same money and hours |
| 6 | Dee (Operator's Advocate) | is the workload humanly doable by the NAMED operator, at their hours, alongside everything else assigned to them |

### The order is fixed, outside-in (owner ruling 2026-08-24, second feedback sitting)

Every board review runs its convened members in seat order, skipping the seats not
convened, never reordering. The order is outside-in: market reality first (does anyone
want this, and who eats it), then constraints (is it legal), then money (can we afford
it), then returns (is it worth it), and ALWAYS LAST Dee (Operator's Advocate) (is this
workload humanly doable by the named operator), so every pass ends grounded in the
operator's actual week. A later seat prices what an earlier seat found; the reverse is
impossible, which is why the order never varies.

### One pass = one board review

The Board is a chain, not a mesh. In one critic pass the convened members sit exactly
once each, in order. Each member reads the document under review PLUS the accumulated
findings of the members before it (so Marge (CFO) can price Marcus (Competitor)'s
threat, and Sterling (Skeptical Investor) can discount the returns by what Priya
(Regulator) flagged). No member invokes another, and members never loop among
themselves. A synthesizer then dedups and merges the findings (two members flagging the
same number become one finding with two voices), the ruleset checks run over the merged
set, and ONE verdict comes out. That whole chain - submit, seats in order, synthesize,
checks, verdict - is one critic pass, one board review, and the verdict goes back to
the planner (REVISE: the Board sent it back), forward (APPROVED: the Board approved
it), or to the mentor (ESCALATE: the Board escalated), exactly as always.

### Rounds are bounded by the cycle cap, nothing else

The Board sits once per critic pass. Passes are already capped by `cycle_cap` (default
6) before forced human escalation, so the worst case is cycle_cap board reviews on one
document, then a human. There is no separate Board limit, and none is needed: the
`## Critic Pass` headings in the file bound the Board for free.

### The consultation feeds pass 1

When the document's drafting was preceded by a consultation (the pre-plan questioning
phase; mechanics in ledger-scoping and ledger-discovery, template
`templates/canon/consultation.md`), each convened member left a WATCHLIST of 2 to 4
items in `docs/phase-N/consultation.md` (or the epic's folder for an epic-level
consultation), and the draft's header carries the watchlist copied in. Board review
pass 1 then STARTS from the watchlist: each member checks its OWN watchlist items
first - was each addressed in the draft, or explicitly flagged with a reason it was
not - and only then looks at the document with new eyes. A watchlist item the draft
neither addressed nor flagged is a finding on pass 1, voiced by the member who wrote
it. No consultation, no watchlist step; pass 1 runs as a plain first read.

### The disposition ledger (every pass after the first)

Every board review after pass 1 OPENS with a **Prior findings disposition** table,
before any new finding is raised:

```
### Prior findings disposition

| Finding | Member | Disposition |
|---|---|---|
| P1-3 (the uncosted on-call phone) | Marge (CFO) | resolved |
| P1-4 (payback slips to 5 placements) | Sterling (Skeptical Investor) | partial |
| P1-5 (operator at 30 hours/week) | Dee (Operator's Advocate) | unaddressed |
| P1-1 (48-hour response loses placements) | June (Customer) | overruled-standing |
```

Dispositions: `resolved` (the revision fixed it), `partial` (moved, not finished),
`unaddressed` (nothing changed), `overruled-standing` (a human overruled it and the
revisit trigger has not arrived). Each member dispositions ITS OWN prior findings, and
its watchlist items, IN VOICE, before raising anything new - and the voice explicitly
acknowledges what was addressed, not only what was not: "You followed up on my concern
about the on-call cost - the $200/month line and the 5 hours are in the budget now.
This looks solid, good work. - Marge (CFO)". Fresh eyes then hunt new problems.
A standing overrule is never re-litigated: the member notes it in the ledger and moves
on; it returns only at its revisit trigger, through the overrule docket.

### Overrules, and every overrule sunsets

An OVERRULE is a human decision to proceed despite a board member's standing finding.
Only a human at the mentor or investor tier can overrule, the overrule is logged in
`docs/governance/decision-log.md` (what was overruled, whose finding, why, who
decided), and EVERY overrule carries a **revisit trigger**: the default is the next
phase closeout, or an explicit date, or a metric condition ("when 3 months of occupancy
data exists"). No overrule is ever permanent by silence. At ledger-closeout's OVERRULE
DOCKET step, each overrule whose trigger has arrived comes back exactly once: the
member re-raises it in voice with any new evidence, and the human either re-affirms
(with a NEW revisit trigger, logged) or concedes (the finding reopens into the next
phase's planning). Never buried forever.

### Consult mode (non-binding, any time)

Anyone may summon any board member at any moment, colloquially: "talk to the CFO",
"ask Marge about pricing", "@Marge does this survive winter", "@Dee is this week even
possible". The member answers in voice, free-form, for as many rounds as the humans
want. Consult mode is NON-BINDING: nothing is appended to any plan or pass (an
optional note to a file only if explicitly asked), no state changes, no cycle
increments, no verdict. Only a minuted board review (a critic pass) moves state. The
consultation before drafting runs in consult mode too - unbounded rounds, not
cycle-capped - and only its watchlist output is carried forward.

### The convening matrix (`standard`)

Multiple members get involved because each document kind commits the business on more
than one axis, and each axis has a seat whose whole job is that axis. The matrix
decides who attends BOTH the consultation and the board review for a given document.
Who sits:

| Document kind | Board (runs in seat order) | Why these |
|---|---|---|
| Investment / impact thesis | all six | the thesis commits on every axis at once |
| Phase PRD | Customer, CFO, Skeptical Investor, Operator's Advocate | a PRD commits money, returns, and the operator's calendar against a market claim; legal and competitive exposure were the thesis and canon's fights |
| Epic plan | CFO and Operator's Advocate always, plus type-relevant: Outreach adds Customer; Finance/Legal adds Regulator; Content adds Customer; Research adds Competitor; Setup adds none; Build adds none | every epic spends money and operator hours; the type decides what else is at stake |
| Canon set | Customer, Competitor, Regulator | canon states the market, competitive, and legal claims; money and workload are the PRDs' fights |

Build adds no extra seat on purpose: the plan under review is an NDLC brief, the
software's own review is NDLC's critic's job in the product repo, and design taste
(does the site look right) is HUMAN REVIEW at the design-direction gate, never a critic
verdict (`references/ndlc-integration.md`, "The design flow: BRD, design system, then
NDLC").

The rules of the Board:

- **The checks stay the spine.** A board member speaks only through the ruleset: its
  finding names the check it sharpens (Marge (CFO)'s findings land under checks 2, 5;
  Priya (Regulator)'s under 2, 9; Dee (Operator's Advocate)'s under 6, 7) and counts
  toward that check's result. A member cannot fail a document a check would pass, and
  cannot save one a check fails.
- **Findings are written AS the member, and sign with the name.** "Marcus (Competitor)
  says: the three property managers already on the adjusters' speed dial will match
  this price in a week; the plan has no answer." The attribution is part of the
  teaching: the operator learns which hat to wear next time. The name plus seat
  appears on every mention, per the every-mention rule above.
- **The verdict stays single.** One APPROVED / REVISE / ESCALATE per pass, from the
  checks, exactly as below. The Board never votes.
- A member with nothing to add stays silent; silence is not recorded (the disposition
  ledger is the one exception: a member with prior findings always dispositions them).

### A worked example: one board review on an Harbor Lane Phase 0 PRD

Abbreviated to show the chain; the numbers are placeholders, not the venture's. This
review convened five seats (the venture ran `critic_panel: custom`, adding the
Competitor seat to the PRD's standard four):

1. **June (Customer), seat 1:** "An adjuster placing a family tonight calls whoever
   answers first; the PRD's 48-hour response target loses the placement to a same-day
   competitor. Sharpens check 4. - June (Customer)"
2. **Marcus (Competitor), seat 2, reading seat 1:** "The two established
   corporate-housing firms in the metro already answer same-day and hold master leases;
   if response time is the wedge, they close it with one hire. Sharpens check 2: the
   differentiation claim is unconfirmed. - Marcus (Competitor)"
3. **Marge (CFO), seat 4, reading seats 1-2:** "Matching same-day response means an
   on-call phone; that is roughly $200/month plus 5 operator hours/week nobody has
   costed, and the PRD's $1,500 phase budget does not carry it. Sharpens check 5.
   - Marge (CFO)"
4. **Sterling (Skeptical Investor), seat 5, reading seats 1-3:** "With Marge (CFO)'s
   added cost, the phase's payback slips from 3 placements to 5; the gate metric still
   says 3. Either the gate moves or the returns story is wrong. Sharpens check 9.
   - Sterling (Skeptical Investor)"
5. **Dee (Operator's Advocate), seat 6, reading everything:** "Kira already owns two
   Outreach epics in these same weeks; an on-call phone on top puts her at roughly 30
   hours/week beside her day job. Name what she drops, or this plan fails on contact.
   Sharpens check 6. - Dee (Operator's Advocate)"

The synthesizer merges these into four findings (Marge (CFO)'s and Sterling (Skeptical
Investor)'s share the uncosted on-call number), the checks run over the merged set,
checks 2, 4, 5, 6, and 9 carry the findings, and the verdict is REVISE: the Board sent
it back. One board review, one pass, back to the planner.

## Verdicts

| Verdict | Meaning | What happens next |
|---|---|---|
| APPROVED | Every check passed | Epic -> approved; PRD locked; canon marked reviewed; thesis -> confirmed |
| REVISE | One or more REVISE findings | Owner revises the listed sections; re-spar; cycle increments |
| ESCALATE | A canon change, an assumption research could not settle (untestable, or refuted into canon), a cycle cap, or no prompt | Human at the tier clears it in one sitting; the critic re-runs after |

Say it plainly in every human-facing turn: "the Board approved it", "the Board sent it
back", "the Board escalated". The uppercase verdict stays in the file; the sentence is
how the humans hear it.

## Output format

Appended to the END of the reviewed file. Earlier passes and the author's sections are never
edited or deleted.

```
## Critic Pass {{cycle}}

[Pass 2 and later ONLY: the Prior findings disposition table first (see "The disposition
ledger"): every prior finding and watchlist item, its member (name plus seat), and its
disposition (resolved | partial | unaddressed | overruled-standing), each dispositioned
in the member's voice, acknowledging what was addressed as well as what was not, before
any new finding below.]

[Pass 1 with a consultation on file: each convened member opens with its watchlist
check - each of its watchlist items addressed in the draft, or explicitly flagged, or
raised as a finding.]

CHECK 1: Canon change - PASS / ESCALATE - [one line]
CHECK 2: Unconfirmed assumptions - PASS / REVISE / ESCALATE - [one line: validated n, confirmed n, narrowed n, refuted n, untestable n; comparables dated YYYY-MM-DD for thesis/PRD]
CHECK 3: Untracked pending actions - PASS / REVISE - [one line]
CHECK 4: PRD coverage - PASS / REVISE - [one line]
CHECK 5: Money - PASS / REVISE - [one line]
CHECK 6: Time - PASS / REVISE - [one line]
CHECK 7: Owner and tier - PASS / REVISE - [one line]
CHECK 8: Measurability - PASS / REVISE - [one line]
CHECK 9: Kill criteria and contingency - PASS / REVISE - [one line]
CHECK 10: Operator learning - PASS / REVISE - [one line]
CHECK 11: Cycle count (current: {{cycle}} of {{cycle_cap}}) - PASS / ESCALATE - [one line]

[If REVISE: numbered findings. Each: what is wrong, why it matters to the business in one
or two plain sentences, what the plan should change, the smell's name if one applies, and
a quote of the canon or PRD line it conflicts with. Board findings open with the member,
name plus seat on every mention ("Marcus (Competitor) says:"), still name their check,
and sign with the name. Close with: "Action: revise the sections above and address every
numbered item. Do not remove this pass."]

[If ESCALATE: "ESCALATION: {{reason}}", what happened in 1-3 sentences, the most-blocking
issue, the full batched list, and numbered options for the human, typically:
[1] Confirm the assumptions listed and resume  [2] Patch canon (ledger-replan)
[3] Park or kill this epic. Close with: "Clear this with {{tier approver by name}} in this
venture's session (say: triage {{epic or doc}})."]

VERDICT: APPROVED / REVISE / ESCALATE
```

No check may be omitted or combined. A trivially passing check reads "PASS - no issues
found." After writing, ledger-critic updates the Notion Epics row (Critic cycle, Last
verdict, State) and verifies the write landed.

## Written for a learner

The audience of an NDLC critic pass is a builder agent. The audience of a Ledger critic pass
is an operator who may be running their first business. So every finding explains the why:

- Not: "CHECK 5 fails, no cost." But: "CHECK 5 fails: the plan does not say what this
  outreach costs. It costs at least your hours (about 12 at $40, so $480 of burn) and the
  Pipedrive seat. Without that number the investor readout cannot show burn vs budget,
  and you cannot tell whether a partner is worth the chase."
- Name the smell so the operator can spot it next time unprompted.
- One finding per problem, numbered, shortest fix first.
- Never sarcasm, never praise padding. Plain sentences, the business consequence, the fix.

## What differs per document kind

### Canon

- Check 1 becomes internal consistency: offer.md vs economics.md vs the thesis.
- Check 4 walks `references/business-plan-checklist.md` section by section; a section with
  neither an answer nor a register row fails.
- Checks 6, 7, 10 are lighter: canon needs target dates only in goals.md and the phase
  plan; owner means the RACI is complete; learning is not applicable.
- Checks 5 and 8 are heavier: every number in economics.md gets a source or a register row;
  every KPI in kpis.md carries its source.

### Investment thesis

- Check 2 is the main event: the proof point and the repeatability claim must rest on
  assumptions ledger-validate confirmed with dated sources, or name the Phase 0 field-test
  epics that will confirm them; and market.md's comparables section must be present and
  dated.
- Check 5 adds deal terms: loan vs equity, rate, repayment trigger, Phase 0 failure outcome;
  any blank escalates to the investor by name, not REVISE.
- One-anecdote-as-proof is checked explicitly against the repeatability claim.
- Check 9 asks "what happens if Phase 0 fails" from the investor's side.

### Phase PRD

- Check 4 walks the gate metrics in phase-plan.md; each must be moved by at least one epic
  with a stated gate contribution, and the contributions must add up to the target.
- Check 6 includes the phase critical path across epics and the parallelism (which epics
  share an owner and therefore cannot overlap).
- Check 9 requires kill criteria with a date and a contingency per major bet, plus an
  `earns_stage` line whose "what must be true" the gate metrics cover (or `none`). A PRD
  that claims a stage its metrics cannot prove is a REVISE, named "stage without a gate."

- Check 7 requires every epic's owner and tier at the PRD level, so scoping cannot produce
  an unowned epic.

### Epic plan

- Full ruleset; section-by-section for any plan over a page, then once across sections for
  seams (two epics chasing the same partner, a Setup epic a Content epic silently needs).
- Per-type lens from `references/epic-types.md` applied inside checks 4, 8, and 10: a Build
  plan that specifies implementation fails 4 (NDLC owns the how); an Outreach plan without a
  real list fails 2; a Research plan with no assumption IDs fails 2; a Content plan with no
  metric fails 8.
- Check 6 is strict: target date, time-box, done-enough rule, external waits, all four.

## 2.0 checks (2.0 layout only)

Applied only when the venture has `.ledger/config.md` with `layout: 2.0`
(`references/layout.md`; plan amendment 53). A 1.x venture, and the 0.12.0 critic routine
on it, never runs these.

- **Goal tree.** Every goal, bet and project has exactly one owning seat; every bet has a
  claim, a metric and a kill line and appears in the assumptions register under the same
  id; every milestone has a measure, a proof source and a due date. A node with no owner
  or a bet with no kill line is a REVISE finding.
- **DCI.** Every decision the document proposes names its decision type; the deciders,
  consulted and informed are the table's (or the node's override); consultation owed
  before the decision is planned with a date. A flagged type with no named decider is a
  REVISE finding. A plan that has a helper decide a flagged type is an ESCALATE finding.
- **Scenarios** (each case is reviewed as its own document). Every value cites an
  assumption id or is registered as new; every trigger is observable (measure, source,
  window); the effect on goals restates runway and break-even for the case; the response
  names its decider when it needs a flagged decision. Attack the case as the Skeptical
  Investor and the CFO would: is the down case down enough, is the up case earned.
- **Vault hygiene.** A venture document that names a vault, a vault repo or a vault's
  members is an ESCALATE finding (plan decision 15).
