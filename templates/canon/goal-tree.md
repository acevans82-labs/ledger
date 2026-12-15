# Goal tree ({{venture}})

Goals by horizon, branch goals owned by a seat, bets, projects, milestones and the
dependencies between them. Doctrine: the plugin's `references/structure.md`. Mirrored to
the Goals and Milestones databases; Notion holds live forecasts, this file holds the
locked plan as of the last relock.

Last relocked: {{date}} at {{convene}}.

## Goals

| Id | Goal | Horizon | Measure | Owner seat | Parent | DCI override |
|---|---|---|---|---|---|---|
| G-1 | | 1 year | | | (root) | |

## Bets

Every bet is also a row in `docs/canon/assumptions.md` with the same id.

| Id | Claim | Metric | Kill line | Owner seat | Serves |
|---|---|---|---|---|---|
| B-1 | | | | | G-1 |

## Projects

| Id | Project | Serves | Owner seat | Epics | DCI override |
|---|---|---|---|---|---|
| P-1 | | G-1 | | | |

## Milestones

| Id | On | Measure | Proof source | Due | Owner | DCI override |
|---|---|---|---|---|---|---|
| M-1 | P-1 | | | | | |

## Dependencies

Recorded, never inferred. "B needs A".

| Needs | Is needed by | Why | Recorded by |
|---|---|---|---|

## Revision log

| Date | Change | Relocked at |
|---|---|---|
