---
name: ledger-doctor
description: Preflight and diagnosis for a Ledger venture, in quick and full modes. Verifies .ledger/config.md is present and complete (people and roles, decision tiers, cycle cap, notion_mode), the docs/ tree is present, the Notion path is healthy per mode (bridge: .mcp.json names the env var, the var is set, the bridge reaches the venture workspace; connector: the official connector answers) and the Ledger page and databases exist with the expected properties, optional connectors (Pipedrive, QuickBooks, Calendar, Drive) reported as connected or absent, the registry entry is present, the venture checkout is in sync with origin (no unpushed commits, not behind, not under an iCloud-synced folder; NOT READY on a shared venture with unpushed commits), and no state is stale (epics in-review with no critic pass, waiting-external past its time-box, readouts overdue); when the plugin is behind origin it prints the changelog entries between the installed version and origin before offering the pull. Auto-fixes plain state, names exactly what it cannot, routes setup gaps to ledger-setup. Use when the user says "run the doctor", "check the venture", "is the ledger healthy", "why is Notion out of sync", "something is stuck", at the start of every discovery, scoping, and solo kickoff, and in quick mode at the start of any session that claims a venture.
---

# Ledger-Doctor Skill

## Purpose

Answer one question fast: **can this venture's skills run end to end right now, against a Notion that tells the truth?** Green means yes. Anything else comes with the exact fix, applied automatically where the fix is plain state. The NDLC lesson this skill inherits: configuration and reality drift apart silently, and checking is always cheaper than the silent miss. The Ledger addition: state lives in Notion, written by sessions, and a session that crashed mid-write leaves an epic lying about itself until someone looks.

## Trigger phrases

In the frontmatter. "Run the doctor" is the full checkup. Quick mode is invoked by other skills (ledger-solo's pre-flight, the venture's CLAUDE block at session claim), never scheduled by the human.

## Inputs

- `.ledger/config.md` in the venture repo (people and roles, tiers pointer, cycle cap, rate, connector list, time-box default)
- The `docs/` tree per the brief's canon set, and `CLAUDE.md` for the Ledger block
- Notion, per `notion_mode` in config (the repo bridge for a shared venture, the official connector for a solo one; doctrine in `references/information-architecture.md`): the venture's workspace, the Ledger page, the eleven databases (the ten venture databases plus Coaching Tracks), and the venture's rows; `references/notion-schema.md` for the expected properties
- `~/.claude/ledger/registry.md` (every venture on this machine) and `~/.claude/ledger/update-snooze`
- Optional connectors named in config: Pipedrive, QuickBooks, Calendar, Drive
- The Tasks data source (gates: Kind = gate rows owed to people; 0.12.0) and the Ventures row's `Watchdog heartbeat`
- The installed plugin's `.claude-plugin/plugin.json` version, its `CHANGELOG.md`, and its git origin
- The venture repo's own git state against `origin/main` (`references/sync-discipline.md`), and whether the checkout sits under an iCloud-synced folder

## The checkup (in order, cheapest first)

Each check: probe -> if broken, auto-fix when it is plain state -> re-probe -> report. Never auto-fix anything with judgment in it (a tier threshold, a cycle cap, a person's role, a metric's source tag); flag those with the fix instead.

