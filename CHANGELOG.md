# Changelog

Every version, every decision. Same rule as NDLC: no silent bumps.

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
