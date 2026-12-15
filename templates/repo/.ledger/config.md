# Ledger venture config

Per-venture knobs. Set at setup (ledger-setup interviews you), editable any time. This file is
the source of truth: ledger-doctor diffs it against the live Notion workspace and connectors
and offers to push fixes. Nothing here is secret - credentials for connectors live in the
connector itself (MCP) or in a cloud environment's env vars, never in this file.

## Venture

- venture_slug: <one word, under 15 chars>
  <!-- the venture's short name everywhere a human sees it: thread titles
       ("{venture} · epic 0.2", "{venture} · discovery *"; the convention and title
       table live in the plugin's references/thread-naming.md), the Ventures row in
       Notion, portfolio reports. Defaults to the repo name; set explicitly when that
       is long or multi-word. -->
- local_path: <absolute path of the venture clone on the machine that ran setup>
  <!-- written by ledger-setup after THE JUMP (item 3). Chips born on this machine carry
       it as cwd (references/thread-naming.md, "Chips carry the folder"). Paths are
       per-machine: on any other machine the clone may live elsewhere, and that
       machine's ~/.claude/ledger/registry.md row is the authority, not this value. -->
- kind: business
  <!-- business (default) | mission. A vocabulary profile, not a different process (brief
       section 4d; profiles in the plugin's references/kind-profiles.md). mission = a
       philanthropy, non-profit, or cause: the third role is the funder, the thesis is an
       impact thesis, gate metrics are outcomes / cost per outcome / funding coverage, and
       the ladder ends at Sustainable. Asked first by ledger-discovery. -->
- route: <fresh-idea | existing-business | takeover | turnaround>
  <!-- chosen by ledger-discovery; changes the emphasis of the interview, not the checklist. -->

## People (one line each; roles are comma-separated; a person may hold several)

- <name>: <operator|mentor|investor[,...]>, notify: <channels>
  <!-- roles (brief section 3): operator = day-to-day execution, accepts epics, writes
       readouts; mentor = coaching, reviews critic verdicts and look-backs, approves
       decide-with-review decisions; investor = gates phases and capital, reads the
       investor readout. A solo founder lists all three on one line - every gate still
       runs, it just lands on the same person.
       notify channels, comma-separated: notion (assign/@-mention on the Notion page ->
       Notion mobile push; the mandatory spine, listed first) | smsalert:<countrycode+
       number, no plus> | ntfy:<topic> | mcp:<connector>:<target>.
       Example: "- Kira: operator, notify: notion, smsalert:15555550100"
       Optional (0.12.0): "email: <the address of this person's Notion account>", read by
       ledger-inbox to resolve the Owner and Requested by person properties through
       get-users; without it the match is by display name. Each person adds their own
       phone with "add my phone number" (ledger-inbox), which commits and pushes the line. -->
- <name>: mentor, notify: notion
- <name>: investor, notify: notion
  <!-- kind: mission uses the role word "funder" for this seat; "investor" is accepted as
       an alias and the skills say "funder" back. -->
- machines:
  <!-- informational, one line per person: name, role, onboarded date. The mentor's line is
       written by ledger-setup's first run; every other line by its "Onboarding another
       person (second machine)" path, run on that person's own machine. ledger-doctor check 8
       reads it to say "this machine: <name> (<role>)". Accounts belong to the mentor,
       keyboards to the operator; no machine is precious because state is here and in Notion.
       0.12.0: each line also carries "plugin <version>", the ledger version that machine
       last pulled (written by the onboarding path and refreshed by ledger-doctor check 13
       after a pull), so the watchdog and the doctor can name which machine is behind.
       Every person in People needs a line here by the deadline in ledger-discovery's
       "Onboarding before the interview" (operator before Stage 1, mentor before the first
       spar, investor before the Phase 0 PRD spar); ledger-doctor check 19 reports the gap.
       Example:
       - Kira, operator, onboarded 2026-08-23, plugin 0.12.0
       - Avery, mentor, onboarded 2026-08-20, plugin 0.12.0 -->

## Decision tiers (brief section 4; mirrors docs/governance/decision-rights.md)

- decision_model: dic
  <!-- dic (default) | raci. The shape of docs/governance/raci.md (the filename never
       changes; the doc is titled "Roles and decisions (DIC or RACI)"). dic = Decide /
       Inform / Consult: per decision area, one named person Decides, named people are
       Consulted before it goes live, named people are Informed after. The right shape
       when the doer and the owner are the same person, which is the common case. raci =
       the full Responsible / Accountable / Consulted / Informed table; pick it only when
       the doer and the owner are different people (a real team). Doctrine:
       references/governance.md, "The decision model". -->
- tier_decide_and_inform: spend_max=<amount>, categories=<list>
  <!-- operator decides alone, logs it in the decision log, moves on.
       Example: spend_max=250, categories=supplies,software-under-50-per-month,listing-copy -->
- tier_decide_with_review: spend_max=<amount>, categories=<list>
  <!-- operator proposes, the mentor approves BEFORE it goes live.
       Example: spend_max=2500, categories=pricing,partner-terms,contracts,hiring-contractors -->
- tier_escalate: categories=<list>
  <!-- mentor + investor together; no spend cap because these are the capital and
       structure calls. Example: categories=capital,entity,equity,kill-criteria,phase-gate.
       Anything above tier_decide_with_review.spend_max is escalate by default. -->

## Loop

- cycle_cap: 6
  <!-- max critic passes on any one document before the critic forces ESCALATE to a human.
       The count is derived from "## Critic Pass N" headings in the reviewed file, never
       from Notion state. -->
- critic_venue: session
  <!-- session (default) | routine. session = "spar the PRD" runs the critic in the open
       thread. routine = the optional scheduled cloud critic (templates/routines/
       routine-critic.md) also sweeps epics in state in-review. Both append to the file. -->
- critic_panel: standard
  <!-- standard (default) | off | custom(<comma list of seat names>). Which Board seats
       the critic convenes for a board review on top of its ruleset (references/
       critic-ruleset.md, "The Board"): Customer, Competitor, Regulator, CFO, Skeptical
       Investor, Operator's Advocate. standard convenes the document kind's default
       subset; off runs the bare ruleset; custom(...) names the exact seats. The checks
       stay the spine and the verdict stays single. ("persona" survives as the technical
       term in internals; the humans meet "the Board".) -->

## Board (display names for the six seats)

- board:
  - Customer: June
  - Competitor: Marcus
  - Regulator: Priya
  - CFO: Marge
  - Skeptical Investor: Sterling
  - Operator's Advocate: Dee
  <!-- The six board members' display names. ledger-setup's interview asks "name your
       board" (skippable; these shipped defaults stand). Every skill that voices a
       member writes the name with the seat in parentheses on EVERY mention (owner
       ruling 2026-08-24, matching references/cite-and-define.md's every-mention rule):
       "Marge (CFO)", never bare "Marge" and never a bare seat title once a name exists.
       Findings sign with the name. Saying @<name> in any session ("@Marge does this
       budget hold") summons that member in consult mode: free-form, non-binding, no
       state change (references/critic-ruleset.md, "Consult mode"). -->

## Burn (brief principle 6: money is first-class)

- operator_rate: <number>
  <!-- the operator's hourly rate for burn = hours x rate. Agreed with mentor and investor;
       until agreed it is an unconfirmed assumption in docs/canon/assumptions.md. -->
- currency: USD
- hours_source: operator-reported
  <!-- operator-reported (default; the operator logs hours in the readout) |
       agent-observed:<connector> if a time tool is connected. An agent never guesses hours. -->

## Notion (required; the state store and human surface - brief section 6)

- notion_mode: bridge
  <!-- bridge (default for shared ventures): sessions reach the venture's workspace
       through the repo bridge, the .mcp.json written from the plugin's
       templates/repo/mcp.json.md; which workspace that is depends on workspace_owner
       below. connector (solo ventures): the venture lives as a page tree in the
       owner's personal workspace and sessions use the official Notion connector.
       hosted-bridge (2.0): the Ledger page lives in a workspace that is not this
       person's own (a partner's workspace) and sessions reach it through the notion-bridge app's
       per-workspace connector, named in notion_server below; works in claude.ai chat
       and Cowork as well as Claude Code.
       Doctrine: the plugin's references/information-architecture.md. -->
- workspace_owner: backstop
  <!-- bridge mode only. backstop (default; houses-not-rooms): the venture lives in its
       OWN workspace, owned by the backstop, everyone else a member. operator (the
       owner-hosted bridge): the operator ALSO owns the business, so the venture lives
       as a Ledger page tree in that operator-owner's personal workspace and every other
       person is a page-level GUEST on the Ledger page, never a workspace member; the
       integration is minted in the owner's workspace and shared only the Ledger page.
       Absent means backstop. Doctrine: references/information-architecture.md, "The
       owner-hosted bridge". -->
- workspace_hosting: venture-workspace
  <!-- bridge mode only. Which HOUSE holds the venture's Ledger page tree, independent of
       who owns it. venture-workspace (default when workspace_owner is backstop): the
       venture's own workspace, created for it, everyone a member. owner-hosted: a
       person's PERSONAL workspace hosts the Ledger page tree and every other person is a
       page-level guest on the Ledger page. The two knobs combine into three legal shapes:
       backstop + venture-workspace (houses-not-rooms, the default), operator +
       owner-hosted (the owner-hosted bridge: the operator owns the business and hosts
       it), and backstop + owner-hosted (the backstop hosts the venture in their own
       personal workspace with the operator and investor as page-level guests; chosen
       for Harbor Lane on 2026-09-01 to avoid a second workspace's billing). The fourth
       combination, operator + venture-workspace, is not a shape: an operator-owner who
       creates a separate workspace has simply become a backstop, write that. Absent:
       venture-workspace when workspace_owner is backstop, owner-hosted when it is
       operator. ledger-doctor check 6 reads BOTH knobs. Doctrine:
       references/information-architecture.md, "The three hosting shapes". -->
- notion_server: notion-venture
  <!-- 0.12.0. The NAME of the MCP server every skill writes venture state through, so a
       session that also carries other Notion servers never picks the wrong one:
       notion-venture (bridge mode; the server .mcp.json declares), notion-official
       (connector mode; the claude.ai Notion connector), notion-bridge (the hosted bridge,
       when the notion-bridge project ships). Derived from notion_mode when absent.
       ledger-doctor check 4 verifies this name answers, not any Notion server. -->
- workspace_name: <the workspace holding this venture, e.g. Harbor Lane>
  <!-- bridge mode, workspace_hosting venture-workspace: the venture's own workspace.
       bridge mode, workspace_hosting owner-hosted: the hosting person's personal
       workspace (the operator-owner's, or the backstop's). connector mode: the owner's
       personal workspace. -->
- integration_env_var: <bridge mode only, e.g. NOTION_TOKEN_HARBOR_LANE>
  <!-- the NAME of the environment variable each person sets locally with their copy of
       the venture workspace's internal integration token (the robot key). The token
       itself lives in each person's shell env or ~/.claude env config, NEVER in the
       repo or this file; .mcp.json names this same variable. connector mode: none. -->
- ledger_page_id: <id of the Ledger top-level page inside the workspace above>
- ventures_db: <database id>
- phases_db: <database id>
- epics_db: <database id>
- tasks_db: <database id>
- decisions_db: <database id>
- assumptions_db: <database id>
- metrics_db: <database id>
- readouts_db: <database id>
- partners_db: <database id>
- intake_db: <database id>
- coaching_tracks_db: <database id>
- seats_db: <database id>
- goals_db: <database id>
- milestones_db: <database id>
- scenarios_db: <database id>
- decision_types_db: <database id>
- helpers_db: <database id>
- agent_log_db: <database id>
  <!-- 2.0 only (layout: 2.0). Written by ledger-setup Step 3b or ledger-migrate Step 4;
       the watchdog's step 6b and ledger-doctor read them. A data source id goes in a
       comment under each when the venture's Notion path needs it. -->
- backup_page_id: <the private pre-migration copy; written by ledger-migrate Step 1b>
- venture_page_id: <id of this venture's row/page in ventures_db>
  <!-- all filled by ledger-setup from templates/notion/workspace-setup.md; schema in the
       plugin's references/notion-schema.md. One Ledger page can serve many ventures (a
       personal workspace's solo ventures share one); a shared venture's workspace holds
       exactly that venture - every row is tagged with this venture either way. -->

## Connected systems (notion is required above; the rest are optional)

- pipedrive: <off | on, pipeline_id=<id>, stages=<comma list of stage names that count as "partner signed">>
  <!-- the CRM the agent reads for agent-observed pipeline metrics. -->
- quickbooks: <off | on, realm_id=<id>>
  <!-- books actuals for burn vs budget in readouts. -->
- calendar: <off | on, calendar_id=<id>>
  <!-- readout scheduling and time-box checks. -->
- drive: <off | on, folder_id=<id>>
  <!-- where intake found the pre-Ledger documents; where exported readouts are filed. -->

## NDLC (for Build epics - brief section 1; see the plugin's references/ndlc-integration.md)

- product_repos:
  - <slug>: repo=<owner/repo>, ndlc_wired=<yes|no>, linear_project=<url or none>
  <!-- one line per software product this venture owns. A Build epic hands its NDLC brief
       to THAT repo ("start discovery" for a new product, "run a solo" for a change) and
       accepts the merged result here. ndlc_wired=no means the Build epic's first task is
       ndlc-setup in that repo. No entries = this venture has no software yet. -->

## Coaching tracks (brief section 4e; skill ledger-coach)

- <slug>: mentee=<name>, mentor=<name>, observer=<name|none>, mode=<attached|standalone>, attached_to=<venture_slug|none>
  <!-- one line per track whose folder lives in this repo at docs/tracks/<slug>/. In a
       venture repo every track is mode=attached, attached_to=this venture. A standalone
       coaching repo (<mentee>-coaching) has this section and no Venture section. The
       track's own config is docs/tracks/<slug>/track-config.md. No lines = no tracks. -->

## Watchdog (0.12.0; the escalation ladder for human gates, doctrine references/alerts.md)

- watchdog_trigger: <trig id>, owner: <name>
  <!-- written by ledger-setup item 17 on the account that owns the shared ledger-watchdog
       routine; other machines read it to say who can run the watchdog on demand. -->
- watchdog_ladder_unit: hours
  <!-- hours (default). minutes ONLY during an end-to-end test, so the 1h/2h/4h/8h rungs
       become 1/2/4/8 minutes; ledger-doctor flags any value but hours as YELLOW. -->
- sms_after_hours: 8
  <!-- the bump-only rungs (Notion mention at 1h, 2h, 4h) become bump plus a text to the
       OWNER once the gate is older than this, and on every daily rung after. -->
- requester_after_hours: 48
  <!-- after this age every chase also goes back to the REQUESTER (the person whose step
       is waiting): a mention and a text saying the gate has been ignored, with the
       reassign and snooze phrases. -->
- mentor_after_hours: 96
  <!-- after this age the mentor is mentioned too, when the mentor is neither the owner
       nor the requester. -->

## Readout defaults (mirrors docs/governance/operating-rhythm.md)

- readout_day: <weekday for the weekly operator check-in, e.g. Monday>
- investor_readout_day: <day of month, e.g. 1>
- readout_draft_lead_hours: 24
  <!-- the readout routine pre-drafts this many hours before the cadence slot. -->
- readout_overdue_grace_hours: 48
  <!-- after this the watchdog flags the readout as missed and notifies per People. -->
- timezone: <IANA zone, e.g. America/New_York>

## Ledger 2.0 (the onboarding choices; doctrine references/onboarding.md)

- layout: 2.0
  <!-- written by ledger-setup on a new venture and by ledger-migrate. Its presence (and
       this file living at .ledger/ rather than .bdlc/) is what turns on 2.0 behavior.
       A venture without it runs 0.12.0 behavior (plan amendment 48). -->
- operators: solo
  <!-- solo (exactly one operator) | multi. Derived from People; written so routines
       need not re-derive it. solo skips every question below and takes the defaults. -->
- helper_word: helpers
  <!-- helpers (default) | agents | keepers | <your own word>. Never "watchers". -->
- state_store: notion
  <!-- notion (built) | clickup (listed, not built; setup refuses it with a pointer). -->
- recorder: granola
  <!-- granola (built) | avoma (listed, not built) | none. Comma-separated when a venture
       has both ("granola, avoma"); only built ones run. -->
- crm: none
  <!-- none | attio (default when connected) | notion-crm (built in the state store) |
       salesforce (listed, not built) | other:<name> (listed, not built). -->
- surfaces: claude-code
  <!-- found on the person's setup at onboarding, in preference order:
       claude-chat, claude-code, duet. Per machine; this is the setup machine's. -->
- workspace: <notion workspace name that holds the Ledger page>
  <!-- e.g. a partner's workspace. When it is not the person's own, the hosted bridge
       is the path (references/information-architecture.md, "The hosted bridge"). -->
- host_account: <whose cloud account runs the venture helpers>
  <!-- e.g. the mentor's account until the workspace owner is set up. Venture helpers there get only the venture repo
       and the venture's state store (references/helpers.md, "Two layers"). -->
- convene: weekly, <day>
  <!-- the relock rhythm (plan decision 6). Convene prep runs the day before. -->
- recorder_meeting_rule: all-operators-shared
  <!-- a meeting with every operator present is a venture meeting. Any other meeting is
       held for its convener's vault interview unless marked shared (plan amendment 38).
       Vaults are NEVER named in this file (plan decision 15). -->

## Forecast ladder (2.0; doctrine references/helpers.md, "The forecast ladder")

- forecast_text_after_hours: 48
- forecast_warn_before_hours: 48
- forecast_warn_grace_hours: 24
  <!-- per-helper overrides: "<helper name>: <knob>=<value>" lines below. -->
