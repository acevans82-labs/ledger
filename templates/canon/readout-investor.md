# Investor readout: {{venture_name}} - {{month or "Phase N gate"}}

<!-- ONE PAGE. Drafted by ledger-readout / the readout routine; the operator owns and
delivers it with the mentor present. Audience: investor. Four sections, in this order:
burn vs budget, KPIs vs gate metrics, decisions needing the investor, asks. Every number
carries its source; no agent-invented figures. Logged to the Notion Readouts database. -->

- From: {{operator}} -> To: {{investor}}, with {{mentor}} | Cadence: monthly (day
  {{investor_readout_day}}) + every phase gate
- Period: {{start}} to {{end}} | Phase: {{N}} ({{state}}) | Delivered: {{date | -}}

## 1. Burn vs budget

| Line | Phase budget | Spent to date | This period | Remaining | Source |
|---|---|---|---|---|---|
| Cash | {{...}} | {{...}} | {{...}} | {{...}} | {{quickbooks | operator-reported}} |
| Operator time ({{n}} h x {{rate}}) | {{...}} | {{...}} | {{...}} | {{...}} | {{hours_source}} |
| **Total burn** | {{...}} | {{...}} | {{...}} | {{...}} | computed |

Runway: {{n}} months at current burn ({{arithmetic}}). Inputs unconfirmed: {{none | A-nn}}.

## 2. KPIs vs gate metrics

| KPI | Gate target | Now | Last readout | Trend | Source |
|---|---|---|---|---|---|
| {{K1}} | {{...}} | {{value}} | {{value}} | {{up | flat | down}} | agent-observed ({{query}}) |
| {{K2}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |
| {{K3}} | {{...}} | "{{quote}}" | {{...}} | {{...}} | operator-reported by {{name}} |

Kill criteria status: {{none triggered | watch: ... | TRIGGERED: ...}}
Gate forecast: {{on track for {{date}} | at risk: ... | gate decision requested now}}

## 3. Decisions needing the investor (tier escalate)

| Decision | What | Cost | Needed by | Proposed by |
|---|---|---|---|---|
| D-{{nnn}} | {{one line}} | {{amount}} | {{date}} | {{name}} |

## 4. Asks

1. {{the specific ask, amount or action, and by when}}
2. {{...}}

## One-line operator summary (operator's own words)

"{{...}}" - {{operator}}, {{date}}

## Investor response (recorded after delivery)

- {{decision / question / ask accepted}} - {{investor}}, {{date}} -> decision log D-{{nnn}}