| # | Check | Probe | On failure |
|---|---|---|---|
| 1 | `.ledger/config.md` present and complete | read it; `kind:` is business or mission (missing -> report the default, business, never add it silently); `notion_mode:` is bridge or connector (missing with two or more people -> flag: shared ventures are bridge; missing solo -> report the default, connector); bridge mode names `workspace_name` and `integration_env_var`, and `workspace_owner:` when present is backstop or operator (missing -> report the default, backstop, never add it silently; any other value -> flag); `workspace_hosting:` (0.11.0) when present is venture-workspace or owner-hosted (missing -> report the default derived from `workspace_owner`: venture-workspace for backstop, owner-hosted for operator, never add it silently; `operator` + `venture-workspace` -> flag, that pair is not a shape, see `references/information-architecture.md`, "The three hosting shapes"); every role (operator, mentor, investor or funder) names a person; tiers reference `docs/governance/decision-rights.md`; `cycle_cap` is an integer 1-12; `rate` present; connector list present | missing file -> ledger-setup; missing role -> flag by name ("no investor named; a solo founder lists themselves"); insane values -> flag, never rewrite |
| 2 | `docs/` tree present | the brief's canon set: `docs/canon/` (venture, goals, market, offer, economics, operations, legal-regulatory, the kind's thesis doc: investment-thesis for business or impact-thesis for mission, assumptions, kpis), `docs/governance/` (decision-rights, operating-rhythm, raci, decision-log), `docs/phase-plan.md` | missing whole tree -> ledger-setup scaffold; missing individual canon files -> "discovery never finished; run ledger-discovery" (never scaffold empty canon); missing `decision-log.md` alone -> create the empty file (auto-fix) |
| 3 | Venture CLAUDE block | the venture repo's `CLAUDE.md` carries the Ledger block with a version stamp matching the stamp on the installed plugin's `templates/repo/CLAUDE-ledger-block.md` (the block's own revision; never the plugin version, which runs ahead whenever a release leaves the block untouched) | absent: append from template (auto-fix); stale stamp: offer the sync (show the diff first) |
| 4 | Notion path alive, per mode | bridge mode, in order: `.mcp.json` exists in the repo root and names the `integration_env_var` from config; that env var is set in THIS session's environment; the server NAMED by `notion_server` in config (`notion-venture` in bridge mode; derived from the mode when the line is absent) is the one loaded in this session, and one cheap probe through THAT server (`notion-search` for the Ledger page) reaches the venture workspace; any other Notion server loaded in the session that describes itself as this venture's workspace is listed as a stray (0.12.0: Harbor Lane's desktop app carried two "Harbor Lane" servers keyed by a dead integration, and a probe through either would have passed for the bridge). Connector mode: one cheap call on the official connector (`notion-search` for the venture page) | bridge: missing `.mcp.json` -> ledger-setup writes it from `templates/repo/mcp.json.md`; env var unset -> report the exact line to add, `export {{integration_env_var}}=<token from the venture's password-manager entry>`, plus the restart note (the bridge loads at session start); probe fails with the var set -> the token was revoked, the Ledger page lost its integration connection, or the invocation drifted from Notion's docs: name all three with their fixes. Connector mode: re-auth via the connector prompt. Either mode absent -> loud warning "repo-only mode; every skill degrades" and ledger-setup |
| 5 | Ledger page and databases | the Ledger page (`ledger_page_id`) named in config exists, in the workspace `workspace_name` names; each of Ventures, Phases, Epics, Tasks, Decisions, Assumptions, Metrics, Readouts, Partners/People, Intake, Coaching Tracks exists with the properties in `references/notion-schema.md` (Ventures has `kind`; Epics has `coaching_track` and `references_epic`; every `## Coaching tracks` line in config has a Coaching Tracks row whose Mode and attached_to match, and every row pointing at this repo has a `docs/tracks/<slug>/` folder) (probe via `notion-fetch` on each data source and compare property names and types); the venture's row exists in Ventures | missing database -> ledger-setup creates it (offer, not silent); missing property -> offer the `notion-update-data-source` fix, show it first; missing venture row -> ledger-setup registers it |
| 6 | Workspace isolation | the Ledger databases are not inside any Recall database, and a shared venture's pages are not inside anyone's PERSONAL workspace (the houses rule, `references/information-architecture.md`), EXCEPT the HOSTING person's own when config says `workspace_hosting: owner-hosted` (0.11.0: the check reads BOTH `workspace_owner` and `workspace_hosting`; the host is the operator-owner under `workspace_owner: operator`, the backstop under `workspace_owner: backstop` with `workspace_hosting: owner-hosted`, the Harbor Lane shape; absent `workspace_hosting` derives from `workspace_owner` as check 1 says): there the venture's pages must all sit under the Ledger page tree in the host's workspace, and every other person must be a page-level guest on the Ledger page, not a workspace member; anything venture-related outside that tree, or a guest promoted to member, is flagged. Either layout: the only inbound link is one from Recall's Ventures to the venture's Ledger page. **The operator's space (0.11.0):** when the session can see it (a personal connector on this account, or a page the operator shared with the bridge), list every page the operator created about the venture OUTSIDE the Ledger page tree (a homework table, a notes page, a copy of the plan) with its title and location; when it cannot see the operator's personal workspace, say UNVERIFIED and ask the operator by name whether any venture page lives outside the tree | flag, naming the page and the workspace or page tree it should be in; never move pages automatically; a page outside the tree routes to the operator with the one-line fix: recreate it under the Ledger page (or move it there, Notion's "Move to"), never as a paste into a database body |
| 7 | Optional connectors | Pipedrive, QuickBooks, Calendar, Drive: one cheap read each, only for those listed in config | report CONNECTED / ABSENT. Absent is never a failure; a metric in `kpis.md` tagged agent-observed with no connector to observe it is flagged ("contractor count is agent-observed but Pipedrive is absent; it will be operator-reported until connected") |
| 8 | Registry entry and this machine | `~/.claude/ledger/registry.md` lists this venture (slug, repo path, Notion page, people, status, and, 0.11.0, the `plugin version` column carrying the ledger version installed on THIS machine; a row without the column is filled from `.claude-plugin/plugin.json`, auto-fix, plain state) and matches config; the `machines:` note under `## People` in config has a line naming this machine's person and role (the line written by ledger-setup's "Onboarding another person (second machine)" path, or the mentor's own line from the first setup), carrying `plugin <version>` equal to the installed version (0.12.0; a line without it, or behind it, is rewritten after check 13's pull: plain state, shown) | append the registry entry (auto-fix, show it); mismatched people or path -> flag; no `machines:` line for this machine -> ask with buttons who this is (from config's People) and append the line (auto-fix, plain state); a person on the line who is not in People -> flag |
| 9 | Stale state: in-review with no critic | every Notion epic in `in-review`: its plan file has at least one `## Critic Pass N` heading newer than the state change; count vs `cycle_cap` | no pass: "the critic never ran or the session died before writing the verdict; run ledger-critic on {{epic}}"; at cap: the mentor owns it, say so |
| 10 | Stale state: waiting-external past time-box | every epic in `waiting-external`: since-date plus time-box vs today | list each with the counterparty and the epic's done-enough rule; route to ledger-acceptance (accept as-is) or ledger-replan (park); never flip the state here |
| 11 | Stale state: readouts overdue | `docs/governance/operating-rhythm.md` cadence vs the Notion Readouts log | list each with days overdue; route to ledger-readout |
| 12 | Notion/repo mirror consistency | every epic directory under `docs/phase-N/` and `docs/solos/` has a Notion row and vice versa; phase states in Notion match the phase plan's current phase; assumption statuses in `assumptions.md` match Notion Assumptions; every `D-nnn` in `docs/governance/decision-log.md` has a Decisions row; every named human in `market.md`'s referral table and `operations.md`'s tools table has a Partners/People row; every intake inventory row has an Intake row. **How to count (0.11.0):** every count comes from QUERYING the data source itself (`notion-query-data-source` on Assumptions, Decisions, Partners/People, Intake, Epics, Tasks), filtered on the `Venture` relation equal to `venture_page_id`, following `has_more` and `next_cursor` until the last page. NEVER count from the Ventures row's relation arrays: a relation property returns at most 25 links with `has_more: true`, so the Harbor Lane doctor reported "25 of 34 assumptions linked" and "25 of 40 intake rows linked" when both were complete. A count that came from a relation array is not a count | orphan row or directory -> flag with both sides; status mismatch -> flag (Notion wins for state, repo for content) and name the skill that should have written the other side; missing Decisions or Partners rows -> flag and route to ledger-discovery Stage 2 step 8 (re-run its mirror, idempotent); never repair silently |
| 13 | Plugin freshness | the ledger plugin install directory vs its origin (`git fetch`, compare HEAD; offline: skip silently); respect `~/.claude/ledger/update-snooze`; **the remote is the org (0.11.3):** `git remote get-url origin` must name `acevans82-labs/ledger`; the old `acevans82/bdlc` address still fetches through GitHub's redirect, so the fix is plain state: `git remote set-url origin https://github.com/acevans82-labs/ledger.git` (auto-fix, shown) | BEHIND: first print the change notice (0.11.0): every `## <version>` entry of the plugin's `CHANGELOG.md` on `origin/main` (`git show origin/main:CHANGELOG.md`) between the installed version (`.claude-plugin/plugin.json` on disk) and the newest, heading plus the first paragraph of each, so every person prompted to pull sees WHAT changed before deciding; then offer "Pull it now (Recommended)" or "Remind me in 3 days" (writes the snooze); a live snooze silences the prompt; after a pull, refresh this machine's `plugin version` in the registry row (check 8) and re-run check 3, because a release that touched the block now offers the block sync; AHEAD: remind the owner to push; DIRTY: report, never pull |
| 14 | Money sanity | `docs/canon/economics.md` has a budget for the active phase; the kind's thesis doc has deal terms (business) or funding terms and a funding-coverage line (mission); config has the operator rate | missing -> flag; these are canon and change only through discovery or a reviewed patch |
| 15 | Origin sync (0.11.0; `references/sync-discipline.md`) | in the venture repo: `git fetch origin` (offline: report UNVERIFIED, never green); the current branch is `main` and tracks `origin/main` (`git rev-parse --abbrev-ref --symbolic-full-name @{u}`); `git log origin/main..HEAD --oneline` is EMPTY (unpushed commits: 0); `git log HEAD..origin/main --oneline` is empty (behind: 0); `git status --short` shows no ` 2.*`, ` 2/`, or `conflicted copy` names and `.gitignore` carries the three patterns from `templates/repo/gitignore.md`; the checkout path is not under `~/Documents` or `~/Desktop` when `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exists (iCloud Desktop and Documents sync on) | unpushed commits N > 0 on a SHARED venture (two or more people in `## People`): **NOT READY**, the fix is the commit-and-push block from the doctrine, printed verbatim with the N commits listed (`git log origin/main..HEAD --oneline`); the same on a solo venture is YELLOW with the same fix; behind origin: prompt `git pull --ff-only origin main` (offer it as a button; a dirty tree or a diverged branch is reported with both sides and never pulled over); not tracking origin: `git branch --set-upstream-to=origin/main main` (auto-fix, plain state); a duplicate file present: name it, never stage it, and say which side (iCloud or another machine) wrote it; missing `.gitignore` patterns: append the block from `templates/repo/gitignore.md` (auto-fix, plain state, shown); iCloud path: YELLOW with the move (a fresh clone to `~/Ventures/<slug>`, then update the registry row and `local_path`), never `mv` the live checkout |
| 16 | Gates owed to this machine's person (0.12.0) | one paginated `notion-query-data-source` on Tasks filtered Venture = `venture_page_id`, Kind = gate, Status in (todo, doing), Owner = the person on this machine's `machines:` line, Snoozed until empty or past; count and list each with its Gate type, target (cited and defined), days since Gate since, Requested by, and its Phrase | never a colour: printed as `waiting on you: N` plus one line per gate with the Phrase in a fence when there is exactly one; the fix is the phrase (ledger-inbox); a gate whose Requested by is this same person is listed under "waiting on others" instead |
| 17 | Gate hygiene (0.12.0; full mode only) | every Tasks row with Kind = gate and Status todo or doing has a resolved Owner, a non-empty Phrase, a Gate since, and exactly one valid target (Epic, Phase, Decision, or Points to); every Epics row with `Needs human` true has at least one open gate pointing at it and every open gate's epic has the flag; no `Blocked by` cycle among tasks or epics; every gate older than `requester_after_hours` has a Requested by (else the mentor is named as the fallback requester) | orphan gate or stale flag: flag with the creating skill (Source) and the plain-state fix offered, never applied silently (assign an owner, clear a stale flag); unresolved owner: name the People line to add `email:` to; a cycle: RED with both ends named |
| 18 | Watchdog heartbeat (0.12.0; `references/alerts.md`) | the Ventures row's `Watchdog heartbeat`, age by `NOW=$(date -u +%s)` subtraction; healthy under 2h inside the awake window (12:23 to 02:23 UTC), under 12h when the newest stamp falls in the sleep gap; `Watchdog note` printed verbatim when non-empty; read the stamp on EVERY venture in the registry before diagnosing this one | property missing: the 0.12.0 migration (ledger-setup item 16). Never stamped on any venture: the routine was never created or its environment lacks every token; on the account that owns it (registry `## Watchdog`), `RemoteTrigger get` the trigger (enabled, next_run_at) and offer `run`; elsewhere name the owner. Missing or stale on THIS venture only: its `NOTION_TOKEN_<SLUG>` is not on the routine's environment or its repo left the sources; the fix is the env var (human, in the claude.ai environment editor) or a `RemoteTrigger update` of sources (owner). Stale: RED, "nothing is chasing gates on this venture". Quick mode includes this check |
| 19 | Onboarding coverage (0.12.0; full mode only) | every person in `## People` has a `machines:` line; compare the venture's stage in Notion against the deadlines in ledger-discovery's "Onboarding before the interview" (operator before Stage 1, mentor before the first spar, investor or funder before the Phase 0 PRD spar) | a person without a line: YELLOW any time, NOT READY for the operator once Stage 1 has started or at kickoff; the fix is the README bootstrap block (`templates/repo/README-ledger-block.md`) sent to that person by the mentor, then "onboard my machine for <venture>" on their laptop |

## Where findings go (the routing table)

The doctor diagnoses; the owning skill acts. Every finding names its door:

| Finding | Routes to | The phrase |
|---|---|---|
| Config, docs tree, CLAUDE block, bridge, Ledger page, databases, registry missing | ledger-setup | "set up the ledger" |
| Canon files missing | ledger-discovery | "start the ledger" / "begin business discovery" |
| Epic in-review with no critic pass | ledger-critic | "spar the plan for epic N.M" |
| Epic at the cycle cap | the mentor, by name, reading the last verdict | none; a human reads |
| Waiting-external past time-box | ledger-acceptance (accept as-is) or ledger-replan (park) | "accept epic N.M" / "park epic N.M" |
| Readout overdue | ledger-readout | "draft the {{kind}} readout" |
| Mirror mismatch | the skill that owns that state transition (named in the finding) | re-run its last step |
| Agent-observed metric with no connector | the operator reports it; ledger-setup to connect | "connect Pipedrive" |
| Plugin behind origin | the pull offer in check 13, after the change notice | a button |
| Unpushed commits, behind origin, or an iCloud checkout | the commit-and-push block or the pull, from check 15 (`references/sync-discipline.md`) | the block printed verbatim, or a button for the pull |
| Decisions or Partners rows missing | ledger-discovery Stage 2 step 8 (its mirror is idempotent) | "re-run the Stage 2 Notion mirror" |
| A venture page outside the Ledger page tree | the operator, by name | "recreate it under the Ledger page" |
| A gate owed to this person | ledger-inbox | the gate's Phrase, printed by check 16 |
| An orphan gate or a stale Needs human flag | ledger-inbox (assign, or clear) | "what is blocking me" |
| Watchdog never stamped or stale | ledger-setup item 17 on the owner's account, or the owner's `run` | "set up the ledger" / "run the watchdog now" |
| A person with no machines line | the mentor sends the README bootstrap block | "onboard my machine for <venture>" on that person's laptop |

## Quick mode: the session heartbeat

Runs at the start of any session that claims a venture (the venture's CLAUDE block invokes it) and inside ledger-solo's pre-flight. It exists because the full checkup only fires at kickoffs, and the human should never have to know the right time to run the doctor.

- **Checks, cheap subset only:** 1 (config), 4 (Notion ping), 8 (registry), 9-11 (the three stale-state checks, against Notion only), 13 (freshness, snooze-respecting), 15 (origin sync: one fetch and three git log lines; 0.11.0), 16 (gates owed: one paginated query; 0.12.0), 18 (watchdog heartbeat: one page fetch; 0.12.0). Nothing that walks every database's schema.
- **Check 15 is never skipped in quick mode**, and its NOT READY on a shared venture is the one quick-mode finding that is said BEFORE the session's own work starts (in one line, with the block), because every later step would build on a checkout that is not the venture. It still does not block: the human may say "push it now" (the session runs the block) or proceed knowingly.
- **Silent when healthy.** All green produces zero output, except two lines on first claim of a venture in a session: `this machine: <name> (<role>)`, from the `machines:` note, so the session and the human agree on who is at the keyboard before any role-gated step runs; and `waiting on you: N` (N = 0 prints too), followed by one line per open gate owed to that person with its Phrase (0.12.0). Five people on five machines each see their own N.
- **Never blocks the work.** One line per finding with the exact fix; then the session proceeds with what it was opened for. A finding may recommend the full checkup; it never runs it unasked.
- Auto-fix follows hard rule 2: plain state only.

## The stuck playbook (when the human says "something is stuck")

1. **Read the literal Notion state** for the epic (`notion-fetch` the row), not a memory of it. Then read the plan file's last `## Critic Pass` heading and the acceptance file. The two sides tell you which session dropped the ball.
2. **Check for an unread verdict.** A critic pass that says REVISE or ESCALATE with no matching state change means the verdict landed in the file and nobody read it. The fix is reading it to the operator and the mentor, not re-running the critic.
3. **Check the external wait.** `waiting-external` with a counterparty and a date is not stuck; it is waiting. Past the time-box it has a done-enough rule. Say which.
4. **Check the tier.** A decision pending at `escalate` with the investor not in the loop is the commonest real stall in a business. Name the person and the question, and the gate task that carries it (0.12.0): a stall with no gate row is the bug, and ledger-inbox's create-gate helper is the fix; a gate row with a high Chase count and no answer is the watchdog working and the person not, and the requester rung says so.
5. **Only then suspect configuration:** a pruned connector, a renamed database, a moved page.

## Output format

```
Ledger-Doctor - {{venture}} - {{date}}
 1. config ................. GREEN (operator Kira, mentor Avery, investor Sam; cap 6)
 2. docs tree .............. GREEN
 3. CLAUDE block ........... GREEN
 4. notion path (bridge) ... GREEN (NOTION_TOKEN_HARBOR_LANE set; bridge reached Harbor Lane)
 5. page/databases ......... YELLOW - Epics missing property "waiting-external since"; fix offered
 6. workspace isolation .... GREEN
 7. optional connectors .... Pipedrive CONNECTED / QuickBooks ABSENT / Calendar CONNECTED / Drive ABSENT
 8. registry ............... GREEN (this machine: Kira (operator))
 9. in-review stale ........ GREEN
10. waiting-external ....... YELLOW - Epic 0.3 (contractor MOU) 18 days on Acme Restoration, time-box 14; done-enough: "two of three signed"
11. readouts ............... RED - investor readout 9 days overdue; say "draft the investor readout"
12. mirror consistency ..... GREEN
13. plugin freshness ....... GREEN
14. money sanity ........... GREEN
15. origin sync ............ RED - 12 commits on main not on origin/main (shared venture); run the commit-and-push block below
16. gates owed ............. waiting on you: 2 (approve epic 0.3; cast my gate vote for phase 0); waiting on others: 1 (Sam, gate-vote, 6 days)
17. gate hygiene ........... GREEN
18. watchdog heartbeat ..... GREEN (stamped 41 min ago; note empty)
19. onboarding coverage .... YELLOW - Sam (investor) has no machines line; the Phase 0 PRD spar is 3 weeks out; send him the README bootstrap block
Verdict: READY / READY WITH WARNINGS / NOT READY - {{the one thing to do first}}
```

Every YELLOW or RED carries its exact fix: a phrase to say, a ledger-setup item, or a connector prompt. Never a vague "check your settings."

When check 13 is BEHIND, the change notice precedes the pull offer, in this shape:

```
Plugin update available: 0.10.1 -> 0.11.0 (2 releases behind)
  0.11.0 - 2026-09-28 - multi-machine sync: push discipline, Notion sync completeness, the third hosting shape
    <first paragraph of the entry>
  0.10.2 - ...
Pull it now (Recommended) / Remind me in 3 days
```

On a standalone run the footer names only doctor-scoped actions: a fix just offered, the full checkup a quick finding recommended, a re-probe after a fix. Never "accept epic X", "run the gate", or a state flip, whatever state the checkup observed: state is reported as fact in the body, and the skill that owns that state carries its own next step. When nothing doctor-scoped remains: "Next: nothing" plus what will ping the human.

## Hard rules

1. Probe, never assume. Verify every auto-fix with a re-probe before reporting it fixed.
2. Auto-fix plain state only (a missing decision-log file, a registry line, a CLAUDE block). Judgment-shaped breakage (tiers, caps, roles, sources, anything in canon) gets flagged with the fix, not applied.
3. Never flip an epic, phase, decision, or assumption state, and never answer a gate. Stale state is reported and routed to the owning skill; a gate is answered only by its owner through ledger-inbox.
4. Optional connectors are reported as connected or absent, never as failures.
5. UNVERIFIED is an honest status (a database the connector cannot read, a page the session lacks access to). Green-on-faith is how days get lost.
6. **Plain English.** Every term in a finding defined from `references/plain-english.md` on first use.
7. **No em-dashes.**
7a. **Counts come from queries, never from relation arrays** (check 12). A relation property caps at 25 links; a number read from one is reported as "at least 25", never as a count.
7b. **Sync discipline is a check, not a courtesy** (check 15; `references/sync-discipline.md`). The doctor never runs `git add -A` on the venture's behalf without printing `git status --short` first, never pulls over a dirty or diverged tree, and never moves a checkout out of an iCloud folder itself.
8. **The next-step footer (every skill, every turn).** Per `references/next-step.md` (plugin root): The single next human action as the absolute last content; "Next: nothing" plus what will ping them when idle is correct. Turns ending in buttons are exempt.
9. **Cite and define (every skill, every human-facing turn).** Never a bare Notion row ID, epic number, criterion number, or rule name: link plus one-clause identity for every epic, briefest gist for every rule - on every mention. Full doctrine: `references/cite-and-define.md` (plugin root).
10. **The standalone footer is doctor-scoped.** A state is a snapshot; the owning skill has context the doctor cannot see.

## What this skill does NOT do

- Does not create the workspace contents, the bridge, databases, repo scaffold, or registry from scratch (ledger-setup; the doctor routes there and offers the individual fixes setup exposes).
- Does not run the critic, acceptance, readouts, or the gate; it names which one is owed.
- Does not touch epic, phase, decision, or assumption state.
- Does not write canon or governance docs.
- Does not answer, create, reassign, or snooze a gate (ledger-inbox), and does not run the watchdog itself beyond offering `run` on the owner's account.
- Does not push the venture's commits unasked (check 15 prints the block; the human says "push it now" or the owning skill's step runs it) and never rewrites history.
