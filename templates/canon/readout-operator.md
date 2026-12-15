# Operator check-in + pipeline readout: {{venture_name}} - week of {{date}}

<!-- Drafted by ledger-readout (or the readout routine) from Notion + CRM + books. The
agent fills ONLY agent-observed lines; every operator line is blank until the operator
answers, then quoted with `answered by:`. Audience: mentor. Logged to the Notion Readouts
database with status drafted -> delivered | missed. Keep it to one screen. -->

- From: {{operator}} -> To: {{mentor}} | Cadence: weekly ({{readout_day}})
- Due: {{date}} | Delivered: {{date | -}} | Status: {{drafted | delivered | missed}}

## Pipeline (agent-observed)

| Metric | Last week | This week | Delta | Source |
|---|---|---|---|---|
| {{K2 signed partners}} | {{n}} | {{n}} | {{+n}} | pipedrive {{query}}, {{timestamp}} |
| {{conversations / deals by stage}} | {{...}} | {{...}} | {{...}} | {{...}} |
| {{K1 placements}} | {{...}} | {{...}} | {{...}} | {{...}} |

<!-- If a connector is off, this table says "not connected - ask the operator" and the
metric moves to the reported section below. -->

## Epics this week (from Notion Epics, filtered to this venture)

| Epic | State | Owner | Time-box left | Note |
|---|---|---|---|---|
| {{N.M title}} | {{in-progress}} | {{name}} | {{n days}} | {{...}} |
| {{N.M title}} | {{waiting-external}} since {{date}} | {{name}} | {{overdue by n}} | waiting on {{party}} |

## Burn this week

- Cash: {{amount}} ({{quickbooks | not connected}}) | Hours: {{n}} ({{operator-reported}})
  x {{rate}} = {{amount}} | Phase budget used: {{%}}

## Operator's lines (operator-reported; quoted verbatim)

- What moved: "{{...}}" - answered by {{name}}
- What is stuck: "{{...}}"
- What I need from you: "{{...}}"
- {{K3}} this week, and how you know: "{{...}}"
- Conversations not in the CRM: "{{...}}"

## Decisions awaiting review (from decision log)

- D-{{nnn}} {{title}} (tier {{...}}), proposed {{date}} - needs {{mentor}}

## Assumptions touched this week

- {{A-nn}}: {{still unconfirmed | confirmed by ... | refuted by ...}}

## Mentor notes (after the check-in)

- {{...}}
