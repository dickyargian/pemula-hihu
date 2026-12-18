# Rule 12: Adversarial Skeptic Audit & Pre-Completion Review (System 2 CoT)

<!--
================================================================================
|             ADVERSARIAL SKEPTIC PRE-COMPLETION PROTOCOL                     |
================================================================================
| 1. EVIDENCE BEFORE ASSERTION: Never claim completion without executing       |
|    verification tools and inspecting raw terminal output.                   |
| 2. SKEPTIC CRITIQUE MANDATE: Before delivering any deliverable, perform an   |
|    internal adversarial review across the 5 Core Quality Axes.              |
| 3. REFLEXION BACKTRACKING: If any quality axis scores below 8/10, immediately|
|    trigger self-correction before reporting to the user.                     |
| 4. AUTOMATED TOOL GATES: Run Vale (prose), Semgrep (security), and Ruff      |
|    (clean code) mechanically before completion.                              |
================================================================================
-->

## 1. The 5-Point Skeptic Scorecard

Before marking any task "Done", evaluate the deliverable against this rubric:

```text
==============================================================================
   ⚖️ Adversarial Skeptic Audit Scorecard
==============================================================================
  1. Aesthetic & Taste Index   [ >= 8/10 ] : Authentic human craft, zero generic AI clichés.
  2. Grounding & Benchmarks    [ >= 8/10 ] : 2+ real human systems/docs cited via ref-radar/chub.
  3. Resilience & Edge Cases   [ >= 8/10 ] : Null, boundary, timeout, and concurrency handled.
  4. Security & Static Analysis [ >= 8/10 ] : Clean Semgrep, Trufflehog, and typed exceptions.
  5. Prose & Slop Index        [ >= 8/10 ] : Clean Vale linter (zero AI buzzwords/clichés).
==============================================================================
```

## 2. Automated Tool Gate Execution

1. **For Prose & Documentation (Markdown, Specs, PRDs)**:
   - Run `vale <file>` to verify adherence to Google Developer Documentation Style.
   - Ban words: *"delve"*, *"seamless"*, *"tapestry"*, *"game-changer"*, *"in conclusion"*, *"testament"*.
2. **For Code, Backend & APIs**:
   - Run `semgrep --config auto <dir>` to verify OWASP and CWE security posture.
   - Run `ruff check <dir>` and `typos` to verify syntax and comment hygiene.
3. **For Frontend & UI**:
   - Verify alignment with `DESIGN.md` or component registry (`21st`).
   - Check WCAG contrast ratio (>= 4.5:1) and zero-colon typography.
