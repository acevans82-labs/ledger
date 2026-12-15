# How Ledger integrates with NDLC

Ledger and NDLC are siblings with one parent idea: think hard up front, break the work into
chunks a human can accept, let an adversary attack every plan before it is real, inspect
the result, learn, repeat. They are two plugins because a business and a codebase are
executed by different machinery. This file is the contract between them.

## The division of labor, in one table

| Question | Owner |
|---|---|
| Why does this product/website/integration exist, for whom, by when, worth what? | **Ledger** (venture canon, phase PRD, the Build epic) |
| How is it built, tested, reviewed, merged, hardened? | **NDLC** (in the product's own repo) |
| Is the business result achieved (occupancy, partners signed, revenue)? | **Ledger** (gate metrics, acceptance, closeout) |
| Is the software result achieved (criteria pass, coverage floor, e2e green)? | **NDLC** (critic, builder, hardening, acceptance) |

Ledger never runs git, PR labels, Linear, test coverage, or a dev server. NDLC never
decides a phase's business gate, an investor readout, or a decision tier.

## The handoff: a Build epic

A Ledger epic of type **Build** is the only place the two touch. Its plan is not an
implementation plan; it is an **NDLC brief** (`templates/canon/epic-prompt.md`, Build
section):

1. Problem and who it is for (pulled from venture canon, not re-invented)
2. Acceptance criteria in business terms (the Ledger critic has already attacked them)
3. Constraints: stack (e.g. Vercel + Supabase), domains already owned, budget, target date
4. Which repo - an existing NDLC-wired repo, or a new one
5. The instruction: **"Run NDLC on this"** - `start discovery` (new product repo, NDLC's
   Fresh Project route) or `run a solo` (an existing NDLC project, one feature)

Then:

- The Ledger session hands the product thread over chip-first (0.10.0): a `spawn_task`
  chip wearing the DESTINATION's convention - title per NDLC's
  `references/thread-naming.md` for the route (`{prod} · discovery` for a new product
  repo, `{prod} · solo {slug}` for an existing one), `cwd` = the product repo's local
  checkout, launch mode **Start locally** - whenever the person who will run it is in
  the session and the checkout exists on this machine. Where a chip cannot reach
  (another person's machine, no local checkout), the operator (or mentor) opens a
  product thread in that repo and says the phrase (form 2, addressed to them by name;
  never told to name the thread). NDLC runs its own discovery or solo, its own critic
  loop, its own build, its own acceptance. Ledger's epic sits in `in-progress` with
  `external_ref` = the NDLC repo + phase/solo.
- When NDLC's "commit" merges the work, the Ledger epic moves to acceptance:
  ledger-acceptance confirms the merge happened (AUTOMATED, via `gh` if available, else the
  operator reports it), then walks the operator through the business-facing result
  (the site is live on the owned domain, the CRM sync shows real leads), which are
  the Ledger epic's own criteria. NDLC's acceptance checked the software; Ledger's checks
  that the business got what it paid for.

A Build epic's `waiting-external` state is legitimate while NDLC's loop runs; the Ledger
time-box still applies and the reporting skill shows how long it has waited.

## The design flow: BRD, design system, then NDLC (owner ruling 2026-08-24)

For a website or app Build epic, "write the brief and hand it to NDLC" skips the step
where the thing gets a look. The flow is Ledger -> BRD -> Claude Design -> NDLC: three
artifacts in order, each gated before the next exists.

1. **The BRD (business requirements document).** Ledger first produces the business brief
   and a BRD for the site (template: `templates/canon/brd.md`, landing at
   `docs/phase-N/epic-M/brd.md` beside the epic prompt): audience, brand voice,
   conversion goals, content inventory, the owned domain, budget, target date. Every
   line is critic-sparred as a BUSINESS question (Board: the Customer, CFO, and
   Operator's Advocate seats), never as an implementation one.
2. **The design system.** Claude Design (or Claude Code's design tooling) produces the
   visual direction and design system as its own artifact, from the BRD. CHOOSING it is
   HUMAN REVIEW: taste is a human judgment, never a critic verdict, so the choice gets
   its own small acceptance line in the BRD ("we picked direction B", with the name and
   date). NDLC never kicks off on an unchosen design.
3. **The NDLC brief.** Carries BOTH the BRD and the chosen design system as inputs. The
   design system becomes canon in the product repo (NDLC commits it beside its own
   canon), and NDLC builds against them: its critic holds the build to the chosen
   direction the way it holds it to any canon.

The division of labor holds throughout: the BRD's claims are Ledger's to spar, the design
choice is the human's to make, and everything after the NDLC brief is NDLC's.

## Two repos, never one

A venture repo (Ledger: `docs/canon`, `docs/phase-N`, `.ledger/config.md`) and a product repo
(NDLC: code, `docs/product-state.md`, `.ndlc/config.md`) are never the same repository.
Reasons: NDLC's routines trigger on PR labels and push to `claude/` branches - business
canon must not ride those branches; NDLC's coverage floor and hardening apply to code,
not prose; and a venture can own several products (Harbor Lane: the company site and one
site per property) while a product belongs to exactly one venture.

`.ledger/config.md` lists the venture's product repos under `## ndlc` so reporting can show
them and scoping can route Build epics to the right one.

## Shared doctrine (ported, not re-invented)

- **Cite and define** - identical rule, `references/cite-and-define.md` in both plugins.
- **Critic loop with a cycle cap** - same `## Critic Pass N` heading-as-counter, same
  three verdicts, same "REVISE when uncertain." Ledger's ruleset swaps test coverage for
  money, time, ownership, measurability, and kill criteria (`references/critic-ruleset.md`).
- **Scope guardrail** - NDLC's is over files; Ledger's is over documents and decisions
  (an agent working an Outreach epic may not edit canon, may not change a price, may not
  make a with-review decision). Same four-step refusal: stop, state, log, resume.
- **Closeout look-back / look-forward** - same shape, feeding the next scoping.
- **Replan pushback** - same high bar; Ledger adds "which gate metric or assumption
  changed?" as the required justification.
- **Plain English answer bank** - NDLC's explains git; Ledger's explains business and
  methodology words (`references/plain-english.md`).
- **Versioning** - every change bumps the plugin version and lands a CHANGELOG entry.

## Reporting across both

`ledger-reporting`'s venture status lists each Build epic's NDLC state by asking `gh`
for the product repo's open NDLC PRs and labels when the CLI is available - read-only,
and only for repos named in `.ledger/config.md`. It never writes to an NDLC repo. NDLC's
portfolio report does not know about ventures; Ledger's does.

## What Ledger deliberately does not inherit

| NDLC piece | Why Ledger leaves it |
|---|---|
| GitHub PR labels as state | a business epic has no PR; Notion is the state |
| Linear as human inbox | Notion is both state and inbox; one fewer system for a non-engineer operator. Ruled out explicitly 2026-08-23, including an optional mirror: a unified roadmap across ventures and products is a reporting job, not a second store |
| builder-plan / builder-build routines | people execute business epics; agents draft, score, and coach |
| coverage floor, hardening, Playwright | no code to test; acceptance is metrics + reported outcomes |
| git-ops, branches, rollback | documents live in the venture repo's main branch; the critic pass is the history |
| dev-server stewardship | nothing to boot |
| on-call / SMS pager | inherited in shape, not mechanism (0.12.0): a Ledger gate is a Notion Tasks row, so the pager is the watchdog's escalation ladder (Notion bump, then a text, then back to the requester), never a PR-label workflow and never an on-call switch; doctrine in references/alerts.md |

## The notion-bridge product

The hosted bridge (`references/information-architecture.md`): a small MCP server on the
owner's Vercel holding one integration token per venture workspace, with per-person auth,
so claude.ai chat and Cowork can reach shared ventures the way Claude Code does through
the repo bridge. It is SOFTWARE, so it is an NDLC project (`notion-bridge`) that the
whole Ledger portfolio depends on: Ledger never builds it, NDLC does, with NDLC's own
discovery, critic loop, hardening, and acceptance, and Ledger leverages it only after it
ships (decided 2026-08-23). It is infrastructure for the methodology rather than a
venture's Build epic, so it needs no venture above it; it is simply an NDLC project in
its own repo.

## The graduation path: product to venture

Most NDLC products never become ventures, and that is the design, not a failure. Things
built for yourself or a friendly (DeeperCut, ANA, Inbox-for-Miller) live and die as NDLC
projects: no thesis, no operator, no Notion venture house, no Ledger paperwork. The
belongs-in-the-Ledger gate (`references/belongs-in-the-ledger.md`) enforces this at ledger-discovery's
front door, before Stage 0.

A product graduates only when two things are true at once: it shows a **spark** (a
stranger asking to use it, someone offering money, a workflow a real customer would pay
for) AND the owner **decides to invest** in that spark with money, a second person, or
committed time. Then the product onboards as a venture through the Existing Business
route, carrying the spark as its proof point; the proof point is the first thing
discovery's Stage 0 interrogates, because one spark is one anecdote and the critic names
that smell. The NDLC repo stays exactly where it is and becomes the new venture's first
entry under `## NDLC` in `.ledger/config.md`: the product keeps its own lifecycle, the
venture now owns the why and when above it.

## When in doubt

If an epic's acceptance criterion can only be verified by reading code, running tests, or
loading a dev server, it is an NDLC criterion - put it in the NDLC brief. If it can only
be verified by a number in the CRM, a signed document, a dollar in the bank, or a human's
judgment about the business, it is a Ledger criterion.
