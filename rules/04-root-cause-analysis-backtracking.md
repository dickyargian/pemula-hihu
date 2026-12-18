# Root Cause Analysis (RCA) & Backtracking Protocol

## 1. Failure Response Protocol
When a test, build, or command fails:
1. **Stop Immediately**: Cease arbitrary code edits. Do NOT apply random tactical patches.
2. **Perform Root Cause Analysis (RCA)**:
   - Identify the exact point of divergence between expected and actual behavior.
   - Trace variables and execution paths to the underlying mechanism.
3. **Backtracking**: If an architectural or design assumption is invalidated, explicitly announce backtracking, revert unhelpful changes, and formulate a new plan from first principles.
