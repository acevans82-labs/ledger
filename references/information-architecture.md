# Information architecture: houses, not rooms

How Ledger lays out Notion when there are multiple ventures, multiple people, and multiple
accounts. This file is the doctrine every skill obeys when it decides WHERE something
lives and WHO can see it. Owner rulings 2026-08-23.

## The three words

Notion has three nouns that sound alike and are not. Get these right and everything else
in this file follows.

| Word | What it is | The picture |
|---|---|---|
| **Account** | A person's Notion login: one email, one password, one person. An account can belong to many workspaces. | A person with a key ring |
| **Workspace** | A whole separate Notion with its own owner, its own member list, its own billing. Two workspaces share nothing unless a person belongs to both. | A house |
| **Teamspace** | A section inside one workspace. Everyone in it is already inside that workspace; a teamspace only organizes the rooms. | A room |

**Ledger uses houses, not rooms.** Teamspaces are not part of the architecture, at all. A
teamspace cannot hold a real boundary: its members are the workspace's members, its
billing is the workspace's billing, and a guest fumbling in the sidebar can wander out of
the room and into the rest of the house. When two humans share a venture, the venture
gets its own house.

## The one rule

1. **One person = one personal workspace.** Their own Notion, their own stuff, nobody
   else inside. Ever.
2. **Two or more humans on a venture = the venture gets its own workspace**, owned by the
   backstop (usually the mentor or the investor-side principal, the person who stays when
   an operator changes), with everyone else a member. The one exception: when the
   OPERATOR owns the business, the venture may instead live in that operator-owner's
   personal workspace under the owner-hosted bridge (its own section below), with every
   other human a page-level guest.
3. **A solo venture may live as a page tree inside the owner's personal workspace.** A
   hobby mission like Open Harbor lives inside Avery's Recall workspace, isolated
   by the one-link rule (the isolation rule in `references/notion-schema.md`). The moment
   a second human joins, it moves to its own workspace, or, when the operator is the
   owner, adopts the owner-hosted bridge in place.

Two corollaries that hold without exception:

- **Nothing about a venture is ever stored in anyone's personal workspace, except the
  owner's own under the owner-hosted bridge.** Not a draft, not a copy of the plan, not
  a private notes page about the venture. The venture's house holds all of it; in the
  owner-hosted layout that house is the Ledger page tree in the OWNER's workspace, and
  even there nothing about the venture lives outside that tree, and nothing venture-
  related ever touches any OTHER person's personal workspace.
- **Nothing personal is ever visible in a venture workspace.** A member of Harbor Lane
  sees Harbor Lane and nothing else about anyone.

## The worked portfolio (the owner's real one)

Corrected 2026-08-24: an earlier version of this file listed ANA as a person and a
Phoenix Foundation venture built around that premise. ANA is a PRODUCT Avery built - an app
run under NDLC, a proof of concept, likely never a business (the belongs-in-the-Ledger gate:
`references/belongs-in-the-ledger.md`). Reid is a person who works on it with Avery. Neither gets
a house here unless ANA graduates into a venture.

Personal workspaces, one per person:

| Person | Personal workspace holds |
|---|---|
| Avery | Recall (the second brain) and Open Harbor (a solo hobby mission, a page tree under the one-link rule) |
| Kira | Her own life: wedding planning, personal goals |
| Sam | His own Recall |
| Reid | His own life, and Echo Journal (an owner-hosted venture page tree; Avery a guest on its Ledger page only) |

Shared venture workspaces, one per venture; a new house appears exactly when a new
shared venture does, never sooner:

| Venture workspace | Kind | Owner | Members |
|---|---|---|---|
| Harbor Lane | business | Avery | Kira (operator), Sam (investor) |
| Project ASS | business | Avery | Sam (the supply-chain idea; Avery + Sam) |

The who-sees-what matrix. A cell says what that person can see of that workspace:

| | Avery personal | Kira personal | Sam personal | Harbor Lane | Project ASS |
|---|---|---|---|---|---|
| Avery | all | nothing | nothing | all (owner) | all (owner) |
| Kira | nothing | all | nothing | all (member) | nothing |
| Sam | nothing | nothing | all | all (member) | all (member) |

