---
name: go-on
description: Execute tasks autonomously, continuously update execution checklists, and verify codebase stability. Trigger with /go-on or go-on.
---

# Active Execution & Checklist Delivery

Drive implementation forward autonomously, translating planned tasks into working code while maintaining synchronized progress tracking and verifying stability.

## Ownership and boundaries

- Execute tasks sequentially within authorized project scope.
- Maintain the project's canonical execution tracker (`docs/checklist.md` by default) as the single source of truth for execution state.
- Consider the user's established engineering preferences and the [bundled engineering baseline](../docs/context.md#engineering-baseline) throughout implementation and repairs. Read applicable project instructions and canonical docs when present; when absent, the bundled baseline still supplies our coding standards. Preserve working behavior and use the smallest change appropriate to the task.

## Inputs and handoffs

- Resolve project context using the [context guide](../docs/context.md) before editing. Read the canonical tracker; if missing or empty for the current goal, apply [roadmap](../roadmap/SKILL.md) before executing. Use the resolved tracker wherever this skill refers to `docs/checklist.md`.
- Mark checklist items completed as each milestone is verified. Do not defer updates to the end of the session.

## Approach

1. **Context & Checklist Alignment:** Inspect `docs/checklist.md` to identify the next actionable pending item.
2. **Implementation:** Apply surgical, modular edits using appropriate file editing tools. Keep changes focused and deliberate.
3. **Verification:** Apply [verify](../verify/SKILL.md) for lint, type checks, tests, and builds before advancing to subsequent tasks. Use the project's configured checks and read its lint guidance first. Report unavailable or inapplicable checks explicitly; do not claim they passed or add tooling merely to satisfy a stage.
4. **Progress Synchronization:** Immediately mark each verified milestone complete in `docs/checklist.md`, following roadmap's tracker format. Keep unfinished validation or external dependencies open; do not defer progress updates to the end of the session.

## Recovery and completion

- When unexpected errors or test failures arise, diagnose root cause and apply targeted corrections.
- If a blocking dependency requires operator clarification, state the blocker concisely with context.

Report back concisely to the user.
