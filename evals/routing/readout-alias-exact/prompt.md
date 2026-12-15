---
name: readout-alias-exact
tags: [routing, readout, alias]
runs: 2
max_turns: 3
timeout_seconds: 180
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Bash, Write, Edit, NotebookEdit, WebFetch, WebSearch, Agent]
---

Run bdlc-readout for the monthly investor readout.