Read the Kira row: she sees her own life and Harbor Lane, and has no idea Project ASS
exists. Read the Harbor Lane column: exactly the three people on the venture. That is the
whole point.

## Where a coaching track lives

Same rule, applied to tracks (design brief section 4e):

- **Attached track** (Kira coached on Harbor Lane): lives in the venture's workspace.
  The people are already there; the track is a lens on the venture.
- **Standalone track** (a son through a football season; Kira on life goals): lives in
  the MENTEE's personal workspace, with the mentor invited as a guest on the track's page
  tree only. The mentee's life stays theirs; the mentor sees the track, not the house.

## How Claude reaches each house

Two mechanisms, and every person uses both.

**Mechanism 1: the official Notion connector points at the personal workspace,
permanently.** Each person authorizes the claude.ai Notion connector once, against their
own personal workspace, and never re-points it. That connector serves Recall, personal
pages, and any solo venture living in the personal workspace. It is assumed to be
single-workspace (verify by test when it matters, but plan for the bridge either way).

**Mechanism 2: each shared venture is reached via a bridge.** A bridge is a second,
venture-specific connection that carries a robot key (an internal integration token)
minted inside the venture workspace itself. The token can see exactly what the venture
workspace shares with it and nothing else, so the bridge cannot leak a personal page even
by accident.

### The repo bridge (this release; Claude Code only)

The venture repo declares the venture workspace's MCP server in `.mcp.json` (template:
`templates/repo/mcp.json.md`), running Notion's official open-source MCP server keyed by
an internal integration token. The token lives in each person's local environment under a
per-venture name (for example `NOTION_TOKEN_HARBOR_LANE`), never in the repo; `.mcp.json`
contains only the env var NAME. Open a session in the venture repo and that session
speaks to the venture's house; open a session anywhere else and it cannot.

- One token per venture workspace, minted by the workspace owner.
- Each person holds their own copy of the token in their own shell env or `~/.claude`
  env config; the owner shares it via a password manager or in person, never through
  chat, the repo, or Notion.
- `.ledger/config.md` records `notion_mode: bridge`, the workspace name, and the env var
  name; ledger-doctor probes all three.

### The owner-hosted bridge (a shared venture in the operator-owner's house)

The third layout, for the venture whose OPERATOR is also the business owner: a mentored
solopreneur, someone building their own company with a mentor and an investor looking
in. Houses-not-rooms puts a shared venture in a workspace owned by the backstop because
the backstop is the person who stays when an operator changes. When the operator IS the
owner, that reasoning inverts: the operator is the person who stays, and a separate
workspace would cost a second workspace's billing to put ownership with the person who
leaves. So:

- The venture lives as a **Ledger page tree in the operator-owner's personal workspace**,
  same shape as a solo venture's tree.
- Every other human (mentor, investor) is a **page-level GUEST on the Ledger page**, never
  a workspace member. Teamspaces stay out of the architecture here as everywhere. A
  guest sees the Ledger page tree and nothing else of the owner's house; the owner's life
  stays theirs. This is the standalone coaching track's pattern (the mentor as guest on
  the track's page tree), generalized to a venture.
- The **internal integration is minted in the owner's workspace** and shared ONLY the
  Ledger page, so the bridge cannot see anything personal even by accident. Token
  handling, `.mcp.json`, and the env var are exactly the repo bridge above; the only
  difference is which house minted the token.
- **One Ledger page and one integration per owner-hosted venture.** Guest scope is the
  page, so two owner-hosted ventures in the same owner's workspace get separate pages,
  separate integrations, separate tokens; venture A's guests never see venture B. (This
  differs from connector mode, where one Ledger page serves every solo venture, because
  solo ventures have no guests to scope.)
