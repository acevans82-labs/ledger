---
name: ledger-setup
description: Wire a venture into a working Ledger pipeline with zero human clicks beyond consent buttons and the workspace clicks Notion gates on a human. Creates or confirms the venture repo, scaffolds the docs tree and .ledger/config.md from templates, walks the human through creating the venture's own Notion workspace and internal integration for shared ventures (the repo bridge, .mcp.json), creates the Ledger page and every database from the schema (idempotent, probe first), registers the venture in the account registry, appends the Ledger block to the repo's CLAUDE.md and the bootstrap block to its README.md, writes the sync-safe .gitignore, pushes every commit it makes, wires optional connectors (Pipedrive, QuickBooks, Calendar, Drive), and reports exactly what it could not do as the user's to-do, ending with the copy-paste bootstrap a fresh laptop needs before the onboarding phrase can work. Use when the user says "set up the ledger", "set up bdlc", "onboard this venture", "wire up the venture", "install the ledger on this business", "install bdlc on this business", "create the venture workspace", "set up the notion bridge", "change my ledger setup", "set up the ledger 2.0 choices" (2.0 ventures only; a 1.x venture goes to ledger-migrate), "onboard <name>'s machine for <venture>", "onboard <name>", "second machine for <venture>", "set up Kira's laptop", or when ledger-doctor reports missing pieces. Setup runs once on the mentor's machine; every other person is onboarded onto their own machine as a second clone.
---

# Ledger-Setup Skill

> **The Ledger leads (2.0.7; overrides anything below where they differ; `references/journey.md`).** Three kinds of question only (`references/journey.md`, "How the Ledger asks"): **one choice**, a single multiple-choice question in ask mode with the recommended option first and marked; a **quick batch**, several quick-hit questions in one turn, each with an ID, options lettered with one marked recommended, so the person dictates every answer in one reply ("1A, 2C, 3: Dana Ruiz"); or a **story**, one open question alone in its turn that asks the person to dictate at length ("be as verbose as you like") and lists what to cover. Choose the lightest kind that gets the answer. **Later** is always an option, with the date it comes back, on every turn that asks anything, batches included. Defaults are offered as a lettered option ("Z. Use the recommended answers"), never as a word to type. Never hand the person a phrase to type or a new thread to open in order to continue: offer the next step as a yes ("Start discovery now? **Yes** / **Later**") and run it in this session on yes; a chip or a new thread only when the person asks for one. A gate below that names a phrase (for example "ready to generate canon") is passed by the person's yes to the offered question. Show what will be written, then write on yes: the playback lists every file and row, bookkeeping included (`.ledger/setup-state.md`, `~/.claude/ledger/registry.md`, a README edit), and nothing outside it is written; a choice the person never answered is set only when the playback showed its default. When the person answers only "OK" or "what now", restate the pending question in one line with its default. Never a numbered list of story questions to answer together: a story question stands alone; a batch holds only quick-hit questions with IDs. Never end a turn on "nothing else is pending": offer the next unfinished journey step, or when every step is done, the next date something will happen and one question ("Anything else before Monday's convene?").

> **Layout first (2.0).** Read `references/layout.md` before anything else. On a 1.x venture (`.bdlc/config.md`, no `.ledger/`) read every `.ledger/` path in this skill as `.bdlc/` and `~/.claude/ledger/` as `~/.claude/bdlc/` when the former is absent, and run exactly the 0.12.0 behavior: no 2.0 database, no DCI regeneration, no forecast ladder, no vaults.

## Purpose

Setup turns "I have a business" into "Ledger can run on it": a venture repo with the `docs/` tree and the config, a Notion workspace holding the Ledger page and the ten databases that hold state and the human reading surface (the venture's OWN workspace for a shared venture, the owner's personal workspace for a solo one; doctrine in `references/information-architecture.md`), a registry row so reporting and doctor know the venture exists, and the CLAUDE block so any session opened in the repo knows the rules. The human's entire contribution is answering the config interview and pressing the buttons platforms gate on a person (OAuth grants, creating a workspace, a workspace invite). Everything else the session does itself, at the highest rung of the tool ladder:

**Plumbing first (owner ruling 2026-08-23).** The workspaces and access come BEFORE building the venture out. For a shared venture, setup does not create a single database until the venture workspace exists, every member is invited, and each person's Claude can reach it through the bridge; the 15-minute test in `references/information-architecture.md` is this skill's items 6 to 8 plus a per-person probe.

