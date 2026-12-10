---
name: hotfix
description: Patch from the current production main branch, verify and merge a hotfix PR into main, then reconcile the production fix into qa. Trigger with /hotfix or hotfix.
---

# Production hotfix

Deliver an urgent production patch independently of unfinished QA work, and carry the released fix back into QA.

## Ownership and boundaries

- Start from freshly fetched production `main` on the intended remote, using a dedicated `hotfix/<topic>` branch. Never base the production patch on `qa` or an unrelated feature branch.
- Invocation with a fix request authorizes implementing that patch, verification, publishing its branch/PR, merging through repository requirements, and separate QA reconciliation. Honor narrower requests such as plan-only or PR-only; a missing patch objective blocks implementation.
- Preserve existing dirty work, staged selections, and unpushed commits before switching context. Use a supported isolated checkout when available or a deliberate safe save; do not reset or silently carry unrelated changes into the patch. If an existing feature contains the fix, transfer only the reviewed patch to the main-based branch.
- [mr-creator](../mr-creator/SKILL.md) owns PR text. Apply [qamerge's shared PR merge controls](../qamerge/SKILL.md#shared-pr-merge-controls) with `hotfix` to `main` for production and the explicit reconciliation route for QA. Never merge `qa` into `main` as part of this hotfix.

## Approach

1. Establish the production defect, intended behavior, repository policy, and current remote `main` revision. Create the hotfix branch from that revision, or reuse an explicitly identified active hotfix only after verifying its base and complete diff.
2. Implement the bounded patch and apply [verify](../verify/SKILL.md). Commit and push only the patch and necessary verification repairs. If more branch preparation is needed, use [updategit](../updategit/SKILL.md) with `main` as the explicit base.
3. Reuse the exact hotfix-to-`main` PR or create it through mr-creator with the published patch diff, observed validation, and ready-for-review intent. Satisfy actual remote CI, required reviews, and current mergeability; merge and confirm the resulting `main` revision. Reassess and revalidate if production moved or conflict resolution changed the patch.
4. After confirmed production merge, inspect how the released fix should enter `qa`. Prefer a separate `main` to `qa` reconciliation PR with a merge commit when its complete diff is intended. If that would bring unintended changes, construct a scoped reconciliation branch and inspect its diff; do not blindly reuse a hotfix branch whose production PR was squash-merged. Reuse an existing reconciliation PR when it matches, and skip if the fix is already present.
5. Verify the reconciliation candidate, create or refresh its PR through mr-creator, and merge when its checks and reviews permit. Preserve newer QA work and follow repository history policy. If conflicts need a work branch, retain the production ancestry rather than rebasing shared branches.

## Recovery and completion

Follow the shared merge controls for failed tools, missing approvals, pending checks, changed revisions, and safe cleanup. Do not undo a successful production patch because QA reconciliation is blocked; distinguish production merge, pending QA work, and observed deployment status. Do not create release tags or operate deployment/database systems without task or repository release-policy authorization.

Report back concisely to the user.
