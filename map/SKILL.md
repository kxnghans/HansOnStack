---
name: map
description: Investigate the codebase, analyze dependencies, and formulate a comprehensive implementation plan. Trigger with /map or map.
---

# Strategic Architecture & Implementation Planning

Conduct read-only investigation of project architecture, contracts, and dependencies to produce a structured, actionable implementation plan before modifying code.

## Ownership and boundaries

- **Read-Only Analysis:** Investigate and formulate plans only. Do not write, modify, or execute application code during this workflow.
- **Codebase-Grounded Reality:** Base all findings on direct inspection of source code, schemas, and configurations rather than assumptions or generic templates.

## Inputs and handoffs

Resolve project instructions and engineering defaults through the [context guide](../docs/context.md). Missing personal/project docs do not prevent source-grounded analysis; distinguish unavailable evidence from findings.

- User goal and relevant repository paths.
- Output: A comprehensive strategic planning document covering the six core architectural dimensions.

## Approach

1. **Objective Framing:** Clarify the core technical and functional requirements.
2. **Context Discovery:** Inspect existing code, dependencies, schemas, and configurations using search and view tools. Identify shared patterns, data contracts, and reusable modules.
3. **Structured Plan Formulation:** Produce a clear markdown blueprint containing:
   - **Goal Understanding:** Functional and technical requirements.
   - **Codebase Reality:** Verified file paths, symbols, and architectural patterns.
   - **Phased Implementation Approach:** Sequential, atomic steps with concrete tasks.
   - **Verification Strategy:** Targeted tests, linters, and runtime validation criteria.
   - **Anticipated Risks & Edge Cases:** Performance bottlenecks, breaking changes, or state hazards.
   - **Recommendations & Open Decisions:** Critical architectural trade-offs to align on before writing code.

## Recovery and completion

- If requirements are ambiguous or critical dependencies are missing, highlight open questions clearly.

Report back concisely to the user.