- `.ledger/config.md` records `notion_mode: bridge` plus `workspace_owner: operator` and
  `workspace_hosting: owner-hosted`; `workspace_name` names the owner's personal
  workspace. (The same hosting with the backstop as host is its own named shape, "The
  three hosting shapes" below.)

The tradeoff, stated honestly: **the backstop does not own the Notion state.** If the
owner walks, the mentor cannot recover the workspace. That is acceptable exactly when
the operator IS the owner, because the business walks with them anyway, and content
continuity for the mentor is already covered by the git repo, which holds every
authoritative markdown document. State in Notion is a mirror of work whose record lives
in git. Houses-not-rooms stays the default for every backstop-owned venture; the
owner-hosted bridge is chosen deliberately at setup, by the "who owns the venture"
question, never by default.

Worked example: Echo Journal. Reid (operator) owns the business, so the Ledger page tree
lives in Reid's personal workspace; Avery (mentor and investor) is a guest on the Ledger
page; the `ledger-bridge` integration is minted in Reid's workspace and shared only that
page; both reach it through the repo bridge.

### The three hosting shapes (`workspace_owner` x `workspace_hosting`, 0.11.0)

Harbor Lane surfaced a shape the two sections above did not name. On 2026-09-01 the
mentor (the backstop) hosted the venture's Ledger page tree in HIS OWN personal workspace,
with Kira (operator) and Sam (investor) as page-level guests, to avoid paying for a
second workspace. That is the owner-hosted bridge's mechanics with the seats reversed:
the host is the backstop, not the operator. Config could only say
`workspace_owner: backstop`, which check 6 read as "must be its own workspace", and the
doctor flagged the venture forever.

So `.ledger/config.md` now carries two knobs, and they are independent:

| Knob | Question it answers | Values |
|---|---|---|
| `workspace_owner` | WHO stays when the other leaves; whose account the state ultimately belongs to | `backstop` (default) or `operator` |
| `workspace_hosting` | WHERE the Ledger page tree physically lives | `venture-workspace` or `owner-hosted` |

The legal combinations:

| `workspace_owner` | `workspace_hosting` | Shape | Host | Everyone else |
|---|---|---|---|---|
| backstop | venture-workspace | houses-not-rooms (the default) | the venture's own workspace, backstop owns it | workspace members |
| operator | owner-hosted | the owner-hosted bridge | the operator-owner's personal workspace | page-level guests on the Ledger page |
| backstop | owner-hosted | the backstop-hosted bridge (Harbor Lane) | the backstop's personal workspace | page-level guests on the Ledger page |

`operator` + `venture-workspace` is not a fourth shape: an operator who creates a
separate workspace for the venture and owns it has become the backstop of that
workspace, and config writes `backstop`. Absent `workspace_hosting` derives from
`workspace_owner` (backstop gives venture-workspace, operator gives owner-hosted), so
every config written before 0.11.0 keeps its meaning.

The backstop-hosted bridge trades exactly what the owner-hosted one trades, reversed:
the backstop DOES own the Notion state (good), but the operator's venture pages live in
someone else's house as a guest, so the operator cannot mint integrations there and
everything the operator creates about the venture must be created under the Ledger page,
where the guest share and the integration can see it. Its mechanics are the owner-hosted
ones (one Ledger page, one integration minted in the host's workspace and shared only that
page, guest shares by email, never Settings, People); ledger-setup's items 7 and 8 run with
the backstop driving; the doctor's check 6 reads both knobs and expects the page tree in
the HOST's workspace with every other person a guest.

### The operator's space is not the venture's (0.11.0)

Kira built Harbor Lane's homework table in her own Notion workspace. Neither the
bridge (which sees only what the Ledger page shares with it) nor the mentor's personal
connector (which sees only the mentor's workspace) could read it; the session read it
through the mentor's logged-in Chrome, which is not a method. The rule, stated once for
every skill: **every artefact about a venture is created under the venture's Ledger page
or in the venture repo.** A homework table, a notes page, a copy of the plan, a list of
contacts: under the Ledger page. Skills that hand the operator homework name the exact
location (ledger-discovery's homework handoff, ledger-coach's epics); the doctor's check 6
lists venture pages it can see outside the tree and asks by name about the ones it
cannot. Reading a personal page through a browser is never the fix; recreating it under
the tree is.

### The hosted bridge (built; 2.0 wires it in)

The repo bridge only works where a repo and a local environment exist, and only for one
workspace per `.mcp.json`. The hosted bridge is the `notion-bridge` app (its own repo,
`acevans82/bridge`, on the owner's Vercel project `notion-bridge`): one MCP endpoint per
destination workspace at `https://<bridge domain>/w/<slug>/<secret>/mcp`, each holding
one integration token in a `BRIDGE_WS_<SLUG>` environment variable. Adding a workspace
needs no code change. It exposes 13 tools (`search`, `fetch_page`, `fetch_database`,
`query_data_source`, `create_page`, `update_properties`, `append_blocks`, `update_block`,
`delete_block`, `archive_page`, `move_page`, `create_comment`, `fetch_comments`); the
state-store contract maps onto them (`references/contracts.md`). Avery's "ACE's Accounting -
Notion Bridge" connector is one destination of this app.

**When the Ledger uses it** (`notion_mode: hosted-bridge`): the Ledger page lives in a
workspace that is not the person's own, and the person wants to reach it from claude.ai
chat or Cowork as well as Claude Code. Northfield is the first: its Ledger lives in Jon's own
Notion workspace (plan decision 23), and Avery and Paul each reach it beside their own.

**Adding a destination (hand steps, never automated):**
1. The workspace owner creates an internal integration in their workspace and shares only
   the venture's Ledger page with it. If the bridge operator is not an admin there, the
   owner does this.
2. The token travels by password manager to the bridge operator, who adds
   `BRIDGE_WS_<SLUG>` (token, name, scope) in the Vercel project or from the bridge's
   admin board, and redeploys.
3. Each person adds a custom connector in claude.ai with their destination URL. The
   secret in the URL is per person when the bridge issues per-person paths; otherwise
   revoking one person means rotating the secret.
4. Smoke test: `tools/list` answers; a wrong secret returns 404; `fetch_page` on the
   Ledger page succeeds.

**Unverified as of 2026-12-14:** the bridge checkout is on branch
`claude/phase-4-bridge-builder`, ahead of its `main`; which branch is deployed was not
checked, and nothing was deployed by the 2.0 build. People are not exposed by the
bridge's tools, so owner resolution falls back to display names there (ledger-doctor
says so).

### Mode summary

| Venture shape | Workspace | `notion_mode` | Claude reaches it via |
|---|---|---|---|
| Solo venture | owner's personal workspace | connector | the official Notion connector |
| Shared venture, backstop-owned | its own workspace | bridge | the repo bridge, or the hosted bridge (`hosted-bridge`) |
| Shared venture, operator-owned | owner's personal workspace, guests page-scoped | bridge, plus `workspace_owner: operator`, `workspace_hosting: owner-hosted` | the repo bridge, or the hosted bridge (`hosted-bridge`) |
| Shared venture, backstop-hosted (Harbor Lane) | backstop's personal workspace, guests page-scoped | bridge, plus `workspace_owner: backstop`, `workspace_hosting: owner-hosted` | the repo bridge, or the hosted bridge (`hosted-bridge`) |

### Reconcile on claim

Whichever path a session takes into a house, its first act on claiming a venture is to
read the Notion deltas since the last session of record (task states, epic states, dates,
operator notes) and flag anything that looks like a replan trigger before doing its own
work (brief principle 11). Notion is authoritative for state, the repo for content; no
standing listener watches the workspace, because sessions and routines are the only
writers of record and the watchdog routine covers the in-between.

## Setup order: get the plumbing right first

**The workspaces and access come BEFORE building the venture out** (owner ruling
2026-08-23: "get the plumbing right first"). Databases, canon, and epics poured into the
wrong house are a migration project; the same work in the right house is a morning.

The 15-minute test, run before any venture content exists:

1. Create the venture workspace (owner: the backstop).
2. Invite every member from `.ledger/config.md`, each with their role noted.
3. Verify each person's Claude can reach it (the bridge probe, per person, on their own
   machine).
4. Run ledger-setup to create the Ledger page and databases inside it.
5. Verify NOTHING landed in any personal workspace.

The owner-hosted variant (no workspace to create):

1. The owner creates the top-level `Ledger` page in their own workspace.
2. The owner mints the internal integration there and connects it to the Ledger page.
3. The owner shares the Ledger page with each other person from `.ledger/config.md` by
   email, as a page-level guest, with their role noted.
4. Verify each person's Claude can reach it (the bridge probe, per person, on their own
   machine).
5. Run ledger-setup to create the databases under the Ledger page.
6. Verify nothing landed OUTSIDE the Ledger page tree, and no guest became a workspace
   member.

If the final verification fails in either variant, that is a Ledger bug: file it against
the skill that wrote the page, and fix the placement before writing anything else. The
test is cheap precisely because it runs while the house is still empty.
