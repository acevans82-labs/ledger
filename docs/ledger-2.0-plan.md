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

0. Critic pass on this plan as a spec (done 2026-12-14; amendments 33 to 47 below).
1. Fast-forward, branch `ledger-2.0`, rename plugin, skills and config paths; keep old names as aliases for one release (user-only alias skills, never chosen by the model, except the two named in amendment 53).
2. Schema and canon templates: people and seats, goal tree, milestones (with forecast, forecast confidence, forecast evidence, ladder rung, ladder since), dependencies, scenarios, DCI table, helper register, helper log (with source id), review state.
3. Contracts (state store, recorder, CRM) and the Notion, Granola, Attio and Notion-CRM implementations.
4. Multi-operator mechanics: ownership, per-person view, groups and vaults, the promotion interview.
5. Setup and onboarding interview with every choice in section 21, vault creation, DCI convene script.
6. The four day-one helpers and the forecast ladder; backlog rows for the rest.
7. Bridge revival for a second Notion workspace.
8. Council tether in the engine repo.
9. Migration skill, doctor changes, CHANGELOG, conflict check, release, rename.
10. Morning report at `docs/ledger-2.0-build-report.md`: what shipped, what was cut, what is unproven, what Avery must do by hand.

Cut line if time runs out, last first: Attio CRM, text digest, convene prep. Scenario planning is not on the cut line.

## Critic pass 1 amendments (2026-12-14)

The spec critic ran before any building. These amendments tighten decisions above; where one names a decision, it governs that decision's reading. None reverses a choice Avery made.

