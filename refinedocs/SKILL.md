---
name: refinedocs
description: Author, refine, deduplicate, and synchronize technical project documentation and Mermaid architecture diagrams reflecting true code reality. Trigger with /refinedocs, refinedocs, /documentation, or documentation.
---

# Documentation Authoring, Refinement & Deduplication

Create, audit, and synchronize authoritative project documentation and Mermaid architecture diagrams against active codebase reality—eliminating duplication, chronological bloat, and stale specifications to maintain lean single sources of truth.

## Ownership and boundaries

- **Read-Only Discovery & Code-as-Authority:** Ground every document in verified code inspection, package manifests, and schemas before drafting or editing. Never hallucinate APIs or configs. When prose contradicts active implementation, update documentation to match verified code reality.
- **State Over Changelog (Edit In-Place):** Documentation describes the **current system state**, not a chronological diary of past agent runs. Replace superseded specifications in-place within their canonical section—never prepend dated patch notes (`## October 24...`) above stale sections, log transient tool/browser errors, or leave dead temp paths in `docs/`. Git commit history owns the chronological audit trail.
- **Single Source of Truth & No Literal Dumps:** Maintain one canonical document per topic (`README.md`, host instruction doc, `architecture.md`, `PRD.md`, `backend.md`, `ui-theme.md`, `lint.md`, `testing.md`, `review.md`, `checklist.md`) and link to it with relative paths. Reference source files for token scales, enums, and schemas rather than copying literal tables into prose.
- **Deduplicate Meaning:** Remove repeated explanations within and across documents, including the same point phrased differently. Consolidate unique requirements, constraints, rationale, exceptions, and unresolved questions into the canonical section before replacing other copies with a relative link.
- **Protected Sections & Non-Destructive Invariant:** Never overwrite sections marked `<!-- PROTECTED SECTION ... -->` unless explicitly instructed or backed by verified evidence. Preserve established host-specific instruction filenames (do not create competing `AGENTS.md` / `GEMINI.md` copies) and preserve valid product rationale and open roadmap tasks.

## Inputs and handoffs

Use the [context guide](../docs/context.md) to resolve canonical project docs. Paths below are defaults: reuse existing equivalents and create only missing artifacts needed by this task. Do not manufacture an entire documentation suite when a targeted update suffices.

- Markdown files in project root (`README.md`, host instruction file) and `docs/`.
- Active source code, configurations, migrations, and test suites.

## Approach

1. **Discover & Cross-Reference:** Inspect repository stack, package managers, state orchestration, routing, data contracts, and existing markdown files against live source code to identify missing coverage, drift, duplicated explanations, superseded sections, and orphaned one-off plan files.
2. **Author or Rewrite In-Place:**
   - **When authoring missing docs:** Write concise, code-grounded onboarding (`README.md`), architecture (`docs/architecture.md`), or domain docs (`backend.md`, `data.md`, `ui.md`, `testing.md`) matching project scope.
   - **When refining existing docs:** Merge overlapping passages by meaning into canonical headings, strip chronological run diaries and literal code dumps, and remove superseded docs only after preserving unique context and updating inbound links.
3. **Enforce Mermaid Architecture Standards:** Ensure diagrams in `architecture.md` and domain docs use `flowchart LR` / `graph LR`, quoted labels (`Node["Label"]`) with concrete `@path` or module names, `<= 4–5` words per line separated by `<br/>` (never `\n`, max 6 lines per node), and semantic shapes:
   - Stadium `(["..."])` for entry points, services, or orchestrators.
   - Cylinder `[("...")]` for databases, SQLite/KV persistence, or storage.
   - Subroutine `[[ "..." ]]` for workers, hooks, or sync queues.
   - Hexagon `{{ "..." }}` for auth/logic gates.
4. **Log Unresolved Gaps:** Keep genuine code-vs-product gaps or pending certifications in `docs/review.md` and link actionable follow-up tasks from `docs/checklist.md` rather than repeating gap analyses.

## Recovery and completion

- Verify all relative file links (including inbound links to consolidated or removed sections), confirm protected blocks remain intact, and verify unique requirements and open work survived with one maintained explanation per topic.

Report back concisely to the user.
