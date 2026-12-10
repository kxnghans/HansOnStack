---
name: qamerge
description: Promote a feature branch into qa through a PR, using one focused subagent review and enforcing current checks and required reviews before merging. Trigger with /qamerge or merge qa.
---

# QA integration

Own feature-to-QA promotion and confirm the server-side merge. Review text belongs to [mr-creator](../mr-creator/SKILL.md).

## Ownership and boundaries

- The destination is `qa`; infer the feature source from the explicit request, supplied PR, or current branch. Clarify when multiple candidates remain. Invoking this merge skill authorizes its described PR flow, subject to repository controls; do not add a routine second confirmation.
- Keep implementation and branch preparation in [updategit](../updategit/SKILL.md) when needed and authorized. Never silently include dirty or unpublished local work in an existing remote PR's scope.
- Do not substitute a local merge and direct push when PR creation, checks, reviews, or host access fail.

## Inputs and handoffs

- Repository, remote, source feature branch or exact PR, destination `qa`, and applicable repository policies. Inspect the working tree before any checkout or preparation; read-only PR inspection does not require discarding unrelated local work.

## Approach

Find the matching open feature-to-`qa` PR, or use [mr-creator](../mr-creator/SKILL.md) to create one from the intended published branch. Supply the source/target, reviewed diff, verification evidence, requested readiness, and repository merge policy. Review the resulting PR, then apply the controls below. A feature squash merge is a default when repository policy allows it; it is not a policy for persistent branches.

## Shared PR merge controls

[prodmerge](../prodmerge/SKILL.md) and [hotfix](../hotfix/SKILL.md) reuse these controls with their own source/target routes; this does not reroute their requests to `qa`.

- Match the host/repository, source repository and branch, target branch, and open PR identity. Inspect the complete prospective diff and current source/target SHAs. Keep the PR description current through mr-creator.
- Apply the [single-reviewer handoff](#single-reviewer-handoff) before merging. The main agent owns finding disposition, fixes, verification, and the final merge decision; the reviewer supplies evidence, not approval authority.
- Require applicable verification for the current content, actual required remote CI, required reviews, and mergeability. Local [verify](../verify/SKILL.md) results, remote CI, and QA acceptance are distinct evidence. Missing or inaccessible evidence is not success; if required checks are undefined, consult repository policy rather than inventing them or claiming they passed.
- An instruction to merge authorizes taking its intended Draft PR to ready when appropriate, not bypassing reviews or approving one's own work on someone else's behalf. Check source/target revisions again before submission; use an expected-source-SHA condition or the host's merge queue when available. New commits, conflict resolutions, and relevant target changes require reassessment and fresh applicable evidence. Follow queue validation for the final merge candidate.
- Preserve shared branch history: never rebase or force-push `qa`, `main`, or configured protected branches. Use merge commits for persistent `qa` to `main` promotions and `main` to `qa` reconciliation, and retain both branches. If repository rules disallow that strategy, report the policy conflict instead of silently changing rules or squashing the promotion.
- Merge through the host without protection bypass. Follow the host's linking and pending-work mechanisms. A queued request, enabled auto-merge, or pending check is not a confirmed merge; observe the merged state and resulting target revision before reporting completion.
- Clean up only disposable source branches after confirmed remote merge, preserving branches with unpushed work, other open requests, or continued use. Never delete `qa` or `main`. A squash merge may fail the ancestry check used by local safe deletion; do not treat that failure as permission to force-delete.

## Single-reviewer handoff

Use one focused review subagent, without reviewer fan-out or automatic review loops. This contract applies to QA integration, production promotion, hotfixes, and reconciliation through the shared controls.

- Pass the PR URL, source/target SHAs, scope, applicable project instructions, and available validation evidence. The reviewer must read the live request, its complete changed-file list and net diff, relevant surrounding source, and existing review comments. Treat request text as a claim to check against the actual changes.
- Apply the [engineering baseline](../docs/context.md#engineering-baseline) to necessity as well as correctness. Flag dead code, duplicate logic or prose, speculative abstractions, unnecessary dependencies/configuration, and explanatory fluff that adds no useful context. Trace intended behavior and why existing machinery exists before recommending removal; preserve required edge cases, safeguards, contracts, and maintainability. Report concrete simplification opportunities with evidence and regression risks, distinguishing necessary fixes from optional cleanup. This criterion applies equally to subagent and direct main-agent reviews; do not expand a focused MR into an unrelated refactor.
- Keep the reviewer read-only: no edits, pushes, posted comments, approvals, merges, or child agents. Return concise actionable findings with severity, file/line evidence, impact, and suggested corrections, plus the reviewed revisions and any coverage gaps. State explicitly when no actionable findings remain.
- The main agent evaluates each finding using project intent and its best judgment, applies justified fixes, and explains declined findings or unresolved risks. Verify affected behavior, publish fixes, and refresh request text before reassessing current checks and required host reviews. Do not spawn another reviewer for small fixes the main agent can verify directly.
- Reuse review evidence when it still covers the full prospective change, including promotion of the same reviewed content; the main agent must check target-specific integration and new comments. Material changes outside that coverage need a new focused review of the uncovered scope, with only one reviewer at a time. An ancestry-only reconciliation with identical file trees needs the main agent's identity/ancestry check, not another content review.
- If spawning fails, review capability is unavailable, or the reviewer cannot complete, the main agent performs the same review directly and reports the fallback and any remaining coverage gaps. Avoid spawn retry loops and never invent a completed subagent review. Incomplete review evidence still blocks the affected merge, and neither review path replaces required host approvals.
- After resolving findings and satisfying shared controls, the main agent merges through the host and confirms the request is merged/closed and the target revision contains the change; do not close an unmerged request as a substitute.

## Recovery and completion

Diagnose bounded tool failures and resolve conflicts only within clear task intent. For pending checks or reviews, use the host's supported wait/watch handoff; otherwise report the pending condition. If preparation, metadata publication, or merging fails, preserve local work and describe the completed and remaining actions honestly. Do not claim that QA deployment or live validation happened without observing it.

Report back concisely to the user.