33. **Solo, defined** (amends 1, 5, 21). Solo means exactly one operator. A solo venture asks none of the section 21 questions (every one has a default: helpers, Notion, Granola if connected else none, Notion-CRM only if asked, surfaces as found, no vaults, the mentor's account as host when a venture helper is ever added), gets the default tier rows of the DCI table silently (amendment 34) and skips only the convene that fills it, and escalates to the mentor, or to nobody when there is no mentor. Mentor and investor seats on other people do not make a venture multi-operator.
34. **DCI replaces DIC and RACI** (amends 5; governs `references/governance.md`). The three tiers become the default rows of the DCI table: decide-and-inform is one operator deciding with the mentor informed; decide-with-review carries the always-needs-approval flag with the mentor as decider; escalate has mentor and investor as joint deciders. Spend thresholds and graduation at closeout carry over unchanged. `raci.md` keeps its filename for one release and is regenerated as the DCI table.
35. **A meeting yes** (amends 12). It counts as approval only when every decider's yes is in the transcript or notes, attributed to that speaker. The intake then closes the gate row, cites the passage, and notifies each decider with a one-step undo. Anything less stays a gate.
36. **Forecast ladder, separate from the gate ladder** (amends 11). The 0.12.0 gate ladder is unchanged and stays the only ladder for Kind = gate rows. Milestone forecasts get their own ladder with Avery's defaults: nudge at a forecast miss; text when the nudge has had no action for 48 hours; escalation warning at 48 hours before the deadline with one day to act; escalate when the warning has had no action or at once when the deadline passes. Action means the forecast changed, the milestone was re-dated by the person DCI allows, or a reason was recorded in reply. When rungs collide (a miss forecast inside 48 hours), the later rung wins and earlier ones are skipped. Escalation goes to the decider for "deadline change" on that node under DCI, else its parent node's owner, else the mentor.
37. **Which forecasts start the ladder** (amends 3, 12). Only a high-confidence forecast, or a medium one a human has confirmed. A medium forecast is written with review and evidence and nudges nobody.
38. **Vault containment** (amends 12, 18, 19). Any helper output that touched a vault, and any intake of a meeting that did not include every operator and was not marked, is held as a pending item in the launching person's own vault until the promotion interview. The confidence rule applies only after promotion. A scheduled helper with nobody to interview holds; it never promotes.
39. **Vault creation leaves no trace in the venture** (amends 15, 16). Vault creation writes only to the creating person's `~/.claude/ledger/vaults.md` and the vault repo. Nothing about a vault goes into the venture repo, its state store or its logs. The vault repo is owned by the member who creates it; the others are added as admins; a missing GitHub username becomes a to-do, not a guess.
40. **Host account isolation is checked, not asserted** (amends 9, 20). Venture helpers run with a GitHub identity or fine-grained token granted only the venture repo, and a Notion integration shared only with the venture's Ledger page. The doctor verifies the venture token cannot list a known vault (404) when the person running the doctor holds the vault list. Avery mints these tokens by hand.
41. **One write per source** (amends 10). Each source item (meeting id, message id) is written once per venture. A helper checks the helper log for that source id before writing and adds to the existing row instead of creating a second.
42. **Helper layers and triggers** (amends 9, 10). My Ledger check: personal; a session-start hook and a morning local scheduled task. Meeting intake: personal, run by whoever holds the recording, on request or by a local scheduled poll; deduplicated by 41. Text digest: personal, local scheduled task, allow-listed threads only. Convene prep: venture helper on the host account the day before the convene, also runnable by the convener by hand. For personal helpers "May write" is an instruction, checked by the doctor against the helper log, not a permission.
43. **Council tether and vaults** (amends 18, 26). A tethered council run that includes vault content runs locally only and writes its findings into that vault. Only the promotion interview moves anything to the venture or to a council workspace.
44. **Compatibility for one release** (amends 28, 30). Every 2.0 reader, the watchdog and doctor included, reads `.ledger/` first and `.bdlc/` second, so pulling 2.0 changes nothing for a live venture until its operator runs the migration. Migration updates the account's watchdog prompt in the same run. Existing installs see the pull offer from their own doctor as decided; the pull is safe because of this rule.
45. **Release guardrail, made checkable** (amends 29). Plugin validates: `claude plugin validate` passes on the plugin folder. Doctor: the doctor's file checks report no ERROR on a scratch venture in a scratch folder outside every live venture, and its Notion checks pass against a scratch area in Avery's own Notion, outside Recall. Critic pass: the spec critic's verdict has no blocker or major. Conflict check: no two model-invocable skills share a trigger phrase or claim the same job.
46. **Escalation in a solo venture** follows 33; the forecast ladder still runs for a solo person against their own milestones (nudge, text, warning) and stops at the person when there is no mentor.
47. **Duplicate words.** "Meeting intake" is a helper; `ledger-intake` stays the skill for inventorying pre-existing material. "What is waiting on me" stays with `ledger-inbox`; "my ledger" is the My Ledger check, which includes the inbox count.

48. **On a `.bdlc` venture, 2.0 behaves as 0.12.0** (amends 44; closes critic finding 3). Until the operator runs the migration, every 2.0 skill detects the 1.x layout and runs 0.12.0 behavior: no new databases written, no DCI regeneration of `raci.md`, no forecast ladder. The renamed skills carry every 0.12.0 trigger phrase and every gate Phrase in their descriptions ("approve epic 1.2" still works), and the alias skills cover the old slash names. The 0.12.0 routine prompts (critic, readout, watchdog) keep working unchanged on unmigrated ventures because they read `.bdlc/` and name skills by phrase; migration rewrites them.
49. **The watchdog runs the forecast ladder** (amends 36). The account watchdog gains a forecast step for migrated ventures. Its boundaries extend to writing Ladder rung and Ladder since on milestone rows, `LEDGER FORECAST:` comments, and the escalation gate row; texts use the same sender and number rules as gates. Personal helpers set forecasts; they never text other people.
50. **Where a held item goes** (amends 38). A person with one vault: hold there. With several, or none: hold in a private pending list at `~/.claude/ledger/pending/` on that person's machine, and ask at the interview which vault, or whether it comes out at all. A held item never goes to the venture before the interview.
51. **Escalation skips the person being chased** (amends 36). Walk the target order (deadline-change decider, parent owner, mentor) and skip anyone who is the person the ladder is already chasing. When every target is that person, rung 3 is the last rung.
52. **Concurrent writers** (amends 41). Source-id dedupe is checked twice: before writing, and again right after; if a second row for the same source appeared, the later row is merged into the earlier and archived, and the merge is logged.

53. **Routines that name a 1.x skill** (amends 48). The 0.12.0 critic and readout routine prompts name `bdlc-critic` and `bdlc-readout` and read the plugin's reference files. So until 2.1 those two alias skills stay callable when a prompt names them explicitly (their descriptions match only the exact old name, which keeps the conflict check clean), and every 2.0 addition to `references/critic-ruleset.md` and to the readout applies only when the venture has `.ledger/config.md`. The release's conflict check confirms both against the 0.12.0 routine prompt text.

## Unknown or unverified

- Where the bridge project lives on disk and what state it is in.
- Whether Granola's connector can place a package on an upcoming meeting; fall back to a page in the state store linked from the invite.
- Whether each operator's Claude has message access for the text digest.
- Whether other people's cloud council rounds still fetch the engine now that it is private.
- Mira's surname (starts with P) and everyone's GitHub usernames, needed for invites at Northfield's setup.
- Nothing here has run a multi-operator venture end to end. Northfield is the first proof.
- Whether a cloud routine can carry a per-routine fine-grained GitHub token (amendment 40). If not, venture helpers on a host account stay unisolated from that account's GitHub and the doctor says so.
- Whether Avery can create an integration in Jon's workspace; if he is not an admin there, Jon creates it and shares only the Ledger page.