1. **MCP tool calls:** the Notion connector (`notion-create-database`, `notion-create-pages`, `notion-update-data-source`, `notion-search`, `notion-fetch`, `notion-get-teams`) does the whole Notion side. Optional connectors (Pipedrive, QuickBooks, Google Calendar, Google Drive) are probed with one cheap read each.
2. **CLI:** `gh` and `git` for the repo.
3. **Raw API:** `gh api` for gaps in the porcelain.
4. **Browser automation via the Claude Chrome extension:** the explicit last resort, for the genuinely web-only (a connector's authorize page).

There is no cloud routine machinery here. Ledger's loop is people and documents; the only scheduled pieces (an optional cloud critic, readout reminders) are wired later by the skills that own them.

## Machines and accounts (owner ruling 2026-08-23)

Setup runs ONCE, on the mentor's machine. The accounts belong to the backstop: the Notion
workspace, the GitHub repo, the connectors, and the consent grants are the mentor's to own
because the mentor is the person who stays when an operator changes. Keyboards belong to
the operator: discovery and everything after it is driven from the operator's own machine,
so the answers are hers and the habit forms at her desk. Each additional person is
therefore onboarded onto their OWN machine as a second clone (see "Onboarding another
person (second machine)" below), never by sharing the mentor's laptop or copying anything
off it. State is in the repo and in Notion, so no machine is precious: a lost laptop is a
fresh clone, and nothing on disk is the only copy of anything.

That last sentence is only true when origin holds everything (0.11.0, Harbor Lane lesson:
fifty commits sat on the mentor's laptop for four weeks and the operator's machine cloned
an empty template). Every item below that says "commit" means "commit and push": run the
commit-and-push block from `references/sync-discipline.md` (`git status --short`, read
it; stage by name; commit; `git push origin main`; `git status -sb` with no `[ahead N]`)
in the same item, never at the end of the run. Setup is also the run that installs the
guards the other machines rely on: the sync-safe `.gitignore` and the README bootstrap
block (item 4), the "Sync discipline" section of the CLAUDE block (item 13), and the
`plugin version` column in the registry (item 12).

## Scope check first: once-per-what?

| Scope | Items | Frequency |
|---|---|---|
| Per user | This plugin installed; Notion connector authorized on claude.ai with write access (personal workspace, permanently); `gh` authed; `~/.claude/ledger/registry.md` exists; optional connectors authorized (Pipedrive, QuickBooks, Calendar, Drive) | once, ever |
| Per Notion workspace | The Ledger top-level page and the ten databases; one link from the owner's Ventures database (Recall) to the Ledger page, if the owner wants it | once per workspace |
| Per shared venture | The venture workspace itself (owned by the backstop, every member invited), the internal integration and its token, `.mcp.json` (the repo bridge), each person's env var | once per shared venture |
| Per venture | The venture repo, `docs/` scaffold, `.ledger/config.md`, CLAUDE block, the Ventures row, the registry row, the venture tag on every database | once per venture |

Never set up twice what one setup covers. A shared venture's workspace is per-venture by design (one house per venture, `references/information-architecture.md`); only solo ventures in the owner's personal workspace share a Ledger page and its databases. On the second and later ventures the per-user rows are expected green: probe them cheaply and move on.

## Probe-what-exists doctrine

Every item below is PROBE, then FIX, then VERIFY with a read-back. Re-running setup against a healthy venture changes nothing and says so in one line per item. Specifically:

- A Notion database is "exists" when `notion-search` (filtered to the Ledger page, in the venture's workspace) returns a database whose title matches the schema name exactly; a near-match ("Epic" vs "Epics") is reported, never silently adopted or duplicated. Ask with buttons: "Use the existing one" / "Create the schema one".
- A database with the right title but missing properties is fixed by `notion-update-data-source` adding the missing properties; existing properties and rows are never removed or renamed.
- A repo file is "exists" when it is present and non-empty; a template file is never overwritten. The CLAUDE block is appended only when its version stamp is absent; a stamp lagging the template's own stamp is reported and a sync offered.
- A registry row is "exists" when the slug matches; a changed repo path or Notion id updates the row in place.
- Notion ids discovered by probing are written to `.ledger/config.md` so every later skill reads ids from config and never searches by title again.

## The run

Work through this table top to bottom.

| # | Item | Probe | Fix (rung) |
|---|---|---|---|
| 1 | `gh` authed | `gh auth status` | guide `gh auth login` (CLI) |
| 2 | Notion reachable | connector mode: one cheap call on the official connector (`notion-list-recent-pages`). Bridge mode: this probe is deferred to item 8, which builds the bridge; the official connector stays pointed at the personal workspace and is not used for the venture | connector mode: browser prompt to the claude.ai connector page (4); the human presses the OAuth consent. Setup cannot proceed to items 9 to 11 without a working Notion path (the connector in connector mode, the bridge in bridge mode); everything else can |
| 3 | Venture repo | `gh repo view <owner>/<slug>`; local clone present at the path the user names (default `~/Ventures/<slug>`, 0.11.0); **the iCloud guard** (`references/sync-discipline.md`): when `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exists (a Mac with iCloud Desktop and Documents sync on) and the chosen or existing path is under `~/Documents` or `~/Desktop`, warn in one line before anything is written and offer `~/Ventures/<slug>` with a button; an existing clone there is grandfathered with the warning repeated by the doctor, never moved by this skill | fresh: `gh repo create <owner>/<slug> --private --clone` into the parent folder the user names (default `~/Ventures`; ask with buttons: private is the default for a business); existing: confirm the path and the remote (2). The repo holds markdown only; no branch protection, no labels, no PR flow is required, because Ledger's state lives in Notion. **THE JUMP (0.10.0, doctrine: `references/thread-naming.md`, "The baton lives in the venture checkout"):** the moment the local venture checkout exists - created, cloned, or identified - call `mcp__ccd_directory__change_directory` to move this session into it, stated to the human in one line. One approval click. Never optional, never replaced by absolute-path workarounds; without it the wrong folder propagates into every chip this venture ever spawns (NDLC field incidents: bridge 2026-08-25, DeeperCut 2026-08-13). Tool absent (headless): say so in one line and continue with absolute paths |
| 4 | `docs/` scaffold | tree exists? `.gitignore` carries the three sync-duplicate patterns? `README.md` carries the Ledger README block (`grep "Ledger README block" README.md`)? | copy from `templates/canon/` (plugin root): `canon/`, `governance/`, `discovery/`, `intake/`, a `phase-plan.md` placeholder; write `.gitignore` from `templates/repo/gitignore.md` (append the block when a `.gitignore` exists without the patterns); append `templates/repo/README-ledger-block.md` to `README.md` with `{{repo_url}}`, `{{slug}}`, and `{{display_name}}` filled (create the file if absent; append, never overwrite; this block is the one instruction a fresh laptop can read BEFORE the plugin exists, 0.11.0); commit and push straight to main (2) |
| 5 | `.ledger/config.md` filled in | file content | short interview, buttons where there are defaults (see "Config interview"); write from `templates/repo/.ledger/config.md`; commit and push (2). Two or more people in People forces `notion_mode: bridge` and asks who owns the venture (`workspace_owner: backstop` or `operator`) and where it is hosted (`workspace_hosting: venture-workspace` or `owner-hosted`, see "Config interview"); one person defaults to `connector` with a button to choose bridge anyway |
| 5b | The 2.0 choices (new ventures are 2.0; doctrine `references/onboarding.md`) | `## Ledger 2.0` in config has `layout: 2.0` and every knob filled | solo (one operator): write the defaults, say so in one line, ask nothing. Multi-operator: the nine questions in `references/onboarding.md`, one per turn with buttons; question 9 (vaults) runs ledger-vault "Create a vault" per vault and writes nothing about it to the venture. Question 3 = someone else's workspace sets `notion_mode: hosted-bridge` and adds item 8b (2) |
| 6 | The venture workspace (`workspace_hosting: venture-workspace` only; `owner-hosted` skips this item whoever the owner is, no workspace is created) | the human confirms a workspace named `workspace_name` exists with every person from config a member | Notion cannot create workspaces via API, so this is the one item the human clicks through, guided click by click: in the Notion app, open the workspace switcher (click the current workspace name, top left), choose "Create or join workspace" then "Create workspace", name it after the venture (the `workspace_name` from config), owner = the backstop (the mentor or investor-side principal, per `references/information-architecture.md`); then Settings, People, "Add members": invite each person from config's People by email, with their role read aloud as they are invited (Kira, operator; Sam, investor). Confirm with buttons when done |
| 7 | The internal integration (bridge mode only) | the human confirms the integration exists and the Ledger page is shared with it; owner-hosted additionally confirms every other person from config is a guest on the Ledger page | guided click by click, in the workspace `workspace_name` names (the venture workspace when `workspace_hosting: venture-workspace`; the HOST's personal workspace, driven by the host, when `workspace_hosting: owner-hosted`, the host being the operator-owner under `workspace_owner: operator` or the backstop under `workspace_owner: backstop`, the Harbor Lane shape): create a top-level page named `Ledger` (this is the page item 9 adopts); then Settings, Connections (or notion.so/profile/integrations), "Develop or manage integrations", "New integration", type Internal, associated workspace = that workspace, name it `ledger-bridge` (owner-hosted: `ledger-bridge-<slug>`, one integration per venture so guest scope stays per-venture); copy the token (the robot key) once, into a password manager entry for the venture; then on the `Ledger` page: the ... menu, Connections, add the integration so it can see the page and everything under it. Owner-hosted only: on the same `Ledger` page, Share, invite each other person from config by email as a page-level GUEST with their role read aloud (Avery, mentor and investor); NEVER Settings, People, which would make them workspace members. The token is shared with the other people via the password manager or in person, never through chat, the repo, or Notion |
| 8 | The repo bridge (bridge mode only) | `.mcp.json` exists in the repo root and names `integration_env_var`; the env var is set in this environment; a probe through the bridge finds the `Ledger` page | write `.mcp.json` from `templates/repo/mcp.json.md` with the venture's env var name, verifying the exact package invocation against Notion's current MCP server docs first; commit and push (2). Tell the person the one line to add to their shell env or ~/.claude env config: `export {{integration_env_var}}=<the token from the password manager>`. Then the restart reality, precisely: Claude Code reads `.mcp.json` at session start, so the bridge goes live only in the NEXT session opened in this repo - and the env var must be in the APP's environment, so if the export was added to the shell config after the desktop app launched, the human must FULLY QUIT and relaunch the app, not just open a new session. This item therefore ends the session's Notion work: finish the Notion-independent items (12 to 15) here, then hand items 9 to 11 to the `setup finish` session via the chip (see "Bridge mode ends twice") |
| 8b | The hosted bridge (`notion_mode: hosted-bridge` only; `references/information-architecture.md`, "The hosted bridge") | the person's Claude lists a custom connector for this venture's bridge destination and one `fetch_page` on the Ledger page succeeds | the workspace owner (e.g. Jon) creates an internal integration in their workspace and shares only the Ledger page with it; the bridge operator (Avery) adds the `BRIDGE_WS_<SLUG>` destination and redeploys; each person adds the custom connector URL in claude.ai. Setup prints these three steps with the exact names; it never handles the token itself (2) |
| 9 | Ledger top-level page | `notion-search` for a top-level page titled "Ledger" in the target workspace (through the bridge in bridge mode; the personal workspace via the connector in connector mode) | bridge mode: adopt the page item 7 created (the integration can only see what was shared with it, so the page must exist; missing -> back to item 7). Connector mode: create the page via `notion-create-pages` at the personal workspace root. Never inside the owner's other systems (the Recall databases stay untouched) (1) |
| 10 | The ten databases | `notion-search` within the Ledger page for each title in `references/notion-schema.md`: Ventures, Phases, Epics, Tasks, Decisions, Assumptions, Metrics, Readouts, Partners/People, Intake | `notion-create-database` per missing database with the exact properties, options, and relations from the schema, created in dependency order (Ventures first, then Phases, Epics, then the rest, since relations need their targets to exist); `notion-update-data-source` for missing properties on existing ones (1). Record every database id in `.ledger/config.md` |
| 10b | The 2.0 databases (2.0 layout only, `templates/notion/workspace-setup.md` Step 3b) | `notion-search` within the Ledger page for Seats, Goals, Milestones, Scenarios, Decision Types, Helpers, Agent Log (plus Accounts, Contacts, Deals when `crm: notion-crm`) | create in Step 3b order, add relations, seed the root seat, the default DCI rows, the helper register rows and the Base scenario, plus the first goals and scenarios rows from J1b when the interview asked them (`references/journey.md`); write the ids under `## Notion` (1) |
| 11 | Ventures row for this venture | query Ventures for the slug | `notion-create-pages` with name, slug, route (blank until discovery), roles, repo URL, status `setup` (1) |
| 12 | Registry row | `~/.claude/ledger/registry.md` has the slug, and the row carries the `plugin version` column (0.11.0) | create the file from `templates/registry.md` if absent; append the row: slug, repo, local path, Notion Ventures row URL, status, and this machine's installed plugin version from `.claude-plugin/plugin.json` (2) |
| 13 | CLAUDE block | `grep "Ledger block v" CLAUDE.md` in the repo | append `templates/repo/CLAUDE-ledger-block.md` to the repo's `CLAUDE.md` (create the file if absent; append, never overwrite); commit and push (2) |
| 14 | Connectors (2.0.7: offered, not just probed; `references/journey.md` J5) | one cheap read each: Pipedrive (a deal count), QuickBooks (`company_info`), Calendar (`list_calendars`), Drive (`list_recent_files`), the recorder (Granola: one meeting search), the CRM, a contacts source | one multi-select listing the systems the venture could use, each with what it would let the Ledger watch (a follow-up turn per system the person picks, for its consent click); never one turn per system the person has no use for: "Connect QuickBooks now? It lets me track burn and runway for you." **Connect now** (the connector page, the person's consent click) / **Not now** (a Later gate row, J5) / **We don't use it** (`off`). Record `on` / `off` / `not connected` per system in `.ledger/config.md`. Never block on one |
| 16 | Gate schema (0.12.0) | `GET /v1/databases/{id}` on Tasks, Epics, Ventures, Decisions through the venture's Notion path (bridge: curl with the token in `integration_env_var`, Notion-Version 2022-06-28; connector: the connector's fetch) and compare property names against `references/notion-schema.md` | PATCH only what is absent, never rename or remove: Tasks gains Kind (action, gate), Gate type (the eleven options), Phrase, Requested by (people), Gate since, Answered, Snoozed until, Chase count, Blocked by (dual_property, synced name Blocks), Phase and Decision relations, Points to, Notes, the `dropped` Status option and the new Source options (resend the full option list; Notion merges by name); Epics gains Blocked by (dual_property, Blocks), Needs human (checkbox) and Escalation reason (text) (2.0.7: the 2.0.6 doctor run found both missing on a live venture); Ventures gains Watchdog heartbeat and Watchdog note; Decisions gains the Category options. Then query Tasks for rows with Kind empty and PATCH each to `action` (existing pending actions never read as gates). Then query Epics for State `escalated` (a state removed in 0.12.0; 2.0.7): list each with its name, the date it entered the state (In-progress date or the plan's last `## Critic Pass` date) and its Waiting on text, and offer the conversion per epic with the operator's yes (**Convert** / **Leave it**): State in-review, Needs human ticked, Escalation reason = the last critic pass's ESCALATE finding, and an escalation-door gate owned by the mentor (ledger-inbox's create-gate helper; Gate type escalation-door, Epic set, Phrase `resolve the escalation on epic <name>`). Never silent; never removes the `escalated` option. Verify with a second GET and a diff; write "Migration 0.12.0 (date): Tasks +n, Epics +n, Ventures +n, m rows backfilled" into `.ledger/setup-state.md`; commit and push. Idempotent: a re-run finds nothing absent and says so (1) |
| 17 | The shared watchdog (0.12.0; once per account, then once per venture; doctrine `references/alerts.md`) | registry `## Watchdog` names a trigger id; `RemoteTrigger get` answers on this account (the owner's); the venture's Ventures row carries a `Watchdog heartbeat` younger than 2h; the integration can post comments (`GET /v1/comments?block_id=<ledger_page_id>` returns 200, not 403) | see "Wiring the watchdog" below: two human clicks (comment capability on the integration; the `ledger-cheap` environment with its env vars), then the session creates or updates the `ledger-watchdog` routine from `templates/routines/routine-watchdog.md` with every registry repo as a source, records the ids, runs it once, reads the run log, and confirms the heartbeat. On a non-owner account this item is reported, never attempted: the to-do names the owner (3 and 4) |
| 18 | Personal helpers on this machine (2.0 layout) | `~/.claude/ledger/helpers.md` lists this venture with the helpers this person turned on | ledger-helpers "Turning helpers on": ask which of the four day-one helpers to run here, install the session-start hook and local scheduled tasks for the chosen ones (2) |
| 19 | First convene (multi-operator, 2.0 layout) | a gate row "Attend the first convene" per operator, or the Decision Types rows show a Relocked date | create the gate rows (ledger-inbox create-gate, Phrase `convene the ledger`) (1) |
| 15 | Recall link (optional, per owner) | the owner's Ventures database (outside Ledger) has a row linking to the Ledger page | ask with buttons: "Add the link" / "Skip". If added, one URL property on the owner's existing row; no other write to the owner's databases (1) |

After items 6 to 8, before item 9 creates anything: verify NOTHING has landed in any personal workspace (`workspace_owner: backstop`), or, owner-hosted (`workspace_owner: operator`), verify nothing has landed OUTSIDE the Ledger page tree in the owner's workspace and no guest has become a workspace member. Repeat that verification in the final report. Venture content in the wrong place is a Ledger bug (`references/information-architecture.md`, the 15-minute test and its owner-hosted variant).

## Wiring the watchdog (item 17)

One dog per account, wholly separate from NDLC's (different environment, sender name, people, and goals; one is never the other). Steps, in order, on the owner's (mentor's) machine:

1. **Comment capability (human, Notion).** notion.so/profile/integrations (or Settings, Connections, "Develop or manage integrations"), open the venture's integration (`integration_name` in config), Capabilities, tick **Read comments** and **Insert comments**, Save. The token does not change. The session verifies: `curl -s "https://api.notion.com/v1/comments?block_id=<ledger_page_id>" -H "Authorization: Bearer $<integration_env_var>" -H "Notion-Version: 2022-06-28"` returns 200. Without this the watchdog's bumps fail with 403 and it says so in `Watchdog note`; the count still advances and the text rung still fires.
2. **The environment (human, claude.ai).** claude.ai/code composer, environment chip, "Add cloud environment": name `ledger-cheap`, network Trusted, env vars `ANTHROPIC_MODEL=claude-haiku-4-5-20251001`, `SMSALERT_APIKEY=<the account's smsalert key>`, `SMSALERT_SENDER=Ledger`, and one `NOTION_TOKEN_<SLUG>=<that venture's token, from the password manager>` per bridge-mode venture. Env vars cannot be set by any API; the session drives the Chrome extension to the form when it is connected and the human pastes the values, otherwise the human does the form. The session reads the environment id from the row (or the human pastes it).
3. **The routine (session).** `RemoteTrigger list` and a human read of claude.ai/code/routines for an existing `ledger-watchdog` (the list API stops at 20). Absent: `RemoteTrigger create` mirroring the shape of a live routine (`get` one first for field names): name `ledger-watchdog`, cron `23 12-23,0-2 * * *`, enabled, `mcp_connections: []` (the Notion connector only when a solo `connector` venture is in the registry), `job_config.ccr.environment_id` = the id from step 2, the prompt from `templates/routines/routine-watchdog.md` as the user event, model `claude-haiku-4-5-20251001`, allowed tools Bash Read Glob Grep WebFetch, `sources` = every registry repo this account can clone. Relay the returned URL and parsed next run time. Present: `RemoteTrigger update` adding the new venture's repo to sources (resend the COMPLETE sources array; a partial update replaces the object).
4. **Record.** Registry `## Watchdog` section (trigger id, environment id and name, cron, sources, `routines_ui_last_read`); each swept venture's `.ledger/config.md` `## Watchdog` section gets `watchdog_trigger: <id>, owner: <name>`; commit and push.
5. **First run.** `RemoteTrigger run <id>`, then `list_runs` (newest) and `get_run_log`: expect each source cloned, `<slug>: heartbeat ok` per venture, no 401 or 403. Then fetch the Ventures row and confirm `Watchdog heartbeat` is within minutes of now. A `<slug> skipped, NOTION_TOKEN_<SLUG> not set` line means step 2's variable did not land.

A later venture is one `update` of sources plus one env var; nothing else changes.

## Notion creation detail (item 10)

The schema file is the source of truth; this section is the mechanics.

1. **Order.** Create in dependency order so relation properties can point at a real target: Ventures -> Phases (relation to Ventures) -> Epics (relations to Phases, Ventures) -> Tasks (relation to Epics) -> Decisions, Assumptions, Metrics, Readouts (relations to Ventures, and to Epics or Phases where the schema says so) -> Partners/People (relation to Ventures, Epics) -> Intake (relation to Ventures).
2. **Parent.** Every database is a child of the Ledger page from item 9, in the venture's workspace. Nothing is created at workspace root.
3. **The venture tag.** Every database carries a `Venture` relation (to Ventures). In a personal workspace one Ledger page serves every solo venture and the tag keeps them apart; a shared venture's workspace holds exactly one venture, and the tag stays for uniform queries. A second SHARED venture gets its own workspace (items 6 to 8 again), never a second page in an existing one.
4. **Status options.** Epics carry exactly the brief's states (`scoped`, `planned`, `in-review`, `approved`, `in-progress`, `waiting-external`, `accepted`, `parked`, `killed`); Phases carry `scoped`, `active`, `gate-pending`, `closed`; Assumptions carry `unconfirmed`, `confirmed`, `refuted`; Metrics carry a `Source` select of `agent-observed`, `operator-reported`. An existing database missing an option gets it added; an option with a different spelling is reported, never renamed.
5. **Views.** Create the default views the schema names (an Epics board by status, a Phases table by venture, an Assumptions table filtered to `unconfirmed`) via `notion-create-view`; skip any the workspace already has.
6. **Verify.** After creation, `notion-fetch` each database and compare property names and types to the schema. Any drift is fixed in the same run or reported by name.
7. **Record.** Write every database id and the Ledger page id into `.ledger/config.md` under `## Notion`. Later skills read ids from config; nobody searches by title twice.

Async creation: `notion-create-database` may return a task id. Poll `notion-get-async-task` until done before creating the next dependent database; never fire the whole set in parallel, since relations need the target id.

## Bridge mode ends twice (0.10.0)

`.mcp.json` loads at session start, so the session that WRITES the bridge (item 8) can
never probe through it. The session boundary is structural, and the ending is a HANDOFF,
not a phrase (`references/next-step.md` form 4; doctrine in
`references/thread-naming.md`):

1. **The first session** runs items 1 to 8 plus the Notion-independent items 12 to 15,
   then ends by spawning the finishing chip. `spawn_task` with `title` EXACTLY
   `{venture} · setup finish *` (the convention title verbatim - the imperative phrase
   the tool's schema asks for goes in `tldr`, per thread-naming law 1), `cwd` = the
   venture checkout (this session's own working directory after THE JUMP in item 3),
   launch mode **Start locally**. The prompt is LEAN: you are the setup finishing run
   for {venture}, born titled `{venture} · setup finish *`; probe the bridge first
   (search for the `Ledger` page through it); then run ledger-setup items 9 to 11, record
   every id in `.ledger/config.md`, and run the Finishing section (doctor, setup-state,
   report, and the intake-or-discovery chip); your predecessor is the thread titled
   `{{this thread's exact title}}`, which owned your title - do not set one; offer its
   archive after you claim. Then arm the repair pass (thread-naming, "The armed repair
   pass"), and only then deliver the final message, ending:

   > **Next:** fully quit and relaunch the app if the token was exported after the app
   > launched, then click the new **{venture} · setup finish** chip below and choose
   > **Start locally**.

   (One action: the restart is a precondition clause of the click, not a second action.)

2. **The `setup finish` session** probes the bridge (a failed probe goes back to item
   8's fixes: env var unset, token revoked, page unshared), runs items 9 to 11, writes
   the ids into config, and owns the Finishing section below - its report is the
   venture's setup report.

If a full app restart was needed and the chip did not survive it, the recovery is the
form-2 fallback: open a new thread in the venture repo and say `set up the ledger` - the run
is idempotent, finds items 1 to 8 green, and continues at 9. The armed repair pass's
wake and ledger-doctor both name this fallback.

Connector mode has no such boundary: one session runs the whole table and Finishing.

## Degraded modes

| Situation | What setup does |
|---|---|
| Notion unreachable (connector not authorized, or the bridge env var unset / server not answering) | Items 3 to 5, 12, 13 complete; items 9 to 11 and 15 are listed in the to-do with the authorize link or the export line; config says `notion: not connected`; the final report opens with the warning |
| The human cannot create the workspace right now | Everything repo-side completes; items 6 to 8 are the to-do, written as the exact clicks; NOTHING is created in the personal workspace as a stopgap (plumbing first; a temporary house becomes a permanent migration). Owner-hosted has no workspace to create; its version of this row is "the owner cannot do the page, integration, and guest-share clicks right now", and the same plumbing-first rule holds: items 7 and 8 become the owner's to-do and nothing is created anywhere until the page and shares exist |
| The token cannot be shared yet (a member unreachable) | The bridge works for whoever has the token; the to-do names the owner, the person, and the password-manager share |
| `gh` cannot create the repo (org permission) | Ask for the local path of a repo the human created; adopt it; to-do carries "create the repo" only if nothing exists anywhere |
| A database exists with a near-match name | Buttons: adopt or create; never both, never silent |
| An optional connector probe fails | `not connected` in config; the venture runs; ledger-reporting will show the metric source as unreachable until fixed |
| Registry file missing | Create from the template; this is the first venture on the account and the report says so |

## Verify read-backs (what "green" means per item)

- 1: `gh auth status` shows the expected account.
- 2: the Notion path answers: `notion-list-recent-pages` without an auth error (connector mode), or deferred to 8 (bridge mode).
- 3: `gh repo view` succeeds and `git -C <path> remote -v` shows it.
- 4: every directory in the template tree exists in the repo; `.gitignore` contains `* 2.*`, `* 2/`, and `*conflicted copy*`; `grep "Ledger README block" README.md` finds the block; `git status -sb` reads `## main...origin/main` with no `[ahead N]`.
- 5: `.ledger/config.md` parses, three roles non-blank, every threshold a number, `notion_mode` set.
- 6: the human confirmed the workspace and every member, by button.
- 7: the human confirmed the integration, the token in the password manager, and the share on the `Ledger` page, by button.
- 8: `.mcp.json` parses and names `integration_env_var`; the env var is set; a probe through the bridge finds the `Ledger` page. When the bridge was just written, that probe belongs to the `setup finish` session the chip spawns ("Bridge mode ends twice"); green for the FIRST session is the file committed, the export line delivered, and the chip spawned.
- 9: `notion-fetch` on the recorded page id returns the Ledger page, in the RIGHT workspace.
- 10: every schema database id in config fetches and matches its property list.
- 11: querying Ventures by slug returns exactly one row.
- 12: the registry row's repo and local path match items 3 and 4, and its `plugin version` equals `.claude-plugin/plugin.json` on this machine.
- 13: `grep "Ledger block v" CLAUDE.md` finds the current stamp.
- 14: each `connected` system answered its probe in this run.
- 15: the owner pressed "Add the link" or "Skip"; nothing else in the owner's databases changed.

## Config interview

Ask only what the template cannot default. Buttons wherever a default exists.

**Order and pace (2.0.7).** Multiple choice with IDs, several per turn where they belong together (`references/journey.md`, "How the Ledger asks"), in this order: the venture's display name and slug (one question, slug proposed); **the profile** (`references/journey.md` J0b: stage, years, people, revenue, anything unusual; one multiple-choice batch, written to `docs/discovery/venture-config.md`); **What do you already have?** (ledger-discovery's Context first question 1, asked here so the person is asked it before anything else about the venture; the answer is written to `docs/discovery/venture-config.md` and discovery starts from "where is it"); **first goals and scenarios** (`references/journey.md` J1b: the six-month and three-year goals as one quick batch, then one or two tangible scenarios for the next six months; asked here when the answer to What do you already have was just an idea or nothing written, otherwise discovery asks it after reading the sources); people and roles; the tier thresholds (defaults shown in one line, **Keep** / **Change**); the operator rate; the connected systems as ONE multi-select ("Connect any of these now? QuickBooks, Drive, Calendar, a recorder, a CRM, contacts", default none; skipped entirely, with `later` recorded, when the answer to What do you already have was just an idea: J5 then comes after discovery's goals); the convene day with the first convene date proposed. A just-an-idea venture keeps this interview to the name, the profile, first goals and scenarios, people, the rate and the convene day, and moves into discovery's interview sooner. Cycle cap, board names and auto-kickoff take their defaults without a question and are listed in the playback. Then play the whole config back in one screen and write it on **Write it** (or change a line first).

- **People and roles:** first the name of the person at the keyboard, asked, never taken from git, the machine or another file (2.0.7: a simulated new founder was addressed by the machine owner's name); then operator, mentor, investor, each a name and a Notion user if resolvable via `notion-get-users`. One person may hold several; say so in the file. Three names are required; setup does not finish with a blank role.
- **Decision-tier thresholds:** spend ceilings for `decide-and-inform` (default $250), `decide-with-review` (default $2,500), `escalate` (above, plus any signature, any new partner, any capital). Categories per tier from the template; the operator can adjust at discovery.
- **Cycle cap:** critic passes before escalation (default 6).
- **Name your board:** the six board members' display names for the `board:` section (skippable; the shipped defaults stand: June (Customer), Marcus (Competitor), Priya (Regulator), Marge (CFO), Sterling (Skeptical Investor), Dee (Operator's Advocate)). One button per seat with the default pre-filled, or one "keep the defaults" button. Names are how the Board is addressed everywhere, including @<name> consult summons.
- **Auto-kickoff:** discovery and scoping start the first epic themselves (default on).
- **Operator hourly rate for burn:** a real number, or "not tracked" (written explicitly; never defaulted to a guess).
- **Notion mode:** two or more people in People forces `notion_mode: bridge`; a solo founder defaults to `connector` (the venture lives in their personal workspace) with a button to choose bridge anyway. Bridge mode then asks WHO OWNS THE VENTURE, with buttons: "the backstop (mentor or investor side)" writes `workspace_owner: backstop` and the venture gets its own workspace (houses-not-rooms, the default doctrine); "the operator" writes `workspace_owner: operator` and the venture lives in the operator-owner's personal workspace with everyone else a page-level guest (the owner-hosted bridge; doctrine in `references/information-architecture.md`). Then, bridge mode asks WHERE THE VENTURE IS HOSTED (0.11.0, `workspace_hosting`), with buttons: "its own workspace" writes `venture-workspace` (the default when the backstop owns it; item 6 creates the house); "a person's own workspace, everyone else a guest" writes `owner-hosted` and asks WHOSE, with one button per person in config (the operator-owner is the classic owner-hosted bridge; the backstop hosting in their own workspace is the Harbor Lane shape, chosen to avoid a second workspace's billing; any other person is refused with the reason: the host must be the owner or the backstop). Owner + `venture-workspace` is refused with "an operator who creates a separate workspace has become the backstop; choose backstop". `venture-workspace` asks `workspace_name` (default: the display name); `owner-hosted` sets `workspace_name` to the host's personal workspace name. Both derive `integration_env_var` (`NOTION_TOKEN_<SLUG>`).
- **Connected systems:** Notion (required); Pipedrive, QuickBooks, Calendar, Drive (each `yes` / `no` / `later`).
- **Notion ids:** filled by items 9 to 11, not asked.
- **Venture slug and display name.**
- **local_path:** not asked - written by setup as the venture checkout's absolute path on this machine (the session's own working directory after THE JUMP, item 3). Chips born on this machine carry it as `cwd` (`references/thread-naming.md`); a second machine's path lives in that machine's registry row, never here.

Write the result to `.ledger/config.md` and commit and push to main.

The shape is the plugin's `templates/repo/.ledger/config.md`: copy it and fill its slots, keeping its `- key: value` lines, key names and sections exactly (People lines as `- <name>: <roles>, notify: notion`; tiers as `tier_decide_and_inform` and friends; database ids as `<name>_db`; the `## Ledger 2.0` and `## Forecast ladder` sections). `scripts/ledger_check.py --venture .` reads those exact keys, and so do the watchdog and the doctor. (2.0.1: an older inline sketch here used different key names; it is gone.)

## The CLAUDE block (item 13)

`templates/repo/CLAUDE-ledger-block.md` is appended verbatim; it tells any session opened in the repo that canon and governance are read-only outside closeout and replan, that Notion ids come from `.ledger/config.md`, that the three roles and their gates apply, that every metric carries a source, and which skill owns which phrase. Keep its version stamp; ledger-doctor compares the stamp to the template's own stamp (the block's revision, not the plugin version) and offers a sync when it lags.

## Second-and-later ventures: the fast path

On any run after the first, items 1, 2, and 14 are expected green. A second SOLO venture in the personal workspace also skips 6 to 8 and finds 9 and 10 green: repo (3) -> scaffold (4) -> config interview (5) -> Ventures row (11) -> registry row (12) -> CLAUDE block (13) -> optional Recall link (15). Under twenty minutes. A second SHARED venture runs items 6 to 10 in full: a new venture means a new house, a new integration, a new token, a new `.mcp.json` (plumbing first); the clicks are familiar the second time and the whole thing is the 15-minute test from `references/information-architecture.md`. A second OWNER-HOSTED venture in the same owner's workspace runs items 7 to 10: no new workspace, but a new Ledger page, a new integration, a new token, and new guest shares, because guest scope is the page and venture A's guests must never see venture B.

## Onboarding another person (second machine)

Triggers: "onboard <name>'s machine for <venture>", "onboard <name>", "second machine for
<venture>", "set up Kira's laptop". This path runs ON THE NEW PERSON'S MACHINE, in a
session opened there, with that person's own Claude account. The one input is the venture
repo URL (`owner/slug` or the GitHub URL); everything else is read from the repo's
`.ledger/config.md`. The mentor's machine is not involved and nothing is copied from it.

Same doctrine as the main run: probe, then fix, then verify with a read-back; zero human
clicks beyond consent buttons; if a clone already exists, pull instead of cloning.

**The bootstrap precondition (0.11.0).** This path is a skill, and a skill lives inside
the plugin, so on a laptop with no plugin the trigger phrase means nothing: nobody is
listening. The person first runs the four-step bootstrap block that ledger-setup's final
report printed and that the venture's `README.md` carries under "Working on this venture
from a new machine" (`templates/repo/README-ledger-block.md`: clone the plugin into
`~/.claude/plugins/marketplaces/local-desktop-app-uploads/ledger`, register the marketplace
and enable the plugin in `~/.claude/plugins/known_marketplaces.json`,
`~/.claude/plugins/installed_plugins.json`, and `~/.claude/settings.json`, relaunch the
app, clone the venture to `~/Ventures/<slug>`). Only then does "onboard my machine for
<venture>" reach this path, whose O2 finds the plugin clone green and moves on. The mentor
sends the person the README link or the block itself; never a hand-typed reconstruction.
`acevans82-labs/ledger` is a private ORGANIZATION repo (moved from the owner's personal
account on 2026-09-28 precisely because a personal private repo refuses read-only
grants). The mentor grants each person read with `gh api -X PUT
repos/acevans82-labs/ledger/collaborators/<login> -f permission=pull` and says so in the
to-do; nobody but the owner pushes to the plugin, and nobody needs to.

| # | Item | Probe | Fix (rung) |
|---|---|---|---|
| O1 | Who this is | fetch `.ledger/config.md` from the venture repo (`gh api repos/<owner>/<slug>/contents/.ledger/config.md` before the clone exists; the local file after) and read `## People` | ask with buttons listing every person in config ("I am Kira (operator)" / "I am Sam (investor)" / ...); the choice sets the role for the rest of the run. A person not in config stops here: the to-do names the mentor as the one who adds them to config and commits (2) |
| O2 | Plugin clone | `~/.claude/plugins/marketplaces/local-desktop-app-uploads/ledger` exists and `git -C <path> remote -v` points at `acevans82-labs/ledger`; `../.claude-plugin/marketplace.json` lists `ledger`; `~/.claude/plugins/known_marketplaces.json` names `local-desktop-app-uploads`; `~/.claude/plugins/installed_plugins.json` and `~/.claude/settings.json` `enabledPlugins` carry `ledger@local-desktop-app-uploads` | this is normally already green, because the bootstrap block (above) is what made this path reachable. Absent anyway (the person is running the phrase from some other install): `mkdir -p` the marketplaces folder, `git clone https://github.com/acevans82-labs/ledger` into that exact path (the same local marketplace convention as the mentor's machine, so doctor check 13 freshness works unchanged); present: `git pull --ff-only`. Then the three registration files: create or merge exactly as the bootstrap block's python does (never overwrite an existing file; add the `ledger` entry if missing; leave present entries alone). Tell the person the app needs a full relaunch before the skills appear; the run continues regardless since the rest is git and MCP (2) |
| O3 | Venture repo clone | `gh auth status`; `gh repo view <owner>/<slug>`; a local clone at the path the person names (default `~/Ventures/<slug>`, 0.11.0; the iCloud guard from item 3 runs here too: a path under `~/Documents` or `~/Desktop` on a Mac where `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` exists gets the one-line warning and the `~/Ventures/<slug>` button before anything is cloned) | `gh` not authed: guide `gh auth login` (CLI). No access: the to-do names the mentor as the one who adds this GitHub account as a collaborator on `<owner>/<slug>` (`gh api -X PUT repos/<owner>/<slug>/collaborators/<login>` from the mentor's machine), and the run continues with what it can. Access and no clone: `gh repo clone`. Clone present: `git pull --ff-only`. Then the push path (0.12.0): `gh auth setup-git` so HTTPS pushes use the gh credential helper, and `git config user.name` and `user.email` set (ask once, write with `--global` when empty); O7's push is the proof (2) |
| O4 | Notion on THIS account and machine | read `notion_mode` from config. Bridge mode: `.mcp.json` present in the clone (it is committed, so yes after O3), the `integration_env_var` set in THIS person's environment, and a probe through the bridge fetches `ledger_page_id` and every `*_db` id config names. Connector mode: one cheap call on the official connector, then `notion-fetch` on the same ids | bridge mode: env var unset -> the person adds THEIR copy of the token to the `env` block of `~/.claude/settings.json` (`"env": {"{{integration_env_var}}": "<token>"}`), the documented home since 0.12.0 because macOS GUI-launched apps do not read shell rc files (a shell `export` is only for terminal sessions); the exact JSON shown, never the value; then note that Claude Code asks to trust the project's `.mcp.json` the first time a session opens in the clone, and that prompt is expected and accepted; the workspace owner shares the token via a password manager or in person, never through chat, the repo, or Notion; then the restart note (the bridge loads at session start; a full app relaunch when the export landed after the app started) and the probe re-runs in the new session - as a form-2 phrase, not a chip, because an app restart does not reliably preserve a chip (`references/thread-naming.md`, the survivors). Not a workspace member (`workspace_owner: backstop`) -> the to-do names the owner and the invite (Settings, People, Add members); not a guest on the Ledger page (`workspace_owner: operator`, owner-hosted) -> the to-do names the owner and the page-level share (on the Ledger page: Share, invite by email as a guest, never Settings, People). Either way the bridge probe itself is unaffected, because the bridge authenticates with the integration token, not the person's membership. Connector mode: connector absent -> browser prompt to the claude.ai connector page (4), the person presses the OAuth consent; a page invisible -> the to-do says exactly what to share and to whom. Nothing is created here; the workspace already exists (1) |
| O5 | Optional connectors, by role | one cheap read each, only for what the role needs | operator: the CRM if config says one is on (Pipedrive or whichever), plus Calendar and Drive if on; investor or funder: nothing beyond Notion read; mentor: whatever the mentor's first machine had per config's `## Connected systems`. Unauthorized: browser prompt, consent button, `not connected` noted in the report; never block (4) |
| O6 | Doctor | run ledger-doctor quick mode in the venture clone (its check 15 confirms the fresh clone equals `origin/main`; an empty-looking clone whose origin is ALSO empty means the mentor's machine never pushed, and the finding says exactly that, naming the mentor and the commit-and-push block, instead of "discovery never ran") | findings are fixed or carried to the to-do |
| O7 | Registry on this machine | `~/.claude/ledger/registry.md` has the slug, with this machine's `plugin version` | create from `templates/registry.md` if absent; append the venture row with the installed plugin version (2). Also append the person's line to `machines:` under `## People` in `.ledger/config.md` (name, role, today's date, `plugin <installed version>`) and commit and push to main (the commit-and-push block; this is the second machine's first push and proves the collaborator grant is write, not read), so config records who runs the venture from where |
| O8 | The journey from this seat (2.0.7; `references/journey.md`) | the role from O1 and the venture's state | the Ledger leads: it does not hand the person a phrase to type. It finds this person's first unfinished journey step (J4 their contacts, J5 their connectors, J7 the decision rows waiting for them, J10 their helpers; an operator on a venture still in discovery: J1, Context first) and offers it as **Start now** / **Later**, then each next step the same way until the person says stop. On a 1.x venture: the old first phrase (operator `start business discovery`; investor or funder their gate phrase) |
| O9 | Phone line (0.12.0) | this person's People line carries `smsalert:<digits>` | ask for the number with one question (or "no texts" as a button); write it onto THEIR OWN line only, with `email:` when they give it; commit and push (ledger-inbox's "add my phone number" is the same edit later) |
| O10 | The push test (0.12.0) | the person has the Notion mobile app installed and signed in as the account the venture shares with, notifications on | create one gate through ledger-inbox's create-gate helper (Gate type other, Owner this person, Requested by this person, Phrase `answer task hello`, Notes "onboarding push test"), ask "did your phone buzz?" with buttons, then close it with the phrase. No buzz: the app, the sign-in account, or notification settings; name all three and leave the gate open so the watchdog's first bump is the second test |

Hard rules for this path, on top of the main list:

- **Never copy tokens or credentials between machines, with one deliberate exception.**
  Each account authorizes its own connectors through its own consent buttons; no `gh auth`
  token, no Notion grant, no connector secret ever leaves the machine it was granted on.
  The exception is the venture's bridge token, which is BY DESIGN one token per venture
  workspace held by every member: it moves via a password manager or in person, typed by
  the person into their own env, and never through chat, the repo, or Notion.
- **The mentor owns the shares.** A missing collaborator grant or an invisible Notion page is
  never worked around; the to-do names the mentor and the exact grant.
- **Nothing is created in Notion but this person's own answers.** This path reads the venture's
  workspace; creating its databases is the main run's job. O8's journey steps write only
  what this person said yes to (their contacts, their decision rows, a Later gate row),
  each logged.
- **Pull, never re-clone.** An existing plugin clone or venture clone is pulled fast-forward.
  A dirty clone is reported, never reset.

The report's shape:

> Onboarding Kira (operator) for Harbor Lane, on this machine.
>
> Done: ledger plugin cloned and registered (restart the app if "start business discovery"
> does not answer), harbor-lane cloned to ~/Ventures/harbor-lane (matches origin/main, 52
> commits), Notion sees the Ledger page and 11 databases, Pipedrive connected, registry row
> added (plugin 0.11.0), machines line committed and pushed.
>
> Your to-do: none.
> Avery's to-do: none.
>
> Doctor (quick): green.
>
> Next in your setup: connect your systems (J5). Start now / Later

## Finishing

1. Run **ledger-doctor** end to end. Setup is not done until the doctor is green, or every yellow is explained and accepted with a button.
2. Record the completed setup in `.ledger/setup-state.md`: what was created, when, by whom, every Notion database id, every connector's status. This is the doctor's baseline.
3. **Report exactly what it could not do as the user's to-do.** One list, each line the item, why the session could not do it (a connector not authorized, a workspace only a human can create, a repo the account cannot create), and the precise action the human takes, delivered to the button where possible. An empty list is stated as empty.
3a. **Print the second-machine bootstrap (0.11.0).** The report carries, verbatim and filled in, the four-step block from `templates/repo/README-ledger-block.md` (the same block item 4 appended to the venture's `README.md`), under the heading "For every other person's laptop", followed by the collaborator grants the mentor makes for each person in config who is not the mentor: `gh api -X PUT repos/<owner>/<slug>/collaborators/<login>` for the venture repo and `gh api -X PUT repos/acevans82-labs/ledger/collaborators/<login> -f permission=pull` for the plugin (read is all a second machine needs). Setup ends with this because the onboarding phrase lives inside the plugin and cannot bootstrap itself; the mentor forwards the block, or the README link, to each person.
3c. **Everyone onboarded, and something chasing (0.12.0).** Two lines: "onboarded: <names with a machines line> / not yet: <names>, deadline <per ledger-discovery's onboarding rule>" and "watchdog: sweeping since <heartbeat> / not wired: item 17 owed by <owner>".
3b. **Confirm origin holds everything.** `git status -sb` in the venture checkout reads `## main...origin/main` with no `[ahead N]`, and `git log origin/main..HEAD` is empty. A setup that ends with an unpushed commit has not finished; run the commit-and-push block and say so.
4. **Go straight into discovery (2.0.7).** End with one question: "Start discovery now? It begins with the material you told me you have." **Yes, now** (Recommended) runs ledger-discovery in this session from Context first; **Later** creates the J1 gate row with its date. Only when the person asks for a fresh thread: **Hand off to the next role with a chip (0.10.0; form 4, doctrine in `references/thread-naming.md`).** The successor is always discovery (2.0.7): its Context first section asks what the person already has, and runs intake on whatever they point at, so nobody has to choose between intake and discovery. Spawn the chip - `title` EXACTLY `{venture} · discovery *`, `cwd` = the venture checkout, `tldr` the imperative phrase, a lean prompt (the role claim, the successor's own birth title as a fact, this thread's exact title as the predecessor whose archive to offer, "the predecessor owns your title - do not set one") - then arm the repair pass, then deliver the final report as the last message, its footer pointing at the chip. In bridge mode this whole Finishing section runs in the `setup finish` session, so that session spawns this chip.

The final report's shape:

> Setup for Harbor Lane.
>
> Created: repo acevans82/harbor-lane (private), docs scaffold, .ledger/config.md, CLAUDE block, Ledger page in Notion, 10 databases, Ventures row, registry row.
> Already existed (unchanged): gh auth, Notion connector, QuickBooks connector.
>
> Your to-do (the session could not do these):
> - Authorize the Pipedrive connector: <link>, press Allow. Until then, pipeline counts are operator-reported.
>
> Doctor: green (origin/main holds every commit). No old documents to comb, so discovery is next.
>
> For every other person's laptop (Kira, Sam): forward them this block or the
> "Working on this venture from a new machine" section of the repo README.
> <the four-step bootstrap block, filled in>
> Grants to make from this machine: `gh api -X PUT repos/acevans82/harbor-lane/collaborators/<login>`
> and `gh api -X PUT repos/acevans82-labs/ledger/collaborators/<login> -f permission=pull` per person
> (read on the plugin; only the owner pushes to it).
>
> **Next:** click the new **harbor-lane · discovery** chip below and choose **Start locally**.

## Hard rules

1. **Probe before create, verify after create.** Idempotent always; a re-run against a healthy venture changes nothing and says so.
2. **Highest rung wins.** Never send the human to a browser for something `gh` or a Notion MCP call can do.
3. **Consent buttons are the human's.** OAuth grants and workspace invites are delivered to the button with everything pre-filled; never worked around.
4. **Never write into the owner's other Notion systems, and never venture content into a personal workspace, except the owner's own under the owner-hosted bridge.** The only permitted write outside the Ledger page is the one optional link on the owner's Ventures row in item 15, and only after a button. A backstop-owned venture's pages live in the venture workspace, full stop; an owner-hosted venture's pages live inside the Ledger page tree in the OWNER's workspace and nowhere else, and never in any other person's workspace (`references/information-architecture.md`).
5. **Never overwrite.** Templates land only where nothing exists; the CLAUDE block appends; config edits are surgical.
6. **Notion is required, everything else optional.** A venture with Notion unreachable finishes setup in repo-only mode with a loud warning in the final report and `notion: not connected` in config; ledger-doctor nags until it is fixed.
7. **Human gates are buttons.** Private or public repo, adopt or create a near-match database, add or skip the Recall bridge: always clickable options, never "go click X in Notion."
8. No em-dashes.
8a. **Every commit pushes** (`references/sync-discipline.md`). No item in this skill ends with a local-only commit; `git push origin main` is part of the item. `git add -A` only after `git status --short` was printed and read in the same turn; stage by name otherwise.
8c. **Gates need a phone and a dog** (0.12.0). Onboarding is not finished until the person's People line has a number or an explicit "no texts", the push test buzzed, and the account's watchdog is sweeping this venture; each is reported by name when it is not.
8b. **The iCloud guard runs before any clone.** A checkout under `~/Documents` or `~/Desktop` on a Mac with iCloud Desktop and Documents sync is warned about and offered `~/Ventures/<slug>`; an existing one is never moved by this skill.
9. **The next-step footer (every turn).** End every human-facing turn with the single next human action as the absolute last content, per `references/next-step.md` (plugin root). Turns ending in buttons are exempt.
10. **Cite and define (every turn).** No bare IDs or rule names in prose for the human; every mention carries its gist, per `references/cite-and-define.md` (plugin root). Business terms get their plain-English gloss from `references/plain-english.md`.

## Outputs summary

- Venture repo at the named path with `docs/` scaffold, `.ledger/config.md`, `.ledger/setup-state.md`, the Ledger block in `CLAUDE.md`, the bootstrap block in `README.md`, the sync-safe `.gitignore`, and `.mcp.json` (bridge mode); every commit on `origin/main`
- Notion: the venture workspace (backstop-owned bridge, human-created and adopted), the owner's personal workspace with the Ledger page guest-shared (owner-hosted bridge), or the personal workspace (connector mode); the Ledger top-level page, ten databases per `references/notion-schema.md`, one Ventures row
- `~/.claude/ledger/registry.md` with this venture's row
- Connector status for Notion, Pipedrive, QuickBooks, Calendar, Drive recorded in config
- The final report: what was created, what already existed, the user's to-do list, and the second-machine bootstrap block with the collaborator grants
- On a second machine: the plugin clone, the venture clone, this machine's registry row, the `machines:` line in config with its plugin version, the person's phone line, the push test, and the role-specific first phrase
- The 0.12.0 gate schema on every database (item 16) and the shared watchdog sweeping the venture (item 17)

## What this skill does NOT do

- Does not run intake or discovery (it ends where they begin).
- Does not diagnose a previously working venture (ledger-doctor).
- Does not create Phases, Epics, Assumptions, or Metrics rows (discovery and scoping do, at their time).
- Does not create the venture workspace or the integration itself (Notion has no API for either); it walks the human through the exact clicks and adopts the result.
- Does not build or deploy the hosted bridge. The bridge exists (the `notion-bridge` app, one destination per workspace; `references/information-architecture.md`, "The hosted bridge"); adding a destination and its token is the bridge operator's hand step, which setup prints.
- Does not touch the owner's Recall or any other Notion database beyond the single optional bridge link.
