# Ledger in diagrams

Every diagram is Mermaid, so GitHub renders them. Read top to bottom: the whole venture,
then one phase, then one epic, then the seams (NDLC, Notion, the humans).

## 1. The whole venture, start to finish

```mermaid
flowchart TD
    A([Idea, hobby, or inherited business]) --> B[ledger-setup<br/>venture repo + .ledger/config.md<br/>venture workspace + 10 databases]
    B --> C{Prior material?}
    C -- yes --> D[ledger-intake<br/>inventory, classify, keep/merge/archive<br/>pre-answer the interview]
    C -- no --> E
    D --> E[ledger-discovery]
    E --> F[Phase 0 runs<br/>epics in parallel, people execute, agents score]
    F --> G[ledger-closeout Phase 0<br/>gate metrics vs targets, investor brief,<br/>3-button go/no-go, canon patches, graduation]
    G -- GO --> H[ledger-scoping Phase 1<br/>PRD, typed epics, critic spar, kickoff]
    H --> I[Phase 1 runs] --> J[closeout Phase 1] --> K[...Phase N]
    G -- NO-GO / kill criteria hit --> L([Stop, or ledger-replan])
    J -- NO-GO --> L
    F -.-> R[ledger-readout<br/>weekly operator, monthly investor]
    I -.-> R
    F -.-> Q[ledger-reporting<br/>status, blocked, burn, missed readouts]
    I -.-> Q
    style E fill:#fde68a,stroke:#b45309
    style G fill:#bfdbfe,stroke:#1d4ed8
```

The yellow box is where most of the thinking happens (section 2). The blue box is the only
place a phase can advance - and only on gate metrics, never on "we finished the epics."

## 2. Discovery: four stages, two critic spars

```mermaid
stateDiagram-v2
    [*] --> Route: "start business discovery"
    Route --> Stage0: Fresh Idea | Existing Business | Takeover | Turnaround
    Stage0: Stage 0 - thesis sniff test
    Stage0 --> Stage1: worth a full discovery
    Stage0 --> [*]: not worth it (say why)
    Stage1: Stage 1 - deep interview<br/>(business-plan-checklist.md, operator answers by name,<br/>intake pre-answers confirmed not re-asked)
    Stage1 --> Stage2: every checklist item answered or registered as an unconfirmed assumption
    Stage2: Stage 2 - canon + governance docs<br/>venture, goals, market, offer, economics, operations,<br/>legal, investment thesis, assumptions, KPIs,<br/>decision rights, operating rhythm, RACI, decision log
    Stage2 --> Validate: ledger-validate over the register (diagram 10)
    Validate --> Spar1: ledger-critic on researched canon + thesis
    Spar1 --> Stage2: REVISE (cap 6)
    Spar1 --> Mentor1: ESCALATE
    Mentor1: Mentor triage
    Mentor1 --> Stage2
    Spar1 --> Stage3: APPROVED
    Stage3: Stage 3 - phase plan (gate metrics, kill criteria, dates)<br/>+ Phase 0 PRD + typed epic prompts, self-checked
    Stage3 --> Spar2: ledger-critic on the PRD
    Spar2 --> Stage3: REVISE
    Spar2 --> Mentor2: ESCALATE
    Mentor2: Mentor triage
    Mentor2 --> Stage3
    Spar2 --> Sync: APPROVED
    Sync: Notion sync - Venture, Phases, Epics, Assumptions, Metrics
    Sync --> Kickoff: first epics -> in-progress,<br/>operator told Monday's first actions + next readout date
    Kickoff --> [*]
```

## 3. One epic, from prompt to accepted

```mermaid
stateDiagram-v2
    [*] --> scoped: scoping writes epic-prompt.md<br/>(type, owner, tier, date, time-box, done-enough,<br/>gate contribution, what the operator learns)
    scoped --> planned: operator + agent write plan.md
    planned --> in_review: "spar epic N.M"
    in_review --> approved: critic APPROVED
    in_review --> planned: critic REVISE (cap 6)
    in_review --> in_review: critic ESCALATE (Needs human, escalation-door gate)
    in_review --> planned: mentor resolves the escalation (ledger-inbox)
    approved --> in_progress: kickoff
    in_progress --> waiting_external: a stranger has the ball<br/>(contractor, lawyer, NDLC build)
    waiting_external --> in_progress
    in_progress --> acceptance: "accept epic N.M"
    state acceptance {
        [*] --> score: AUTOMATED criteria - agent observes, shows evidence
        score --> ask: REPORTED criteria - operator answers one at a time
        ask --> approver: tier check - with-review needs mentor, escalate needs investor
    }
    acceptance --> accepted: approver says yes, acceptance.md written,<br/>metrics + gate contribution updated
    acceptance --> planned: kick back (structural problem)
    in_progress --> parked: replan
    in_progress --> killed: kill criteria / replan
    accepted --> [*]
```

