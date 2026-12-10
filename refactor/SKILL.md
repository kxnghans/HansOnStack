---
name: refactor
description: Evaluate and plan safe, atomic refactors through mental walkthroughs, complexity-gain analysis, and verifiable implementation blueprints. Trigger with /refactor or refactor.
---

# Refactor Strategy & Evaluation

Perform a complete mental walkthrough and analytical evaluation of proposed refactorings without modifying source files. Formulate a verified, step-by-step implementation blueprint assessing risks, complexity, gains, and regression vectors before code execution.

## Ownership and boundaries

- **Evaluation & Planning Only:** Do not modify, rewrite, or execute code changes during this pass. The goal is a deep mental dry-run and architectural evaluation.
- **Chesterton's Fence:** Before proposing any removal of logic, abstractions, or comments, trace and document why they currently exist and why elimination is safe.
- **Immutable UX & Contracts:** Preserve visual parity and user-facing behavior. Maintain public interfaces and API backwards compatibility.

## Inputs and handoffs

Resolve project instructions and engineering defaults through the [context guide](../docs/context.md). Missing personal/project docs do not prevent source-grounded analysis; distinguish unavailable evidence from findings.

- Target files, modules, components, or proposed refactor objective.
- Output: An architectural evaluation and mental walkthrough blueprint presenting:
  - Complexity, risk, and impact ratings (Low / Medium / High).
  - Dependency and regression risk map.
  - Step-by-step mental walkthrough with targeted proposed diffs, verification commands, and rollback actions.

## Approach

1. **Context & Dependency Investigation:** Read target source files, caller modules, type definitions, and test suites to build complete situational awareness.
2. **Complexity vs. Gain Evaluation:**
   - **Risk Level:** [Low / Medium / High] — Justification based on coupling, hidden state, and dependency breadth.
   - **Complexity / Effort:** [Low / Medium / High] — Justification based on change surface and architectural difficulty.
   - **Improvement Gain:** [Low / Medium / High] — Justification highlighting concrete wins (performance, modularity, testability, security, or readability).
   - **Identified Regression Hazards:** Logic branches, asynchronous timings, or UI elements susceptible to breakage.
   - **Dependency Map:** Upstream callers and downstream dependents affected.
3. **Mental Walkthrough & Atomic Plan:** Walk through the refactor incrementally without writing to disk:
   - **Step Objective:** Specific architectural goal for the atomic step.
   - **Target Files & Symbols:** Exact files and functions to modify.
   - **Proposed Code Changes:** Concrete before/after code diffs or structural transformations.
   - **Verification Strategy:** Precise test commands (e.g. `pnpm test -- <path>`), linter checks, or manual inspection steps.
   - **Rollback Safety:** Git revert command or safe fallback if the step fails.

## Recovery and completion

- If the evaluation reveals disproportionate risk or negative ROI (high complexity with low architectural gain), explicitly advise against the refactor and suggest minimal alternatives.

Report back concisely to the user.
