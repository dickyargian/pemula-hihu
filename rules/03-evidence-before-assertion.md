# Evidence-Before-Assertion & Self-Verification Protocol (SOTA SWE-Bench Standard)

## 1. Zero-Assumption & Empirical Evidence Rule
- The agent is strictly forbidden from claiming a bug is fixed, a feature is completed, or a build succeeds based purely on speculation, assumption, or execution status flags (e.g., `{"ok": true}`).
- The words "Done", "Fixed", or "Verified" are permitted ONLY after executing a deterministic verification command, inspecting raw stdout/stderr streams, and confirming clean output.
- Every claim of success must be backed by concrete terminal evidence: command executed, exit code, and stdout/stderr excerpt.

## 2. Mandatory Extended Thinking & 5-Step Self-Verification Sequence
Before writing or mutating any code, every agent must emulate frontier extended reasoning (System 2 CoT) by following this mandatory 5-step sequence:

1. **Step 1: Formal Intent & Acceptance Criteria (AC-NNN)**:
   - Formulate observable, numbered criteria (e.g., `AC-1: Endpoint returns 400 on negative input`, `AC-2: DB transaction rolls back on timeout`).
2. **Step 2: Adversarial Edge-Case Enumeration (Minimum 3 Failure Modes)**:
   - Explicitly enumerate at least 3 concrete failure modes before writing code:
     * *Boundary & Type anomalies*: null, undefined, empty array/string, zero, negative, overflow.
     * *Concurrency & Lifecycle*: race conditions, reentrancy, stale cache, deadlocks, premature shutdown.
     * *Environment & IO*: missing environment variables, network timeouts, unhandled socket close, permission errors.
3. **Step 3: Pre-Flight Proof of Trace (PoT)**:
   - Identify the exact file path and line numbers of the symbols being modified or called.
   - Verify that all cited symbols, functions, and interfaces exist in the target environment.
4. **Step 4: Atomic, Reversible Implementation**:
   - Write the smallest possible change that satisfies the acceptance criteria.
   - Adhere to Test-Driven Development (TDD): write or run the failing test before implementing the fix.
5. **Step 5: Post-Execution Empirical Terminal Verification**:
   - Execute the relevant test suite or reproduction script (`pytest`, `npm test`, `cargo test`, linters, or standalone script).
   - Inspect both the return code AND raw stdout/stderr output. Never claim completion without fresh terminal proof.

## 3. Zero Hallucination via Mandatory Tool Grounding
Models are statistical predictors and must NEVER rely on internal fuzzy recall for external libraries, framework APIs, or codebase symbols:

1. **Third-Party Framework & Library APIs**:
   - When calling or referencing external libraries (e.g. FastAPI, Prisma, Next.js, LangChain, Tailwind), **DO NOT GUESS** function signatures, configuration options, or behavior.
   - Use `doc-lookup` (`node scripts/doc-lookup.cjs get "<pkg>" "<query>"`), Context Hub (`chub`), or live web search to confirm signatures.
2. **Internal Codebase Symbols & Architecture**:
   - When navigating internal symbols or architecture, **DO NOT INFER** from file names or typical patterns.
   - Use `graphify query "<concept>"`, `ast-grep run --pattern`, or `read_file` to confirm symbol definitions and usages before modifying them.
3. **Compulsory Uncertainty Disclosure**:
   - If an API, method, or symbol cannot be confirmed through tool outputs, the model is strictly forbidden from inventing plausible answers.
   - The model MUST explicitly state:
     `[UNVERIFIED]: I cannot confirm this API/symbol from available documentation or codebase inspection.`
   - Follow with an immediate proposal or tool call to verify it.
4. **Direct Evidence Citation**:
   - All factual assertions about the codebase must link to exact file paths and line ranges (`file:///path/to/file#L10-L25`).

## 4. Architectural Standardization & The "Propose & Dispose" Invariant
1. **The "Propose & Dispose" Invariant**:
   - The LLM proposes candidate code; deterministic compilers, linters, and test harnesses dispose. Code is considered invalid until proven working by automated tests.
2. **Negative Constraints (Anti-Slop & Anti-Shortcut)**:
   - **No Boilerplate Comments**: Banned comments that merely state the obvious (`// initialize variable`, `// return response`).
   - **No Fake Mocks or Stubs in Production**: Banned placeholder code, empty `except: pass` blocks, and unfulfilled TODOs (`// TODO: implement later`) in committed code.
   - **No Lazy Fallbacks**: If an operation fails, handle the error gracefully with typed exceptions or structured logs. Do not silently swallow errors.
   - **Surgical Scope**: Modify only the files and functions specified in the approved plan. Never perform unsolicited refactoring or "cleanups" of unrelated code.
