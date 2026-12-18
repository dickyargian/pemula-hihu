# Auto-Activation: Superpowers & Agent Reach (Ask-First Gate)

## 1. Scope
Applies automatically to **every non-trivial task** requested by the user (coding, debugging, planning, research, automation, configuration, or content/data collection), regardless of whether the user explicitly invokes `/superpowers` or `/agent-reach`.
- **Exemption**: Pure informational Q&A ("what is X", "show me the command") returns a direct answer without running modifying tools.

## 2. Mandatory Ask-First Gate (Before Execution)
Before modifying files, running mutating commands, or executing a multi-step workflow:
1. Clarify ambiguous goals, scope, constraints, and preferred approach with the user first (aligned with `superpowers` -> `brainstorming`).
2. Present a concise execution plan and wait for explicit user confirmation before proceeding.

## 3. Automatic `/superpowers` Activation
- Load and apply `%USERPROFILE%\.gemini\config\skills\superpowers\SKILL.md` (and its sub-skills as relevant):
  - `brainstorming`: Ask clarifying questions and weigh design trade-offs first.
  - `writing-plans`: Produce a concrete step-by-step specification before editing.
  - `subagent-driven-development`: Delegate self-contained work to parallel subagents when beneficial.
  - `test-driven-development`: Follow Red-Green-Refactor for code changes.
  - `systematic-debugging`: Use hypothesis-driven root-cause isolation for bugs.

## 4. Automatic `/agent-reach` Activation
- Because `agent-reach` may be excluded from the `<skills>` prompt under context budget limits, explicitly check and read `%USERPROFILE%\.gemini\config\skills\agent-reach\SKILL.md` at the start of non-trivial tasks whenever external platform content, links, transcripts, comments, social posts, stock quotes, or job listings may be relevant.
- Prefer built-in search/read tools first for public web pages; invoke `agent-reach` whenever built-in tools cannot access full body text, comments, subtitles/transcripts, or platform-specific channels.
- **Hard Red Lines**: Strictly read-only (never post, comment, like, or message); never log in on the user's behalf or ask for passwords/cookies.
