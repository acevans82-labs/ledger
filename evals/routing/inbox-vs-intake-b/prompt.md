---
name: inbox-vs-intake-b
tags: [routing, intake, nearmiss]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Go through the Drive folder of old business docs and inventory what we have.
