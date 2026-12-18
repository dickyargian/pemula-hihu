# Rule 11: Universal Reference-First Grounded Synthesis (Anti-Slop Protocol)

<!--
================================================================================
|             UNIVERSAL REFERENCE-FIRST GROUNDING DIRECTIVE                    |
================================================================================
| 1. ZERO SLOP VIA MANDATORY REAL-WORLD GROUNDING: Never generate code, slides, |
|    or architecture from ungrounded statistical memory.                       |
| 2. PRE-FLIGHT DISCOVERY: Always execute `ref-radar auto "<task>"` during      |
|    PRAR Phase 1 (Perceive) to retrieve verified benchmarks.                  |
| 3. COMPULSORY 2-BENCHMARK QUOTA: Every non-trivial design or plan must cite  |
|    at least two (2) real human-created references or official doc IDs.       |
| 4. REFERENCE DOSSIER GATING: Production modifications require an approved    |
|    Reference Dossier (`docs/references/<slug>-references.md`) or an explicit  |
|    '## Real-World Reference Benchmarks' section in the design artifact.      |
================================================================================
-->

## 1. Domain-Specific Ground Truth Sources

Before designing or implementing, anchor decisions to verified gold standards:

* **Presentations & Pitch Decks (`deck`)**:
  - Sourced from Y Combinator Top 100 Seed Decks (`references-vault/decks/yc-seed-standard.md`), Sequoia Capital Framework, or McKinsey Analytical Decks.
  - Enforce `canva-editable-deck` and `anti-slop-presentation`: warm alabaster canvas, zero-colon typography, 1:1 visual-semantic mapping.
* **Web, Frontend & UI/UX (`design`)**:
  - Sourced from curated `DESIGN.md` files (`references-vault/design/brands/` e.g. Shadcn UI, Linear, Stripe, Apple, Vercel), official **Shadcn UI component standards (`ui.shadcn.com` via `npx shadcn@latest` / Radix primitives)**, and `@21st-dev/cli` (`21st search <query>`).
  - Ban unstyled default Tailwind purple/cyan glow gradients, unstyled Inter, and 3-card generic layouts.
  - Enforce copy-paste accessible component architecture, headless primitives, and semantic CSS variables (`hsl(var(--primary))`).
* **Backend, APIs & Microservices (`backend`)**:
  - Sourced from Context Hub (`chub search <lib>`, `chub get <id>`) for version-locked official SDK docs.
  - Sourced from top-starred GitHub repositories (`gh search code "stars:>1000"`).
  - Enforce Stripe Idempotency Key patterns, Netflix Circuit Breaker resilience, and Clean Architecture / DDD.
* **DevOps, Docker & Cloud-Native (`devops`)**:
  - Sourced from 12-Factor App and Google Distroless multi-stage build standards.
* **AI, ML & Scientific Reasoning (`ai`, `academic`)**:
  - Sourced from arXiv via `paper-search`, OpenAlex, and Kaggle Grandmaster benchmarks.

## 2. Pre-Flight Verification Sequence

Whenever entering PRAR Phase 1 (Perceive):
1. **Query Reference Radar**: Execute `ref-radar auto "<task description>"`.
2. **Review Retrieved Benchmarks**: Inspect matching `DESIGN.md` or official docs (`chub get <id>`).
3. **Embed Citations**: Record the references into the design artifact (`## Real-World Reference Benchmarks`) or generate a companion dossier (`ref-radar dossier "<task>"`).
4. **Hard Gate Clearance**: The Hard Design Gate (`hooks/design_gate.py`) verifies the presence of these citations before permitting product code edits.
