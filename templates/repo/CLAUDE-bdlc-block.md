<!-- BDLC block v0.11.0. bdlc-setup appends this to the venture repo's CLAUDE.md. Do not
remove. bdlc-doctor compares this version stamp to the stamp on the installed plugin's
block template (the block's own revision, which trails the plugin version whenever a
release leaves the block untouched; never the plugin version itself) and offers a sync
when this copy lags; keep the stamp when editing. -->

# BDLC

This repo is a VENTURE repo, not a software repo. It runs the BDLC (Business Development
Life Cycle) methodology, the business-plan sibling of NDLC: canon docs, phases, a PRD per
phase, typed epic prompts, an adversarial critic loop with a hard cycle cap, human
acceptance, closeout with look-back/look-forward. A business is executed by people making
calls, signing partners, and spending money, so the "builder" here is the operator; the
agent coaches, drafts, scores what it can observe, and never pretends to do the rest.

## Where things live

- **Content lives HERE** (authoritative markdown): `docs/canon/*`, `docs/governance/*`,
  `docs/phase-plan.md`, `docs/phase-N/prd-phase-N.md`, `docs/phase-N/epic-M/{epic-prompt,
  plan,acceptance,deviations}.md`, `docs/phase-N/closeout.md`, `docs/intake/inventory.md`.
