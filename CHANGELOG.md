# Changelog

Every version, every decision. Same rule as NDLC: no silent bumps.

## 0.3.1 - 2026-08-23 - Linear ruled out, on the record

**What shipped.** Design brief section 4c and a line in the NDLC integration table
recording that BDLC uses no Linear integration, not even a pointers-only mirror.

**Why.** Owner asked whether to keep Linear as cheap insurance for a macro roadmap and
notifications. Declined: Notion already holds state, roadmap views, and push; a second
store reintroduces drift for a one-truth operator; and a unified roadmap across ventures
and NDLC products is something a session stitches together on request, not a store.
Written down so the question is not reopened by habit.

## 0.3.0 - 2026-08-23 - named maturity stages, flexible phases

**What shipped.**

- Every venture carries a maturity stage from a fixed ladder: hobby (pre-Hypothesis, the
  thing you graduate from), Hypothesis (a thesis and one proof point), Proof (the core
  transaction repeated by the operator through the intended channel; count and channel are
  the gate metrics), Repeatable (a written playbook a non-founder runs; per-transaction
  economics positive), Scalable (growth constrained by capital, not process), Investable
  (a returns model an outsider would fund; deal terms and governance exist). Brief section
  4b and a "Maturity stages" table in `references/governance.md` (what must be true,
  typical gate metrics, who confirms; the investor tier confirms Scalable and Investable).
- Phases stay flexible per venture. Each phase declares `earns_stage` (a stage or `none`
  for a hardening phase) in the phase plan's new "Stage ladder" block and in the PRD;
  bdlc-discovery Stage 3 and bdlc-scoping require it. Only a closeout moves the stage,
  only on gate metrics: bdlc-closeout gains Step 4b, the stage decision (promote / hold /
  demote) right after the go/no-go, recorded in the decision log at escalate, in the
  closeout doc's new "Stage decision" section, and in Notion `Ventures.stage`. Demotion
  happens when a kill criterion fires or a refuted assumption invalidates an earlier gate.
- The critic's Check 9 now also checks that the earned stage's "what must be true" is
  covered by the phase's gate metrics; new named smell "stage without a gate" (REVISE).
- Notion: Ventures gets `stage` and `Stage earned at`; Phases get `earns_stage` and
  `Stage decision`; teamspace-setup creates them. bdlc-reporting's status line shows
  "stage: X (earned at phase N closeout)" and the portfolio view groups ventures by stage.
  Plain-English entries for "maturity stage" and each rung; diagram 11, the stage ladder.
- Harbor Lane's expected mapping: Phase 0 earns Proof, 1 Repeatable, 2 Scalable, 3
  Investable.

**Why.** Owner question 2026-08-23: should ventures carry release-style names like alpha /
beta / GA, or stay squishy? Ruling: both. The stage vocabulary is fixed so "at Proof" means
one thing across every venture and on the portfolio view; the phases stay squishy because a
Turnaround's first phase and a Fresh Idea's first phase are different work. Decoupling them
keeps phase numbers from pretending to be maturity, and putting the promotion only at
closeout, only on gate metrics, keeps the stage from being earned by effort.

## 0.2.1 - 2026-08-22 - the release ritual, written down

**What shipped.** `RELEASING.md`, ported from NDLC: the same-commit bump + changelog rule,
the CLAUDE-block stamp rule, the marketplace mirror step, pull-based propagation via
doctor check 13 with the 3-day snooze, "building the plugin is not a BDLC venture", one
plugin session at a time, and how a venture's feedback becomes a release.

**Why.** Owner asked whether BDLC carries all of NDLC's update and changelog rules. It had
the mechanisms (README rule, doctor freshness, block stamp) but not the written ritual;
an unwritten ritual drifts.

## 0.2.0 - 2026-08-22 - agents challenge before humans decide

**What shipped.**

- New skill `bdlc-validate`: takes a claim, an assumption id, or a whole document;
  classifies the claim (demand, pricing/comparables, competitors, unit cost, regulatory,
  channel/conversion, timeline, customer behavior); researches it with web search and
  fetch (listings, rate cards, competitor sites, code and statute, industry reports),
  the venture's own connected data (Pipedrive, QuickBooks, Calendar), and base-rate and
  sensitivity reasoning; triangulates two or more independent dated sources per number;
  returns CONFIRMED, NARROWED (with the range), REFUTED, or UNTESTABLE-NEEDS-FIELD-TEST
  with the cheapest real-world test designed and a pass/fail threshold. Writes evidence
  into the assumptions register and a dated `docs/validation/` report, mirrors to Notion
  Assumptions, owns a dated "Competitors and comparables" section in `market.md`, and
  proposes the plan change (reprice, narrow ICP, add a contingency, move a gate metric)
  for the owning decision tier, never applied silently. Worked example on Harbor Lane's
  "$9k/month insurance-paid midterm rent is repeatable", with no invented numbers.
