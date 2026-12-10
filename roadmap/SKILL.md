---
name: roadmap
description: Distill project context and checklist into a structured, high-fidelity Execution & Context Tracker. Trigger with /roadmap or roadmap.
---

# Execution & Context Tracker

Maintain `docs/checklist.md` as a concise, high-signal operational roadmap that summarizes completed milestones and organizes active and future work without accumulating archival bloat.

## Ownership and boundaries

- **Code-as-Authority:** Mark completion only from verified source and applicable checks. Do not claim local-only/mock work satisfies an outstanding physical-device or live-service requirement; keep that boundary open.
- **Synthesize, Do Not Hoard:** Preserve all open/incomplete task IDs and requirements, but **consolidate completed phases into concise one-bullet rollups** under `## Summary of All Completed Milestones`. Never paste duplicate snapshots of old checklists, multi-page prompt-audit tables, or superseded `[x]` task lists at the bottom of `docs/checklist.md`.
- **Canonical Boundaries:** Keep UI/Settings contracts in `docs/ui-theme.md` and detailed test suites in `docs/testing.md`—link to them from `docs/checklist.md` rather than duplicating specifications inside the tracker.
- **Clear Phase Sequencing:** Use `Phase 0` for prerequisites/refinements, integer numbering (`Phase 1`, `Phase 2`) for major milestones, and decimal increments (`Phase 1.5`) for tactical insertions.

## Inputs and handoffs

Use the [context guide](../docs/context.md) to resolve canonical project docs. Paths below are defaults: reuse existing equivalents and create only missing artifacts needed by this task. Do not require `GEMINI.md` on another host or manufacture an entire documentation suite.

- Active `docs/checklist.md`, `docs/review.md`, and recent git commit history.
- Output file structure:
  1. `# [Project Name]: Execution & Context Tracker`
  2. `## Summary of All Completed Milestones` — concise, deduplicated bullets grouped by milestone/date.
  3. `---`
  4. `## Active Roadmap: To-Do Items` — grouped by `### Phase [Number]: [Name]` containing only open `- [ ]` tasks.
  5. `## Current delivery status` *(optional)* — concise status table mapping each product area to its verified local state and open hardware/service boundary.

## Approach

1. Inspect `docs/checklist.md`, recent commits, and current codebase reality.
2. Collapse newly completed `- [x]` items from the active roadmap into `## Summary of All Completed Milestones`, removing the finished checkboxes from the active to-do list and purging duplicate historical archives or prompt-audit tables. Preserve distinct outcomes and acceptance evidence; keep remaining validation and external dependencies open. Link canonical explanations instead of repeating them in milestone summaries or tasks.
3. Organize remaining open work into sequential phases with clear acceptance boundaries.
4. Verify all relative links in `docs/checklist.md` resolve cleanly.

## Recovery and completion

- If tracking a new project lacking a checklist, generate the initial tracker from repository structure and user goals.

Report back concisely to the user.
