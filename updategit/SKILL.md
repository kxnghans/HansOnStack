---
name: updategit
description: Synchronize a feature branch, refine docs and roadmap, verify, commit, and push, refreshing its existing PR through mr-creator without creating a new PR. Trigger with /updategit or update git.
---

# Feature Branch Git Updates

Prepare the current feature branch for sharing and keep its existing review request accurate.

## Ownership and boundaries

- Keep development commits off `qa`, `main`, and other configured protected branches. Create a descriptive work branch from the current HEAD when necessary, preserving existing work; otherwise stay on the current feature branch.
- Inspect status and diffs before selecting changes. Exclude secrets and generated noise, preserve unrelated edits and staged intent, and use narrow ignore patterns only where justified.
- This skill may synchronize, refresh task-related documentation and execution tracking, verify, repair verification failures within the task, commit, push, and refresh a matching open PR. It does not create PRs or merge them.

## Inputs and handoffs

- Repository, remote/upstream, current work branch, and matching open PR if present. Match both repositories, source branch, target branch, and request state; do not reuse a closed or merged request.
- Resolve the intended base from the explicit request and existing PR. Defaults are `qa` for ordinary work and `main` for a production hotfix. Ask only if available evidence conflicts or leaves the base ambiguous.

## Approach

1. Fetch relevant remote state and preserve dirty work before synchronizing. A scoped local save is acceptable; do not blindly stash, reset, or discard unrelated changes.
2. Synchronize with the intended base and reconcile remote feature commits. Rebase a private feature branch when repository policy permits; merge the base into a shared branch or when ownership is uncertain. Never rebase or force-push shared `qa` or `main`. An authorized rewritten feature push must use a lease tied to the inspected remote SHA; a changed remote requires reassessment.
3. Apply [refinedocs](../refinedocs/SKILL.md), then [roadmap](../roadmap/SKILL.md), to the synchronized content before verification and commit. Keep the pass tied to the task's affected behavior and canonical documentation; preserve unrelated edits and open requirements. Refine explanations first, then update execution state from verified evidence so the tracker reflects the resulting documentation. If neither needs edits, continue without manufacturing changes.
4. Apply [verify](../verify/SKILL.md) to the resulting content, reusing relevant evidence only when it still applies. If repairs change documented behavior or completion evidence, refresh the affected docs and roadmap and rerun affected checks. Commit task-owned changes and bounded repairs after reviewing the final staged diff.
5. Push the feature branch and confirm its remote revision. Distinguish local verification from observed remote CI; do not claim CI success based on local commands.
6. If a matching open PR exists, apply [mr-creator](../mr-creator/SKILL.md) in update-only mode to its published net diff. Refresh its title/body while preserving concurrent human edits and unrelated settings. If none exists, finish with the branch pushed and no new PR.

## Recovery and completion

Resolve conflicts only where task intent is clear; ask for decisions that change behavior or scope. Do not publish a failed verification result as ready. A PR metadata failure does not undo a successful push: report the stale description separately, along with any pending or failed CI. Never bypass branch protection to finish.

Report back concisely to the user.