- `bdlc-critic` Check 2 is now two steps: find every unconfirmed assumption the document
  leans on, then dispatch `bdlc-validate` on the batch. CONFIRMED clears; NARROWED is a
  REVISE with the evidence; only REFUTED-needing-a-canon-change and UNTESTABLE escalate
  to the mentor. New named smell "unresearched claim". Thesis and PRD reviews require a
  dated comparables-and-competitors section. Still eleven checks.
- `bdlc-discovery`: Stage 0 validates the proof point and the top three assumptions
  before the sniff-test decision; Stage 2 validates the whole register before the canon
  spar so the critic attacks researched canon; Stage 3 types an epic Research only when
  validate said UNTESTABLE, and the field test is the epic.
- `references/epic-types.md`: Research is the field test or a deliverable that needs
  human relationships; desk research is validate's job inside any skill.
- `references/diagrams.md`: the critic's Check 2 branch now routes through validate;
  new diagram 10, the validation flow. README lists the skill and the fifth principle.

**Why (owner ruling, 2026-08-22).** The critic could only flag an unconfirmed assumption
and escalate to a human, which turned every spar into a homework list for the mentor.
BDLC must do its own work first: know when a claim needs challenging, go research
comparables, competitors, pricing, demand signals, regulations, and cost benchmarks, and
come back with evidence that confirms, refutes, or narrows the claim, strengthening the
plan. Humans decide; agents do the legwork. Behavior claims are the line: research can
narrow what a contractor will do, only a field test can settle it, and the skill never
fakes a finding.

## 0.1.1 - 2026-08-22 - diagrams

**What shipped.** `references/diagrams.md`: nine Mermaid diagrams covering the venture
lifecycle, discovery's four stages and two spars, one epic's states through acceptance,
the three humans and their gates as a sequence, decision rights, the NDLC handoff, where
content/state/observed sources live, the operating rhythm, and the critic's checks.

**Why.** Owner request: the methodology has to be diagnosable by eye before the first
venture runs through it, so feedback lands on the shape, not the prose.

## 0.1.0 - 2026-08-22 - the scaffold

**What shipped.** The whole plugin skeleton, derived from NDLC v2.46.0: twelve skills
(setup, doctor, intake, discovery, scoping, critic, acceptance, readout, closeout,
reporting, replan, solo), the references (design brief, NDLC integration contract,
business-plan checklist, governance, epic types, critic ruleset, Notion schema, plain
English, cite-and-define), and the templates (venture config, CLAUDE block, every canon
and governance doc, three optional routines, the Notion teamspace setup).

**The decisions behind it** (owner rulings, 2026-08-22, first venture "Harbor Lane"):

- **Sibling, not fork.** BDLC keeps NDLC's planning ontology and critic loop and drops
  the git/PR/label/test machinery entirely. Software inside a venture is an NDLC job in
  its own repo; BDLC's Build epic is a brief and a wait, never a build.
- **Notion is the state store and the human surface**, in its own teamspace, isolated
  from the owner's other Notion systems (Recall stays unpolluted; one link in, nothing
  out). The venture repo holds authoritative content; Notion holds authoritative state.
- **Three roles, three gates:** operator accepts epics, mentor reviews verdicts and
  with-review decisions, investor gates phases and capital. Decision Rights, Operating
  Rhythm, and RACI are canon, produced by discovery, graduated at closeout.
- **Agents score, humans report.** Every metric carries a source. An agent never fills
  an outcome it cannot observe; the operator reports to mentor and investor on the
  Operating Rhythm cadence, and the readout skill drafts, never sends.
- **Money and time are canon.** Budget, burn, runway, investor deal terms, target
  dates, critical path, time-boxes, done-enough rules, kill criteria - all attacked by
  the critic.
- **Teaching is structural:** every epic carries "what the operator learns here";
  critic verdicts are written for a learner; "driver ≠ operator" lets the mentor drive
  while the operator answers.
- **Deeper discovery than NDLC's primer**, driven by a checklist that cannot be skipped,
  and an intake skill that combs prior material first so discovery confirms instead of
  re-asking.

**Not yet done.** No venture has run through it. Expect the first discovery (Almost
Home) to patch the checklist, the Notion schema, and the critic ruleset; those patches
are 0.2.0.
