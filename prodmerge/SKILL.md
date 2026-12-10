---
name: prodmerge
description: Promote the validated qa candidate into main through a PR; optionally orchestrate feature-to-QA preparation when explicitly requested. Trigger with /prodmerge or merge prod.
---

# Production promotion

Own release scope, QA acceptance, and the confirmed `qa` to `main` PR merge. Use [mr-creator](../mr-creator/SKILL.md) for request text and [qamerge's shared PR merge controls](../qamerge/SKILL.md#shared-pr-merge-controls) for merge execution and evidence.

## Ownership and boundaries

- Default to `qa` as source and `main` as destination, using the repository's intended remote. Invocation authorizes this promotion subject to QA evidence and repository requirements; ask only when release scope or routing remains ambiguous.
- Feature-to-`qa`-to-`main` orchestration is supported only when explicitly requested. Use [qamerge](../qamerge/SKILL.md) for the first promotion, then assess the resulting full QA candidate before production. Never substitute feature-to-`main`; urgent main-based patches belong to [hotfix](../hotfix/SKILL.md).
- A production promotion includes the whole prospective `qa` to `main` diff, not just the named feature. Unapproved or unvalidated QA contents block promotion; do not silently cherry-pick, reset branches, or bypass QA validation to finish the sequence.
- Keep `qa` and `main` persistent. Do not directly push to them, rewrite their history, or push arbitrary local tags. Version changes, release tags, migrations, and deployment operations require task or repository release-policy authorization beyond merely merging code.

## Inputs and handoffs

- Current source/target revisions, complete release diff, matching open PR if any, repository release requirements, and QA acceptance evidence tied to the candidate. CI success alone is not a QA soak result. If a project requires live validation or a soak interval, establish that it completed for the relevant candidate.

## Approach

1. Fetch remote state and inspect the full prospective production change. If explicitly requested, finish feature-to-QA preparation first. Establish that every included change is intended for this release and that applicable QA evidence still covers the candidate.
2. Reuse the exact open `qa` to `main` PR or create it through mr-creator. Supply the full published diff and validation context, ready status when appropriate, and a merge-commit policy. Resolve conflicts through an authorized work branch and PR into the affected shared branch, preserving history; reassess the candidate after changes.
3. Apply the shared merge controls, including the [single-reviewer handoff](../qamerge/SKILL.md#single-reviewer-handoff), and confirm the server-side merge and resulting `main` revision. Reuse covered QA review evidence as that contract permits; relevant candidate or target changes require renewed assessment and validation.
4. Check whether `qa` contains the released `main` ancestry. If reconciliation is needed, create a separate `main` to `qa` PR via mr-creator and merge through the same controls. Preserve any newer QA work, retain `qa`, and use a merge commit. Skip a redundant reconciliation when already contained.

## Recovery and completion

Use the shared pending-work and recovery controls. Distinguish a blocked production promotion from successful production integration with pending QA reconciliation. A code merge is not proof of deployed web/mobile artifacts or successful database migrations; inspect those only within the authorized release workflow and report their observed status separately.

Report back concisely to the user.