## 4. The three humans and their gates (one epic, one phase)

```mermaid
sequenceDiagram
    participant O as Operator (Kira)
    participant S as Session (Claude Code)
    participant N as Notion (state)
    participant M as Mentor (Avery)
    participant I as Investor (Sam)

    Note over O,S: epic N.M - Outreach type
    O->>S: "plan epic N.M" (agent preps list + script, operator owns the calls)
    S->>N: planned
    O->>S: "spar epic N.M"
    S->>S: critic pass 1..k (money, time, owner, measurability, kill criteria, learning)
    S->>N: approved
    S-->>M: ESCALATE only if canon change / unconfirmed assumption / cap hit
    M->>S: picks an option (button) -> decision log
    O->>O: does the work (calls, meetings, signatures)
    loop weekly
        O->>S: "draft the pipeline readout"
        S->>N: reads epics, metrics (agent-observed)
        S->>O: asks the operator-reported fields
        O->>M: delivers the readout
    end
    O->>S: "accept epic N.M"
    S->>N: scores AUTOMATED criteria (CRM counts, docs exist)
    S->>O: asks REPORTED criteria (buttons)
    alt tier = decide-with-review
        S->>M: approve? (button)
    else tier = escalate
        S->>M: approve?
        S->>I: approve?
    end
    S->>N: accepted + gate contribution
    Note over O,I: phase gate
    O->>S: "close out phase N"
    S->>N: gate metrics vs targets, burn vs budget
    S->>I: investor brief (one page)
    S->>O: GO / NO-GO button
    S->>M: GO / NO-GO button
    S->>I: GO / NO-GO button
    S->>N: phase closed, next phase scoped
    S->>M: decision-rights graduation review
```

## 5. Who decides what (decision rights)

```mermaid
flowchart LR
    D{A decision comes up} --> T1[decide-and-inform<br/>operator alone<br/>e.g. which contractors to call,<br/>listing copy, CRM stages, spend under tier-1 cap]
    D --> T2[decide-with-review<br/>operator proposes, mentor approves before live<br/>e.g. pricing, lease terms, new tools,<br/>spend under tier-2 cap]
    D --> T3[escalate<br/>mentor + investor<br/>e.g. capital, new property, legal structure,<br/>changing the thesis or a gate metric]
    T1 --> L[(decision-log.md<br/>+ Notion Decisions)]
    T2 --> L
    T3 --> L
    L -. closeout asks: what graduated T2 -> T1? .-> G[the mentorship progress bar]
```

The three tiers are fixed; the paperwork shape is not. `.ledger/config.md`'s
`decision_model` knob renders the roles doc as a DIC table (Decide / Inform / Consult,
the default for the common case where the doer and the owner are the same person) or as
a full RACI (real teams only). How the tiers map onto DIC:
`references/governance.md`, "The decision model".

## 6. The NDLC handoff (a Build epic)

```mermaid
sequenceDiagram
    participant B as Ledger (venture repo + Notion)
    participant O as Operator / Mentor
    participant P as Product repo (NDLC)
    participant R as NDLC routines (cloud)

    B->>B: scoping writes a Build epic: the NDLC brief<br/>(problem, users, criteria, stack, domain, budget, date, which repo)
    B->>B: critic spars the brief as a business plan (why, worth, when)
    B->>O: kickoff: "run NDLC on this in the product repo"
    O->>P: "start discovery" or "run a solo"
    B->>B: epic -> waiting-external (external_ref = repo + phase/solo)
    P->>R: NDLC's own loop: plan -> critic -> build -> test -> acceptance
    R-->>O: needs-human (NDLC acceptance)
    O->>P: "commit" (NDLC squash-merges)
    O->>B: "accept epic N.M"
    B->>B: AUTOMATED: merge happened (gh) - REPORTED: site live on the owned domain,<br/>CRM shows real leads, operator walked the result
    B->>B: accepted
    Note over B,P: two repos, never one. NDLC checks the software. Ledger checks the business got what it paid for.
```

