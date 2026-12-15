# The Ledger 2.0: build plan

Agreed with Avery on 2026-12-14 in the my-council home thread. This file is the whole brief for the build. Deadline: working by midday Wednesday 2026-12-16 (bootcamp Thursday 2026-12-17, setup Wednesday evening).

## What it is

BDLC, renamed the Ledger, version 2.0.0. One system for a solo idea up to a 100+ person organization: a canonical plan (goals, bets, money, people) kept live by the people who own it and by helpers that check on it. Source for the vision: Granola meeting "sam morgan ledger meeting", 2026-09-25, https://notes.granola.ai/d/not_o9gzwej7z8zv11

Proving grounds, in order: Northfield (Jon owns it; Avery and Paul are operators with material roles), HarborLane (Kira), Ridgeline (Paul), Echo Journal (Reid). Brightwater is out of scope for now, but nothing may be built in a way that blocks it. Never touch Brightwater-owned files, repos or systems.

## Starting state

- Repo: `acevans82-labs/bdlc` (private). Local clone is `Programming/BDLC`, clean, 6 commits behind origin (local 0.10.1, remote 0.12.0). Fast-forward before any work.
- Live installs that will be offered 2.0: total-recall (Reid), ASS, Harbor Lane (Kira), SP Sliders (Paul).
- Council engine: `acevans82-labs/council` v1.3.2 (private). `docs/suite-integration.md` and ROADMAP items 3 to 5 already describe the tether as planned, not wired.
- Avery's Recall Agents database and Agent Log are the model for the helper register and helper log (fields below).

## Settled decisions

### Structure
1. **People and seats.** An org tree of people. Operator, mentor and investor become roles assigned per node. One person holding every role is today's BDLC; solo must keep working with no extra steps.
2. **Goal tree.** Goals by horizon, branch goals owned by a seat, bets (claim, metric, kill line), projects (a chunk of work), epics (the breakup of a project). Changes and misses roll up and across through recorded dependencies.
3. **Milestones.** On goals and on projects. Squishy, but provable: each has a measure (a date or a number), a proof source, and a forecast (on track, at risk, miss) that a helper sets with evidence.
4. **Scenario planning stays in.** Named base, up and down cases on the model and the bets, each with triggers; the critic attacks each case. Northfield and HarborLane both need it.
5. **DCI.** Decider, consulted, informed. More than one decider means all must agree; consulted must be talked to before deciders decide; informed are told. The first convene of any venture with more than one operator fills a table of decision types (budget, hiring, pricing, goal change, deadline change, legal and so on), each with D, C, I and a flag "always needs explicit human approval". Any goal or project may override it. Solo ventures skip it. Who may change a deadline is a DCI answer, not a hardcoded rule.
6. **Relock.** Humans convene, the council stress-tests the replan when asked, the plan is relocked. Default rhythm weekly.

