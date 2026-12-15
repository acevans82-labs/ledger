# Helper register ({{venture}})

What each {{helper_word}} does, where it runs, and what it may write. Doctrine: the
plugin's `references/helpers.md`. Mirrored to the Helpers database; the Agent log lives
only in the state store.

| Name | What it does | Trigger | Where it runs | Instructions live in | May write | Needs a yes for | Status | Built by |
|---|---|---|---|---|---|---|---|---|
| My Ledger check | what I own, what I owe, my milestones forecast to miss, and my open questions | session start; each morning | personal | skills/ledger-helpers, "My Ledger check" | nothing when run by the hook or a scheduled task (it lists); in a live session, answers and requests its person confirms, as Claude (live sessions) | n/a | planned (active once its person turns it on) | Ledger 2.0 |
| Meeting intake | applies a recorded meeting to the plan under the confidence rule | after a recorded meeting | personal | skills/ledger-helpers, "Meeting intake" | Tasks, Decisions, Agent log; others: Milestones.Forecast, others: Milestones.Forecast confidence, others: Milestones.Forecast evidence, others: Milestones.Forecast by | any flagged DCI decision type | planned (active once turned on) | Ledger 2.0 |
| Text digest | files allow-listed thread messages as review items | each evening | personal | skills/ledger-helpers, "Text digest" | Tasks (review items), Agent log | everything it files is review | planned | Ledger 2.0 |
| Convene prep | agenda, forecast, open decisions with DCI, before the convene | the day before the convene | venture | skills/ledger-helpers, "Convene prep" | Readouts (the package page), Agent log; others: Tasks.Points to | nothing | planned | Ledger 2.0 |
| Claude (live sessions) | every skill run in a session by a person; logs each write with Person = that person | any session | personal | the skill that ran | whatever DCI lets that person decide; logged | what DCI flags | active | Ledger 2.0 |
| Watchdog | the forecast ladder on milestones (step 6b of the account watchdog) | every watchdog run | venture | templates/routines/routine-watchdog.md | Tasks (escalation gate rows, Source watchdog), Agent log; others: Milestones.Ladder rung, others: Milestones.Ladder since | nothing | active | Ledger 2.0 |

Multi-operator ventures only (the backlog, all planned; a solo venture has none of these rows):

| Name | What it does | Trigger | Where it runs | Instructions live in | May write | Needs a yes for | Status | Built by |
|---|---|---|---|---|---|---|---|---|
| Live DCI monitor | flags decisions taken without consulted people | weekly | venture | (not built) | | | planned | |
| Numbers helper | reconciles model inputs against books and CRM | weekly | venture | (not built) | | | planned | |
| Dependency helper | proposes dependency edges from evidence | weekly | venture | (not built) | | | planned | |
| Distillation helper | suggests what could move out of a vault; approval only | by hand | personal | (not built) | | everything | planned | |
| Scenario trigger watch | checks scenario triggers | weekly | venture | (not built) | Scenarios.Fired | | planned | |