- **State lives in NOTION** (the venture's workspace; ids in `.bdlc/config.md`): epic and
  phase states, decisions, assumptions, metrics, readouts, partners. Notion holds state and
  human-readable mirrors and links back to the file paths here. The day a plan gets pasted
  into a Notion page body as the source of truth, the copy-paste hop has been rebuilt.
- Sessions write Notion; humans read it. Nobody hand-edits state (brief principle 1).
- **Content is not real until it is on origin.** See "Sync discipline" below.
- Notion is reached per `notion_mode` in `.bdlc/config.md`: `bridge` (a shared venture,
  in its own workspace when `workspace_owner: backstop`, or as a guest-shared BDLC page
  tree in the operator-owner's personal workspace when `workspace_owner: operator`;
  either way this repo's `.mcp.json` declares the venture's Notion MCP server, keyed by
  the integration token in YOUR env under `integration_env_var`) or `connector` (a solo
  venture in the owner's personal workspace, via the official connector). Never write
  venture state through a personal-workspace CONNECTOR in bridge mode, even when the
  workspace is the owner's own; the bridge is the venture path. Doctrine: the plugin's
  `references/information-architecture.md`.
- `.bdlc/config.md` - the venture knobs: people, tiers, cycle cap, burn rate, Notion ids.
- `kind:` in config (business | mission) swaps words only: investor/funder, investment thesis/impact thesis, Investable/Sustainable; profiles in the plugin's `references/kind-profiles.md`.
- Coaching tracks live at `docs/tracks/<slug>/` (attached to this venture, listed under `## Coaching tracks` in config); they reference venture epics and never write venture canon, epics, or gate metrics. Skill: bdlc-coach.

## Sync discipline (every machine, every session)

This venture runs on more than one machine. The repo on THIS laptop is a copy; origin is
the venture. Doctrine: the plugin's `references/sync-discipline.md`; bdlc-doctor check 15
enforces it, and a shared venture with unpushed commits is NOT READY.

- **Pull at session start:** `git pull --ff-only origin main` before reading anything the
  session will build on. Diverged or dirty means stop and say so.
- **Push after every commit:** a step that commits is not done until `git push origin
  main` returned; at minimum at every stage boundary and every Notion state write. Run the
  commit-and-push block from the doctrine: `git status --short` (read it), stage by name,
  commit, push, `git status -sb` shows no `[ahead N]`. Never `git add -A` without printing
  `git status --short` first.
- **Mirror Notion in the same step:** a Notion state write and its repo commit-and-push
  are one step, never two sessions.
- **Venture artefacts live only under the BDLC page or in this repo.** Not in a personal
  Notion space, a desktop folder, or a chat thread; a homework table in your own Notion is
  invisible to the bridge and to every other machine.
- **One canon editor at a time:** the session that edits `docs/canon/` or
  `docs/governance/` says so in its first turn; every other machine pulls before its next
  stage.
- **iCloud guard:** never keep this checkout under `~/Documents` or `~/Desktop` on a Mac
  with iCloud Desktop and Documents sync (the default clone path is `~/Ventures/<slug>`);
  the `.gitignore` refuses ` 2.*` and `conflicted copy` duplicates.

## Canon (read-only during planning)

`docs/canon/`: venture, goals, market, offer, economics, operations, legal-regulatory,
investment-thesis, assumptions (the register), kpis. `docs/governance/`: decision-rights,
operating-rhythm, raci, decision-log. Canon changes ONLY through a human-approved closeout
patch or replan, never silently and never as a side effect of an epic. A plan that needs a
canon change says so and stops (the critic escalates it); it does not edit canon.

## Epic states (Notion `Epics.State`, exact strings)

`scoped -> planned -> in-review -> approved -> in-progress -> waiting-external -> accepted |
parked | killed`. Phase states: `scoped -> active -> gate-pending -> closed`. One state per
epic. Only a skill flips a state, and it flips it as the last act of the step that earned it.

## The roles (from `.bdlc/config.md` People; brief section 3)

- **Operator** - executes, accepts epics, writes readouts.
- **Mentor** - reviews critic verdicts, approves `decide-with-review` decisions, runs
  look-backs.
- **Investor** - gates phases and capital, reads the investor readout.
Questions go to the operator BY NAME even when the mentor is driving the session; every
recorded answer carries `answered by:`.

## The critic rule

Nothing is "real" until it has a critic pass: canon, the investment thesis, every phase PRD,
every epic plan. Passes append to the reviewed file under `## Critic Pass N`; the count IS
the cycle counter; at `cycle_cap` (config, default 6) the critic ESCALATEs to the mentor.
Verdicts are APPROVED / REVISE / ESCALATE (spoken: the Board approved it / sent it back /
escalated), written to be read by a learner. Ruleset: the plugin's
`references/critic-ruleset.md`. Never delete or edit an earlier pass.

The critic convenes **the Board**: six named review personas (names in `.bdlc/config.md`
under `board:`; defaults June (Customer), Marcus (Competitor), Priya (Regulator), Marge
(CFO), Sterling (Skeptical Investor), Dee (Operator's Advocate)). Board members are
written name plus seat on EVERY mention and sign their findings. Before drafting a PRD or
epic plan, the CONSULTATION (default, skippable out loud) lets the convened members
question the humans, each closing with a 2-to-4-item watchlist the draft must address or
flag; board review pass 1 starts from that watchlist, and every later pass opens with the
prior-findings disposition ledger. Overruling a finding is a mentor- or investor-tier
decision, logged, ALWAYS with a revisit trigger; arrived triggers are heard once at the
closeout's overrule docket. @<name> anywhere summons a member in consult mode: free-form,
non-binding, no state change; only a minuted board review moves state.

## Agents score, humans report (brief principle 3)

An agent may compute anything it can OBSERVE (a CRM count, a QuickBooks actual, a file
exists, a site is live). It NEVER fills in an outcome it cannot observe (a contractor's
verbal yes, how a showing went). Every metric and every acceptance criterion carries a
source tag: `AUTOMATED` / `agent-observed` or `REPORTED` / `operator-reported`. An agent
that writes a REPORTED value itself has broken the methodology; leave it blank and ask.

## Build epics hand off to NDLC (brief section 1)

BDLC owns the why and when; NDLC owns the how for anything that is software. An epic of
type Build does not build here. Its plan is an NDLC brief; the session opens that product's
own repo (listed under `product_repos` in `.bdlc/config.md`) and says `start discovery` or
`run a solo` there. The Build epic moves to `waiting-external` while NDLC runs and is
accepted here on NDLC merge plus the operator's walkthrough. Never duplicate NDLC's git, PR,
label, or test machinery in this repo. Doctrine: the plugin's `references/ndlc-integration.md`.

## Cite and define (interactive turns)

In prose written for a human: never a bare Notion id, epic number, criterion number, or rule
name. Every epic mention is its number plus its title, every criterion carries its text,
every named rule its one-clause gist, every money figure its source - on EVERY mention.
Routine output and machine-readable blocks are exempt. Plain-English definitions for any
business term come from the plugin's `references/plain-english.md`. Full doctrine: the
plugin's `references/cite-and-define.md`.
