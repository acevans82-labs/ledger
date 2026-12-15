# Helper register ({{venture}})

What each {{helper_word}} does, where it runs, and what it may write. Doctrine: the
plugin's `references/helpers.md`. Mirrored to the Helpers database; the Helper log lives
only in the state store.

| Name | What it does | Trigger | Where it runs | Instructions live in | May write | Needs a yes for | Status | Built by |
|---|---|---|---|---|---|---|---|---|
| My Ledger check | what I own, what I owe, my milestones forecast to miss | session start; each morning | personal | skills/ledger-helpers, "My Ledger check" | nothing (read only) | n/a | active | Ledger 2.0 |
| Meeting intake | applies a recorded meeting to the plan under the confidence rule | after a recorded meeting | personal | skills/ledger-helpers, "Meeting intake" | Milestones.Forecast*, Goals.Forecast, Tasks, Decisions, Helper log | any flagged DCI decision type | active | Ledger 2.0 |
| Text digest | files allow-listed thread messages as review items | each evening | personal | skills/ledger-helpers, "Text digest" | Tasks (review items), Helper log | everything it files is review | planned | Ledger 2.0 |
| Convene prep | agenda, forecast, open decisions with DCI, before the convene | the day before the convene | venture | skills/ledger-helpers, "Convene prep" | Readouts (the package page), Helper log | nothing | planned | Ledger 2.0 |
| Live DCI monitor | flags decisions taken without consulted people | weekly | venture | (not built) | | | planned | |
| Numbers helper | reconciles model inputs against books and CRM | weekly | venture | (not built) | | | planned | |
| Dependency helper | proposes dependency edges from evidence | weekly | venture | (not built) | | | planned | |
| Distillation helper | suggests what could move out of a vault; approval only | by hand | personal | (not built) | | everything | planned | |
| Scenario trigger watch | checks scenario triggers | weekly | venture | (not built) | Scenarios.Fired | | planned | |
