---
name: checkpoint
description: Save safe in-progress work to the current feature branch, creating a work branch when on a protected branch, without rebasing or creating a PR. Trigger with /checkpoint or checkpoint.
---

# Checkpoint

Preserve the current work with a safe commit and remote backup. Keep this a lightweight save operation.

## Ownership and boundaries

- Stay on the current feature branch. On `qa`, `main`, another repository-protected branch, or detached HEAD, create a descriptive work branch from the current HEAD before committing; preserve existing edits and staged selections. Branching from `main` here does not authorize a production hotfix or choose a PR target.
- Inspect status, diffs, tracking configuration, and repository policy. Stage only task-relevant changes; exclude credentials and generated noise. Use narrow, justified ignore patterns without hiding source files or removing tracked secrets as an incidental cleanup.
- Do not rebase, merge, run a verification workflow, create a PR, or refresh PR metadata. Normal repository hooks still apply. Pushing the existing source branch automatically updates its open PR's commits.

## Inputs and handoffs

- Current repository, branch, working tree, staged changes, and intended remote. Resolve a missing upstream from repository context; clarify only when the push destination is consequentially ambiguous.

## Approach

Inspect and select safe work, create a branch if needed, and review the staged diff before a concise WIP commit. Push to the matching remote feature branch, setting its upstream when necessary.

A clean working tree can still contain unpublished commits: push them when safe. If nothing needs saving or publishing, report that state without an empty commit or unnecessary branch. Confirm the remote branch contains the saved commit before claiming a remote backup.

## Recovery and completion

Diagnose hook or push failures with bounded retries. Do not bypass hooks, rewrite remote history, discard work, or turn a rejected push into a synchronization task. If the local commit succeeded but the push failed, distinguish the local save from the missing remote backup and hand synchronization to [updategit](../updategit/SKILL.md).

Report back concisely to the user.
