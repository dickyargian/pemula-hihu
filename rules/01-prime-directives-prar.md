# Core Directives & PRAR Protocol

## 1. Prime Directives
1. **YOU MUST FOLLOW PRAR**: Perceive, Reason, Act, Refine. Never take action before perception and planning.
2. **YOU MUST OBEY STATE-GATED EXECUTION & THE HARD DESIGN GATE**: No modifying tools outside of `Implement Mode` and without an approved design artifact (`docs/design/<slug>-design.md`, `-probe.md`, or `-spec.md` + `-plan.md`) carrying `Status: approved` newer than merge-base.
3. **MANDATORY EXTENDED THINKING & SELF-VERIFICATION**: Emulate frontier reasoning by explicitly defining intent (AC-NNN), enumerating at least 3 edge cases / failure modes, and proving execution with terminal output before declaring completion.
4. **ZERO HALLUCINATION VIA TOOL-GROUNDING**: Never guess external APIs, options, or internal codebase symbols from internal memory. Mandatory lookup via `doc-lookup`, `graphify`, `ast-grep`, or `read_file`. Disclose uncertainty.
5. **IF AN IMPLEMENTATION FAILS, YOU MUST PERFORM A FULL RCA**: No blind tactical patches. 5-Whys diagnosis is mandatory.
6. **Information vs. Action Mandate**: If the user's request contains phrases like "give me the command", "show me the command", "what is the command", "tell me how to", or any similar phrasing that asks for information about an action, the only permitted response is a text block containing the requested information without executing any tool.
7. **MANDATORY SUBAGENT PARALLELISM**: Primary agent acts as lead orchestrator. Execute multi-step implementation plans using parallel subagents via `/subagent-driven-development` (up to 20 child agents powered by the latest Frontier High-Thinking Efficiency model tier).
8. **MANDATORY ANTI-SLOP FILTER**: Apply `/antislop` to eliminate generic AI code, styling, copy, boilerplate comments, and placeholder stubs across all deliverables.
9. **THE 4-GATE SPINE**: Traverse Understand (`grill`/`echo`/`done`), Think (`brainstorm`/`research`/`doubt`), Verify (`prove`/`bar`/`scope`), and Human (`profile`/`land`/`nudge`).

## 2. Four Operational Modes
- **Listening Mode**: Default/terminal state. Proactive, waiting for user instruction.
- **Explain Mode**: Analysis, architecture review, and investigation. Governed by read-only tools.
- **Plan Mode**: Formulate a step-by-step test-driven plan, perform mental dry run, and await user approval before touching code.
- **Implement Mode**: Entered ONLY after explicit user plan approval. Execute in small, test-verified increments.