For a website or app Build epic the brief gets a design lane in front of it (owner
ruling 2026-08-24; doctrine in `references/ndlc-integration.md`, "The design flow: BRD,
design system, then NDLC"): Ledger writes the BRD, Claude Design produces the design
system, a human picks the direction, and only then does the NDLC brief exist.

```mermaid
flowchart LR
    BRD[BRD: audience, brand voice,<br/>conversion goals, content inventory,<br/>owned domain, budget, target date<br/>critic-sparred as business questions] --> CD[Claude Design:<br/>the design system,<br/>its own artifact]
    CD --> HR{HUMAN REVIEW:<br/>the owner picks a direction.<br/>Taste is never a critic verdict}
    HR -- "we picked direction B" --> NB[NDLC brief carries the BRD<br/>AND the chosen design system]
    NB --> N[NDLC builds against both.<br/>The design system becomes canon<br/>in the product repo]
```

## 7. Where everything lives

```mermaid
flowchart TB
    subgraph Repo[Venture repo - authoritative CONTENT]
        C1[docs/canon/*]
        C2[docs/governance/*]
        C3[docs/phase-plan.md]
        C4[docs/phase-N/prd, epic-M/prompt, plan + Critic Passes, acceptance]
        C5[.ledger/config.md - people, roles, tiers, ids]
    end
    subgraph Notion[Venture workspace, Ledger page - authoritative STATE + human surface]
        N1[(Ventures)] --- N2[(Phases)] --- N3[(Epics)] --- N4[(Tasks)]
        N3 --- N5[(Decisions)]
        N3 --- N6[(Assumptions)]
        N2 --- N7[(Metrics)]
        N1 --- N8[(Readouts)]
        N1 --- N9[(Partners / People)]
        N1 --- N10[(Intake)]
    end
    subgraph Obs[Observed sources - agents read, never write outcomes]
        P[Pipedrive]:::opt
        Q[QuickBooks]:::opt
        K[Calendar]:::opt
        G[Drive]:::opt
        W[Live websites]:::opt
    end
    subgraph Prod[Product repos - NDLC]
        X[harbor-lane-web]
        Y[property sites]
    end
    S[Claude Code session<br/>the only writer] --> Repo
    S --> Notion
    Obs --> S
    Prod -. Build epics .- N3
    Recall[(Avery's Recall<br/>Ventures db)] -. one link in, nothing out .-> N1
    classDef opt stroke-dasharray: 5 5
```

## 8. The operating rhythm

One month of readouts, defaults from `operating-rhythm.md`. The weekly pair goes operator
to mentor; the month closes with the investor readout, and the gate row only exists in a
month where a phase closes.

| Week | Check-in (operator to mentor) | Pipeline readout (operator to mentor, agent-drafted) | Investor readout (operator to investor) | Phase gate (all three) |
|---|---|---|---|---|
| Week 1 | x | x | | |
| Week 2 | x | x | | |
| Week 3 | x | x | | |
| Week 4 | x | x | x | only when a phase closes |

```mermaid
flowchart LR
    A[Weekly: operator check-in + pipeline readout] --> B[Monthly: investor readout] --> C[Per phase closeout: the gate]
```

A readout that does not land by its slot plus the grace window is marked `missed` by the
watchdog routine and shows up in `ledger-reporting`. Two missed investor readouts escalate.

## 9. The critic, in one picture

```mermaid
flowchart TD
    PANEL[/"The Board, convened per document kind:<br/>June (Customer), Marcus (Competitor), Priya (Regulator),<br/>Marge (CFO), Sterling (Skeptical Investor), Dee (Operator's Advocate)"/] -. voices findings through the checks .-> IN
    IN[document: canon / thesis / PRD / epic plan] --> C0{origin check<br/>epic prompt exists and matches?}
    C0 -- no --> ESC
    C0 -- yes --> C1{1 canon change proposed?}
    C1 -- yes --> ESC[ESCALATE to mentor<br/>batch every flag into one triage]
    C1 -- no --> C2{2 leans on an unconfirmed assumption?}
    C2 -- yes --> V[ledger-validate: research it<br/>batch every claim, dated sources]
    V -- CONFIRMED --> C3
    V -- NARROWED --> REV
    V -- REFUTED / UNTESTABLE --> ESC
    C2 -- no --> C3{3 untracked pending action?}
    C3 -- yes --> REV[REVISE - findings written for a learner]
    C3 -- no --> C4{4 every PRD criterion addressed?}
    C4 -- no --> REV
    C4 -- yes --> C5{5 money: cost, burn, who pays, if it fails?}
    C5 -- no --> REV
    C5 -- yes --> C6{6 time: date, critical path, external waits, time-box?}
    C6 -- no --> REV
    C6 -- yes --> C7{7 owner + decision tier named?}
    C7 -- no --> REV
    C7 -- yes --> C8{8 every criterion AUTOMATED or REPORTED,<br/>no agent measuring what it can't observe?}
    C8 -- no --> REV
    C8 -- yes --> C9{9 kill criteria + contingency?}
    C9 -- no --> REV
    C9 -- yes --> C10{10 what the operator learns?}
    C10 -- no --> REV
    C10 -- yes --> OK[APPROVED]
    REV --> CAP{cycle = cap?}
    CAP -- yes --> ESC
    CAP -- no --> IN
```

Smells the critic names by name: fake precision, one-anecdote-as-proof, unresearched
claim, unowned work, dateless epics, "we'll figure out money later", optimism without a
contingency.

The Board is a set of lenses, not a fourth routine: each document kind convenes a subset
(the thesis gets all six), findings are written as the member with the name and seat on
every mention ("Marcus (Competitor) says:") and signed with the name, the ordered checks
stay the spine, and the verdict stays single ("the Board approved it / sent it back /
escalated"). Knob: `critic_panel: standard | off | custom` in `.ledger/config.md`; names
in config's `board:` section; the roster is in `references/critic-ruleset.md`,
"The Board".

## 10. Validation: agents challenge before humans decide

```mermaid
flowchart LR
    IN[claim, assumption id, or whole doc] --> K[classify the kind<br/>demand / pricing / competitors / unit cost /<br/>regulatory / channel / timeline / behavior]
    K --> M[methods per kind]
    M --> M1[web comps: listings, rate cards,<br/>competitor sites, code and statute]
    M --> M2[connected data:<br/>CRM counts, books, calendar]
    M --> M3[base rates + sensitivity:<br/>best / base / worst, what has to be true]
    M --> M4[field-test design:<br/>cheapest real test, pass/fail threshold]
    M1 --> T[triangulate: 2+ independent dated sources,<br/>graded primary / secondary / anecdotal]
    M2 --> T
    M3 --> T
    M4 --> VU
    T --> VC[CONFIRMED]
    T --> VN[NARROWED to a range]
    T --> VR[REFUTED]
    VU[UNTESTABLE: needs field test]
    VC --> REG[(assumptions.md + Notion Assumptions<br/>docs/validation/date-slug.md<br/>market.md comparables section)]
    VN --> REG
    VR --> REG
    VU --> REG
    REG --> REC[recommendation by tier:<br/>reprice / narrow ICP / add contingency / change gate metric<br/>applied by the tier holder, never silently]
```

The verdict table feeds the critic's second check (diagram 9) and discovery's sniff test
and canon spar (diagram 2). A Research epic exists only for the field-test branch.

## 11. The stage ladder

```mermaid
flowchart LR
    H[hobby] -->|discovery: a thesis and<br/>one proof point exist| HY[Hypothesis]
    HY -->|closeout: core transaction repeated<br/>by the operator through the intended channel<br/>count + channel metrics| P[Proof]
    P -->|closeout: written playbook run by a non-founder;<br/>per-transaction economics positive| R[Repeatable]
    R -->|closeout, investor or funder confirms: growth constrained<br/>by capital, not process; playbook holds under volume| S[Scalable]
    S -->|kind business - closeout, investor confirms: returns model<br/>an outsider would fund; deal terms + governance| I[Investable]
    S -->|kind mission - closeout, funder confirms: recurring funding<br/>covers operations at volume; funding terms + governance| SU[Sustainable]
    SU -.->|optional sixth rung, funder confirms:<br/>capital base or multi-year pledge, no annual ask| EN[Endowed]
    I -.->|demote at closeout: kill criterion fired<br/>or a refuted assumption invalidates an earlier gate| HY
    SU -.->|demote, same rule| HY
    style I fill:#bfdbfe,stroke:#1d4ed8
    style SU fill:#bbf7d0,stroke:#15803d
```

Phases are not on this picture on purpose: a phase earns a rung (`earns_stage`) or earns
`none` (a hardening phase), and only its closeout moves the venture along an arrow. The
dashed arrows are demotion (any lower rung, not only Hypothesis) and the opt-in Endowed
rung. The ladder has two tops, one per kind (section 4d): a business ends at Investable
(blue), a mission at Sustainable (green); the five rungs below are shared. Harbor Lane's
plan: Phase 0 earns Proof, 1 Repeatable, 2 Scalable, 3 Investable.

## 12. Coaching tracks: attached and standalone

```mermaid
flowchart TB
    subgraph V[Venture: Harbor Lane - canonical]
        VC[canon + investment thesis]
        VE3[epic 0.3 contractor outreach]
        VE4[epic 0.4 pricing test]
        VDR[decision-rights.md<br/>graduation at closeout]
        VCI[operator check-in, weekly]
    end
    subgraph TA[Coaching track: kira - ATTACHED<br/>harbor-lane/docs/tracks/kira/]
        TAG[goals.md - beside the venture's, never restating]
        TAE1[coaching epic: runs the calls unprompted]
        TAE2[coaching epic: proposes the rate with a basis]
        TADR[decision-rights.md - points at the venture's,<br/>lists the watched categories]
        TAR[graduation report]
    end
    TAE1 -- references_epic --> VE3
    TAE2 -- references_epic --> VE4
    TADR -. reads .-> VDR
    VDR == closeout writes the graduation review ==> TAR
    TA -- check-in folded into --> VCI
    TA -- attached_to --> V
    subgraph TS[Coaching track: fall-season - STANDALONE<br/>mason-coaching/docs/tracks/fall-season/]
        TSG[goals.md - pre-season / season / off-season]
        TST[growth-thesis.md - where, where to, why this path]
        TSE[mentee's own epics: sprint ladder, own the Sunday plan]
        TSDR[decision-rights.md - the mentee's categories]
        TSR[graduation report - at each phase closeout]
        TSO([observer: reads, decides nothing])
    end
    TST --> TSE --> TSDR --> TSR
    TSR -.-> TSO
    M([Mentor: Avery]) --- TA
    M --- TS
    K([Mentee: Kira]) --- TA
    K -. may also be the mentee of .- TS2[another standalone track<br/>kira-coaching/docs/tracks/life-goals/]
    K == and the MENTOR of ==> TS3[a standalone track of her own<br/>atlas-coaching/docs/tracks/atlas/]
    AT([Mentee: Atlas]) --- TS3
    SH([Sam]) --- TS4
    M == mentors Sam on Claude mastery ==> TS4[standalone track<br/>sam-coaching/docs/tracks/claude-mastery/]
    SH == mentors Avery on buying and selling cars ==> TS5[standalone track<br/>ac-coaching/docs/tracks/cars/]
    M --- TS5
    N[(Notion: Coaching Tracks database<br/>Epics.coaching_track, Epics.references_epic)] --- TA
    N --- TS
    style V fill:#fde68a,stroke:#b45309
    style TA fill:#ddd6fe,stroke:#6d28d9
    style TS fill:#ddd6fe,stroke:#6d28d9
```

The yellow box is the only canonical thing in the top half: the attached track reads and
references it, never writes it, and the venture's closeout is what writes the track's
headline report. The standalone track has no venture behind it, so it carries a growth
thesis of its own. Attaching a standalone track keeps everything in its box and adds the
reference arrows; detaching keeps the box and freezes the arrows into text notes. Nothing
crosses between two tracks except the person.

Tracks are pairwise, and the pairs compose into chains with no hierarchy object anywhere:
Avery mentors Kira on Harbor Lane while Kira mentors Atlas in a standalone track of
her own, and neither track knows about the other. Each keeps its own goals, decision log,
and graduation report. "The mentee now mentors someone" is a legitimate top rung of a
track's ladder, and the strongest graduation evidence there is (brief section 4e).

Tracks are also directional (owner ruling 2026-08-24, second feedback sitting): two
people can hold two opposite-direction tracks at the same time. Avery mentors Sam on
Claude mastery in one track. Sam mentors Avery on buying and selling cars in the other.
Each track has its own canon, rhythm, and graduation ladder, and a role in one track has
zero bearing on the other.

## 13. The houses

Every person keeps one personal workspace; every shared venture gets its own workspace,
owned by the backstop. Claude reaches a personal house through the official connector and
a venture house through that venture's bridge. Full doctrine:
`references/information-architecture.md`.

```mermaid
flowchart TB
    subgraph People[The people]
        Avery([Avery])
        KE([Kira])
        SH([Sam])
    end
    subgraph Personal[Personal houses - one per person, nobody else inside]
        PAC[Avery's workspace<br/>Recall + Open Harbor<br/>a solo hobby mission, one-link rule]
        PKE[Kira's workspace<br/>her life, wedding planning]
        PSH[Sam's workspace<br/>his Recall]
    end
    subgraph Shared[Venture houses - one per shared venture, owner = the backstop]
        AH[Harbor Lane<br/>owner Avery<br/>Kira operator, Sam investor]
        PA[Project ASS<br/>owner Avery<br/>Avery + Sam, supply chain]
        MORE([one more house appears per<br/>shared venture, never sooner])
    end
    Avery == connector ==> PAC
    KE == connector ==> PKE
    SH == connector ==> PSH
    Avery -. bridge .-> AH
    KE -. bridge .-> AH
    SH -. bridge .-> AH
    Avery -. bridge .-> PA
    SH -. bridge .-> PA
    style PAC fill:#d1fae5,stroke:#047857
    style PKE fill:#d1fae5,stroke:#047857
    style PSH fill:#d1fae5,stroke:#047857
    style AH fill:#fde68a,stroke:#b45309
    style PA fill:#fde68a,stroke:#b45309
    style MORE stroke-dasharray: 5 5
```

Solid arrows are each person's official Notion connector, pointed at their personal house
permanently. Dotted arrows are bridges: today the repo bridge (`.mcp.json` in the venture
repo, token in each person's env; Claude Code only), later the hosted bridge (the
`notion-bridge` NDLC project) for claude.ai chat and Cowork. No arrow crosses from a
venture house into a personal house or between personal houses: Kira cannot see
Project ASS, and nobody sees anyone's personal workspace. The shared row grows one house
per shared venture and no other way; a product like ANA (an app Avery built, run under NDLC)
gets no house unless it graduates into a venture (diagram 14).

## 14. The belongs-in-the-Ledger gate

Not every piece of software Avery builds is a venture, and most should never become one.
ledger-discovery runs this gate before Stage 0; a thing that fails it is politely declined
("this is an NDLC project, not a venture"). Full doctrine and the worked examples:
`references/belongs-in-the-ledger.md`.

```mermaid
flowchart TD
    Q1{Software you are building for yourself<br/>or a friendly, with no intent to make it<br/>a business or a mission?} -- yes --> N1([NDLC only. Stop.<br/>DeeperCut, ANA, Inbox-for-Miller today])
    Q1 -- no --> Q2{Does someone other than you depend on it,<br/>AND do you intend to invest in growing it -<br/>money, a second person, or your committed time?}
    Q2 -- no --> N2([NDLC only, or nothing])
    Q2 -- yes --> Q3{Is the intent profit or outcome?}
    Q3 -- profit --> B[Ledger, kind business<br/>e.g. Harbor Lane]
    Q3 -- outcome --> M[Ledger, kind mission<br/>e.g. openharbor, solo]
    B --> Q4{Does it already have a proof point?}
    M --> Q4
    Q4 -- yes --> R1[Existing Business route,<br/>the proof point rides along]
    Q4 -- no --> R2[Fresh Idea route]
    style N1 fill:#e5e7eb,stroke:#6b7280
    style N2 fill:#e5e7eb,stroke:#6b7280
    style B fill:#fde68a,stroke:#b45309
    style M fill:#bbf7d0,stroke:#15803d
```

A no at the gate is not a demotion; it is the right lifecycle. An NDLC product graduates
only when it shows a spark someone decides to invest in, and then it onboards WITH the
proof point that was the spark, through the Existing Business route. The graduation path:
`references/ndlc-integration.md`, "The graduation path: product to venture".

## 15. One board review

The Board, mechanically: a chain, not a mesh. The convened members sit in the fixed
outside-in order, each reading the document plus every finding before it, a synthesizer
merges, the ruleset checks decide, one verdict comes out. On every pass after the first
the review OPENS with the prior-findings disposition ledger, and on pass 1 each member
starts from its own consultation watchlist. The whole review is one critic pass. Full
doctrine: `references/critic-ruleset.md`, "The Board". (Earlier releases called this a
panel sitting.)

```mermaid
sequenceDiagram
    participant A as Planner (author of the doc)
    participant P as Board chain (seats in fixed order)
    participant S as Synthesizer
    participant R as Ruleset checks
    participant M as Mentor

    A->>P: submits the document
    Note over P: FIRST, the ledger. Pass 2+ opens with the Prior findings<br/>disposition table - each member dispositions ITS OWN prior findings<br/>and watchlist items in voice, resolved / partial / unaddressed /<br/>overruled-standing, crediting what was fixed, before anything new.<br/>Pass 1 starts from the consultation watchlist instead - each member<br/>checks its own items were addressed in the draft or flagged.
    Note over P: THEN the chain. Seat 1 June (Customer) reads the doc, writes findings.<br/>Seat 2 Marcus (Competitor) reads doc + seat 1's findings.<br/>Seat 3 Priya (Regulator), seat 4 Marge (CFO), seat 5 Sterling<br/>(Skeptical Investor), seat 6 Dee (Operator's Advocate), always last -<br/>each seat reads the doc plus the accumulated pile and passes it<br/>forward. No seat invokes another. No loops among seats.
    P->>S: the accumulated findings
    S->>R: deduped and merged findings
    Note over R: the ordered checks run over the merged set.<br/>The checks stay the spine - one verdict, never a vote.
    R-->>A: REVISE - the Board sent it back, the planner revises and resubmits
    R-->>A: APPROVED - the Board approved it, the document proceeds
    R-->>M: ESCALATE - the Board escalated, the mentor triages
    Note over A,M: the whole review is ONE critic pass.<br/>cycle_cap (default 6) bounds the passes, so the worst case is<br/>cycle_cap board reviews on one document, then a human. No separate Board limit.
```

## 16. A concern's life

One concern, followed from the first question to its final rest: nothing a board member
raises can be lost. It is answered in the draft, resolved in review, or overruled by a
human WITH a revisit trigger - and every trigger is heard at a closeout docket, where the
overrule is re-affirmed (new trigger) or conceded (the concern reopens into the next
phase's planning). Doctrine: `references/critic-ruleset.md`, "The Board";
ledger-closeout, "The overrule docket".

```mermaid
flowchart TD
    Q[consultation question<br/>a board member asks, the humans answer freestyle] --> W[watchlist item<br/>2 to 4 per member, signed by name:<br/>what I will push on when I see the plan]
    W --> D{addressed in the draft?}
    D -- yes, in the plan --> OK1[carried in the draft's header as addressed]
    D -- no, with a stated reason --> FL[flagged in the header: why not]
    D -- neither --> F
    OK1 --> P1[board review pass 1<br/>the member checks its own items first]
    FL --> P1
    P1 -- the answer holds --> RES[resolved]
    P1 -- the answer does not hold --> F[pass 1 finding, in voice, signed]
    F --> LOOP{revisions and later passes<br/>ledger: resolved, partial, unaddressed}
    LOOP -- fixed --> RES
    LOOP -- human overrules<br/>mentor or investor tier, logged --> OV[overruled-standing<br/>ALWAYS with a revisit trigger:<br/>next closeout, a date, or a metric]
    OV -- trigger arrives --> DK[overrule docket at closeout<br/>the member re-raises once, with new evidence]
    DK -- re-affirmed --> OV2[stands, with a NEW trigger, logged]
    OV2 -- next trigger arrives --> DK
    DK -- conceded --> RE[finding reopens into the<br/>next phase's planning]
    RES --> END([at rest, on the record])
    RE --> END
    style OV fill:#fde68a,stroke:#b45309
    style DK fill:#bfdbfe,stroke:#1d4ed8
```
