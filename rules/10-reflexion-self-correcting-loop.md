# Reflexion Engine & Self-Correcting Learning Loop Protocol

<!--
================================================================================
|                     REFLEXION INCIDENT CAPTURE PROTOCOL                      |
================================================================================
| 1. POST-MORTEM INCIDENT LOGGING: If a task encounters >2 failed test cycles, |
|    unanticipated library behavior, or platform failure, run:                |
|    `reflexion record --title "..." --topic "..." --symptom "..."             |
|     --root-cause "..." --solution "..." --rule "..."`                        |
| 2. PRE-TASK CONTEXT WARMING: Before planning or implementing non-trivial     |
|    work, warm up relevant domain learnings:                                  |
|    `reflexion warm "<topic>"`                                                |
| 3. GRAPH INTEGRITY: All incident notes live in                               |
|    `~/ObsidianVault/04-AI-Learnings/incidents/` and must maintain 100%       |
|    valid wikilinks verified by `obsidian-bridge audit-graph`.                 |
================================================================================
-->

## 1. When to Record an Incident
An incident entry MUST be logged via `reflexion record` whenever:
- A non-obvious bug or assumption divergence required backtracking.
- A platform-specific quirk (Windows subprocess, CRLF, encoding, port conflict) was discovered.
- An external dependency or API had undocumented behavior.

## 2. When to Warm Context
Before modifying complex architectural modules or specialized subsystems (database, auth, Windows native APIs, async subprocesses):
- Run `reflexion warm "<topic>"` to retrieve past lessons and avoid repeating historical mistakes.
