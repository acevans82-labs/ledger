# Economics: {{venture_name}}

<!-- docs/canon/economics.md. From checklist section 5. Unit economics, budget, burn,
runway. The critic treats vagueness here as its own smell; fake precision is a named
smell too - show the arithmetic and the source of every input. Currency and the
operator's rate come from .ledger/config.md. -->

- Status: {{draft | sparred | locked}}
- Currency: {{currency}}

## Unit economics

| Line | Amount per unit | Assumptions under it | Source |
|---|---|---|---|
| Revenue per unit | {{amount}} | {{...}} | {{offer.md | A-nn}} |
| Direct cost per unit | {{amount}} | {{...}} | {{...}} |
| Margin per unit | {{revenue - cost}} | - | computed |
| Payback (first unit returns its cost) | {{date or unit count}} | {{...}} | {{A-nn}} |

## Fixed costs per month

| Item | Amount | Source |
|---|---|---|
| {{rent / mortgage}} | {{...}} | {{...}} |
| {{software}} | {{...}} | {{...}} |
| {{insurance}} | {{...}} | {{...}} |
| Operator time ({{hours/week}} x {{operator_rate}}) | {{...}} | config + A-nn |
| **Total** | {{sum}} | computed |

## Budget per phase

| Phase | Budget | Funded by | What it buys | Status |
|---|---|---|---|---|
| 0 | {{amount}} | {{investor | operator | revenue}} | {{...}} | {{confirmed by {{name}} | A-nn}} |
| 1 | {{amount or "not yet scoped"}} | {{...}} | {{...}} | {{...}} |

## Burn

- Burn = operator hours x operator_rate + cash costs. Hours are `operator-reported`
  unless `hours_source` in config names a connector; cash actuals are `agent-observed`
  when QuickBooks is connected, else `operator-reported`.
- Current monthly burn: {{amount}} ({{source}}, as of {{date}})

## Runway

- Runway = (cash available) / (monthly burn) = {{x}} / {{y}} = {{n}} months
- Inputs confirmed: {{yes | no - which inputs are A-nn}}
- If inputs are unconfirmed, runway is unconfirmed: {{status}}

## Assumptions this doc leans on

- {{A-nn}} - {{claim}}