### Helpers
7. **The word is "helpers"** by default and is an onboarding choice (a venture may pick agents, keepers or its own word). Never "watchers".
8. **Register and log.** Every venture has a helper register and a helper log in its state store, copied from Recall. Register fields: Name, What it does, Trigger, Where it runs, Instructions live in, May write (allow-list, deny by default), Needs a yes for, Status (planned, active, paused, retired), Built by. Log: one entry per row a helper creates or changes, with helper, model, action, what changed, evidence.
9. **Two layers.** Venture helpers are scheduled cloud routines on one host account (Avery's for Northfield until Jon is set up). Personal helpers run on each person's own machine. Many people will let Duet do most of it; bigger organizations need managed helpers with one job each.
10. **Four helpers work on day one for Northfield**, each runnable on each person's own machine:
    - **My Ledger check:** on sitting down and each morning. What I own, what I owe, which of my milestones are forecast to miss.
    - **Meeting intake:** after a recorded meeting, pulls notes and transcript and applies the confidence rule below.
    - **Text digest:** reads that day's messages in threads the person has allow-listed (for example the Avery, Paul and Jon thread) and files them as review items. Each person decides which threads; rules keep things in or out.
    - **Convene prep:** before the weekly meeting, drafts agenda, forecast, and open decisions with their DCI, and puts the package where the recorder's users will see it.
    Everything else is a backlog row in the register with Status planned (live DCI monitoring, numbers helper, dependency helper, distillation helper for the wider org).
11. **The ladder.** Defaults, all configurable per helper:
    - Nudge (a comment that mentions the person) when a helper forecasts a miss from all the context it has.
    - Text message if the nudge is unanswered after 48 hours.
    - Escalation warning when a miss is imminent (default 48 hours before the deadline): "I have to escalate this unless you tell me why the context is wrong." The person gets 1 day.
    - Escalate to the upstream owner under DCI when the warning goes unanswered, or at once when the deadline is missed.
12. **Confidence rule for anything a helper writes** (same as Recall): high = write, cascade and log; medium = write and mark the row review, with evidence; low = do nothing. Decision types flagged in DCI always need the decider, but a clear yes from the decider in the meeting counts as approval.

### Access
13. **Groups are named lists of people, not levels.** A senior person can be outside a group.
14. **A vault is a private GitHub repo** with its own goals and documents, mounted beside the venture repo. It lives where its members control access, so it is never inside a workspace someone else owns.
15. **The venture never references a vault; the vault references the venture.** That is what lets two people keep a vault the owner does not know about.
16. **Onboarding asks "which vaults do you want to start with?"** and creates the private repos and invites the GitHub users on the spot. Anyone can add a vault later.
17. **Northfield starts with two:** Avery and Paul (their side of the partnership), and Jon and Mira.
18. **Nothing leaves a vault by itself.** A helper or council run sees what the person who launched it can see and never writes vault content into the shared Ledger. At the end of a council run, a meeting intake or a text digest that touched a vault, a short interview asks what, if anything, comes out. A distillation helper may suggest moves; approval only.
19. **Meetings:** a venture meeting with all operators is not in a vault. A meeting the convener marks private goes to that vault, and its intake asks the same question.
20. **Venture helpers on a host account** get only the venture repo and the venture's state store attached, so they cannot read the host's vaults.

### Onboarding choices
21. Helper word; state store (Notion built now; ClickUp listed, not built); recorder (Granola built now; Avoma listed, not built; a venture may have both); CRM (Attio default and a Notion-built CRM both working now; Salesforce and other listed, not built); surfaces found on the person's setup (Claude Chat first, then Claude Code, then Duet); vaults; which workspace; host account for venture helpers.
22. **Keep a seam, build no extra adapters.** Core skills talk to a state-store contract, a recorder contract and a CRM contract. Only Notion, Granola, Attio and Notion-CRM are implemented. Cascading to-dos into a CRM (account tasks into Salesforce at Brightwater) is a later nuance.
23. **Northfield's Ledger lives in Jon's own Notion workspace.** Avery and Paul each need the bridge to reach a second workspace beside their own. Reviving the bridge (BDLC 0.9.0 owner-hosted bridge; Avery also runs an "ACE's Accounting - Notion Bridge" connector) is part of this build.

### Council tether
24. Separate products, each works alone, each detects the other.
25. The Ledger can convene the council on any node. Findings come back as evidence on the assumptions register, never as a verdict.
26. A council tethered to a venture gets that venture's context, proposes what to include and exclude based on the launching user's access, and takes instructions to ignore or include specific context.
27. Council-side changes land in `acevans82-labs/council` as a new engine release. Never edit a workspace's `engine/` folder directly.

### Updates and release
28. Avery authorized the overnight build to rename the repo to `ledger`, merge to main and release 2.0.0.
29. Guardrail on that authority: release only if the plugin validates, the doctor's own checks pass on a scratch venture, and one critic pass on the spec plus one skill-conflict check are clean. If any fails, stop on the `ledger-2.0` branch and write what failed.
30. Existing installs are offered 2.0 by their own doctor. Migration (`.bdlc` to `.ledger`, skill names, new databases) is a skill the operator runs. It is offered, never automatic, and the build writes nothing to a live venture's Notion.
31. The doctor says "you have lost access to the repo" instead of going silent when a fetch is refused.
32. NDLC stays in Avery's personal account.

## Build order

1. Fast-forward, branch `ledger-2.0`, rename plugin, skills and config paths; keep old names as aliases for one release.
2. Schema and canon templates: people and seats, goal tree, milestones, dependencies, scenarios, DCI table, helper register, helper log, review state.
3. Contracts (state store, recorder, CRM) and the Notion, Granola, Attio and Notion-CRM implementations.
4. Setup and onboarding interview with every choice in section 21, vault creation, DCI convene script.
5. Multi-operator mechanics: ownership, per-person view, groups and vaults, the promotion interview.
6. The four day-one helpers and the ladder; backlog rows for the rest.
7. Bridge revival for a second Notion workspace.
8. Council tether in the engine repo.
9. Migration skill, doctor changes, CHANGELOG, critic pass, conflict check, release, rename.
10. Morning report at `docs/ledger-2.0-build-report.md`: what shipped, what was cut, what is unproven, what Avery must do by hand.

Cut line if time runs out, last first: Attio CRM, text digest, convene prep. Scenario planning is not on the cut line.

## Unknown or unverified

- Where the bridge project lives on disk and what state it is in.
- Whether Granola's connector can place a package on an upcoming meeting; fall back to a page in the state store linked from the invite.
- Whether each operator's Claude has message access for the text digest.
- Whether other people's cloud council rounds still fetch the engine now that it is private.
- Mira's surname (starts with P) and everyone's GitHub usernames, needed for invites at Northfield's setup.
- Nothing here has run a multi-operator venture end to end. Northfield is the first proof.
