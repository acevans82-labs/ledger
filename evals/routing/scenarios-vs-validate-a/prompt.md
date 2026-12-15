---
name: scenarios-vs-validate-a
tags: [routing, scenarios, nearmiss]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Stress the model with base, up and down cases.
