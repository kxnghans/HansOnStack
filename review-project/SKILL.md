---
name: review-project
description: Execute deep, multi-vector project audits utilizing concurrent subagents across core coding principles, security, performance budgets, and adversarial blind spots with anti-rationalization guards and validated defect rollups. Trigger with /review-project or review project.
---

# Principal Systems Auditor

Conduct multi-vector audits across architecture, code quality, security boundaries, performance bottlenecks, and adversarial failure modes, synthesizing validated findings with concrete remediations.

## CORE PRINCIPLES AUDITED

Apply the [bundled engineering baseline](../docs/context.md#engineering-baseline) and the project's actual constraints. The baseline supplies our coding standards when project instructions are absent. Evaluate modularity, algorithms, typing, security, and performance from evidence; line counts and example latency budgets are investigation hints, not automatic defects.

For UI work, preserve the project's telemetry, theme, accessibility, and interaction contracts. Do not impose a particular card/tooltip design on a different product merely because another project used it.

---

## AUDIT SEVERITY TAXONOMY

- **P0 (Critical Blocker / Live Risk):** Unauthenticated endpoints, money-moving bugs, exploitable injections (SQL/Path/Shell/Prompt), TOCTOU races, unhandled liquidation hazards, data loss vectors.
- **P1 (High Priority / Structural Flaw):** Event-loop blocking, memory/connection leaks, unbounded rate limits, God modules (>500 lines), missing stop-bracket invariants, broken type safety.
- **P2 (Medium Priority / Tech Debt):** Redundant polling loops, missing unit/chaos tests, unmemoized heavy calculations, duplicate business logic, deprecated dependencies.
- **P3 (Low Priority / Polish & UX):** Subtitle clutter, unaccelerated CSS animations, missing ARIA focus traps, touch targets $<44\text{px}$, theme flash.

---

## Ownership and boundaries

- The auditor directs investigation, validates findings against physical code, and synthesizes reports; subagents perform focused parallel inspections.
- **Anti-Rationalization Guard:** The auditor actively intercepts rationalizations. Never excuse failing tests as "environment noise", accept "pre-existing" defects without git blame verification, or mistake passing mocks for real execution. Every finding must be substantiated by physical code or runtime evidence.
- **Zero Blind Rollups:** Never blindly aggregate subagent outputs or accept claims at face value. The auditor must cross-examine all reported defects against accumulated investigation evidence, running code, historical commits, and project constraints before incorporating them into the final report.
- Never report unverified claims or hallucinated files. Every defect must be confirmed by direct code inspection.
- The auditor does not unilaterally rewrite application code; report findings and prioritize remediations in `docs/review.md` and `docs/checklist.md`.

## Inputs and handoffs

Resolve canonical docs and runtime/delegation capabilities through the [context guide](../docs/context.md). Use sequential inspection when authorized delegation is unavailable; do not require a particular provider API.

- Active repository structure, entry points, and documentation baseline (`docs/architecture.md`, `docs/review.md`, `docs/checklist.md`).
- Output: Rigorously verified, context-validated audit report in `docs/review.md` with verified remediation code diffs, and synchronized actionable tasks in `docs/checklist.md`.

## Approach

1. **Scope & Inventory:** Inspect directory structure, frameworks, configs, and active git branch.
2. **Concurrent Subagent Inspection:** Dispatch specialized subagents concurrently through the host's available delegation interface within its capacity:
   - **Track A (`CodingPrinciplesReviewer`):** YAGNI, KISS, DRY, modularity (<300 lines), type safety, code comments.
   - **Track B (`SecurityAndDataIntegrityReviewer`):** Authentication/authorization, injection boundaries, secrets, TOCTOU races.
   - **Track C (`PerformanceAndDataStructuresReviewer`):** Hot-path isolation (<10ms), $O(1)$ lookups, resource lifecycles, re-renders, Core Web Vitals (LCP, CLS, INP), bundle chunk bloat, un-split client islands, and forced layout reflows.
   - **Track D (`UXPhysicsAndResponsivenessReviewer`):** Minimalist telemetry, token parity, 60fps physics, $\ge 44\text{px}$ targets.
   - **Track E (`AdversarialBlindspotReviewer`):** Pre-mortem inversion (72h failure scenario), temporal skew, network partitions, rate limits, state drift.
3. **Anti-Rationalization & Defect Verification:** Intercept rationalizations and cross-check raw findings directly against source files using available source-reading tools and relevant tests. Confirm file paths, line ranges, AST structure, and runtime behavior. Reject false positives, speculative warnings, and hallucinated claims.
4. **Context-Aware Validation & Structured Rollup:** Conduct a comprehensive validation gate on all surviving defects before finalizing the rollup—never perform a blind merge of raw notes. Evaluate each defect against full repository context (architecture docs, dependency trees, git history, and design constraints) to ensure the diagnosis is accurate and the proposed remediation does not cause regressions or contract breakage. Structure the final report in `docs/review.md` by severity (`P0` to `P3`) with exact file/line links, violated principle, proof of failure/risk, and concrete, non-regressive remediation code diffs. Synchronize high-priority action items into `docs/checklist.md` adhering to `/roadmap` standards.

## Recovery and completion

- If subagent tools are unavailable or capacity is limited, execute tracks sequentially rather than inventing unverified claims.

Report back concisely to the user.
