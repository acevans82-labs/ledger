---
name: council-vs-critic-b
tags: [routing, critic, nearmiss]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Run the board review on epic 1.2.
