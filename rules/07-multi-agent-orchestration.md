# Multi-Agent Orchestration & Mandatory Subagent Parallelism Standard

## 1. Prime Directive: Mandatory Subagent Orchestration
In Antigravity, using subagents is **MANDATORY** for scalable, clean, and effective engineering. The primary agent operates as a **Lead Orchestrator / System Architect** and MUST NOT perform large, multi-file, or context-polluting implementations in the primary session. Instead, it must decompose plans and dispatch child agents that execute in parallel.

### Example Multi-Agent Workflow:
When tasked with *"refactor this codebase"*, the parent agent decomposes the plan and launches three subagents simultaneously:
1. **Subagent A (Auth Module)**: Refactors JWT verification, sessions, and route guards.
2. **Subagent B (Database Layer)**: Optimizes connection pooling, migrations, and repository queries.
3. **Subagent C (Test Suite)**: Updates unit, integration, and mock tests to match refactored contracts.
All three run concurrently; once completed, the parent receives consolidated results, performs integration verification, and delivers the final synthesis.

---

## 2. Core Architectural Pillars

### 🚀 Parallel Execution (Up to 20 Subagents)
- The orchestrator can launch up to **20 child subagents concurrently** via `invoke_subagent`, each operating in its own isolated conversation and memory space.
- Context isolation prevents context rot, hallucinations, and token saturation in the parent orchestrator.

### 🧠 Dynamic Frontier Model Tiering (Timeless & Future-Proof)
- **Subagents (Parallel Execution & High-Reasoning Arms)**: Child agents default to the **Latest Frontier High-Thinking Efficiency Model Tier** (`Model: 'flash'` or `'inherit'`).
  - *Timeless Principle*: Never bind the system to static model version numbers. When next-generation models release (e.g., Flash Thinking successors and SOTA efficiency tiers), the system dynamically resolves to the latest high-thinking frontier speed-to-intelligence model.
  - *Strategic Advantage*: Flash-tier high-thinking models provide near-zero latency, immense concurrency (up to 20 subagents running simultaneously without token starvation or rate-limit choke), deep chain-of-thought verification, and surgical execution at minimal token burn.
- **Parent Orchestrator (Lead Architect & Cognitive Brain)**: Operates on the **Flagship Frontier Reasoning Model** (`Model: 'pro'` or parent session tier) to govern architecture, resolve cross-agent conflicts, and conduct whole-branch synthesis.
- **Dynamic Compatibility**: Model aliases (`'flash'`, `'pro'`, `'inherit'`) ensure seamless forward compatibility across all current and future model generations.

### 📊 Real-Time Status & CDP Integration
- Live status telemetry is injected into the Agent Manager sidebar via CDP (Chrome DevTools Protocol) and Antigravity Office hooks.
- Tracks subagent task lifecycles, active tools, elapsed duration, and completion tokens in real time.

### 🔒 Chat Locking & Unified Interface
- Subagent conversations are strictly **view-only (chat locked)**.
- Users interact exclusively through the parent orchestrator; subagents report upward to the parent, preventing split-brain user inputs.

### 🔄 Auto-Delivery & Consolidated Synthesis
- When child subagents finish their execution, their deliverables, test evidence, and diffs are **automatically delivered** to the parent session via the reactive messaging bus.
- The parent consolidates the outputs, audits cross-module compatibility, and presents a coherent unified deliverable.

### ♻️ Restart Recovery & State Persistence
- Subagents that were `Running`, `WaitingForAction`, or `Completed` during an IDE reload or extension restart are automatically detected on reboot.
- State machines restore each subagent to its exact lifecycle state without loss of progress or duplicate work.

### ⏹ Granular Cancel Control
- Stop individual subagents via `manage_subagents(Action='kill', ConversationIds=[...])`.
- Kill all active subagents immediately when architectural assumptions fail.
- Support silent termination when subagent findings become obsolete.

### 🔌 MCP Programmatic Integration
- Subagent orchestration is exposed programmatically via Model Context Protocol tools (`invoke_subagent`, `manage_subagents`, `send_message`), allowing autonomous state-machine loops (e.g. `loop`) to schedule agent trees dynamically.

---

## 3. Mandatory Core Skills

Two skills are **MANDATORY** for all Antigravity development sessions:

1. **`/subagent-driven-development`** (`config/skills/subagent-driven-development/SKILL.md`):
   - Fresh subagent dispatched per independent task.
   - Continuous execution: Rulings over stalls (decide ambiguities; never park sessions on trivial questions).
   - Two-stage verification: Task review (spec compliance + code quality) after each task, followed by whole-branch review.

2. **`/antislop`** (`config/skills/antislop/SKILL.md`):
   - Mandatory anti-slop filter applied to all generated UI, frontend design, copywriting, and code comments.
   - Eliminates generic AI defaults, unstyled cards, AI buzzwords, and redundant comment clutter.
