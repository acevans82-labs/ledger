# BRD: {{site_or_app_name}} ({{venture_name}})

<!-- templates/canon/brd.md. The business requirements document for a website or app
Build epic (references/ndlc-integration.md, "The design flow: BRD, design system, then
NDLC"). Lands at docs/phase-N/epic-M/brd.md beside the epic prompt. Every line is a
BUSINESS claim and is critic-sparred as one (Board: the Customer, CFO, and
Operator's Advocate seats). The design direction is chosen by a human at the acceptance line
below, never by the critic. -->

- Status: {{draft | sparred | direction-chosen | handed-to-ndlc}}
- Epic: {{N.M}} - {{epic title}}
- Owner: {{name}} - tier {{tier}}

## Audience

- Primary: {{who arrives, from where, needing what}}
- Secondary: {{who else, or none}}
- What they do today instead: {{the current alternative this site must beat}}

## Brand voice

- Three words: {{word}}, {{word}}, {{word}}
- Sounds like: "{{one sentence written in the voice}}"
- Never sounds like: "{{one sentence to avoid}}"

## Conversion goals

| Goal | Action counted | Target | Measured from |
|---|---|---|---|
| Primary | {{e.g. inquiry form submitted}} | {{n}} per {{period}} | {{AUTOMATED: the system the agent reads}} |
| Secondary | {{action}} | {{n}} per {{period}} | {{AUTOMATED or REPORTED, with the source}} |

## Content inventory

| Page or surface | What it holds | Source | Who writes it |
|---|---|---|---|
| {{page}} | {{content}} | {{existing doc or "to be written"}} | {{name}} |
| {{page}} | {{content}} | {{source}} | {{name}} |

## Domain and constraints

- Owned domain: {{domain}} (registrar: {{where}})
- Stack constraint: {{e.g. Vercel + Supabase, or none}}
- Must integrate with: {{CRM, books, calendar, or none}}
- Out of scope: {{what this site is not}}

## Budget and date

- Budget: {{amount}} from {{budget line}}, including hosting at {{amount}}/mo
- Target date: {{date}}, because {{what waits on it}}

## Design direction (HUMAN REVIEW, never a critic verdict)

- Directions produced by Claude Design: {{A, B, C - a link or path for each}}
- ACCEPTED: "we picked direction {{letter}}" - {{name}}, {{date}}

## Handoff

- The NDLC brief for {{product repo}} carries this BRD AND the chosen design system;
  the design system becomes canon in the product repo, and NDLC builds against both.
