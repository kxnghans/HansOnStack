---
name: mr-creator
description: Create or refresh pull or merge requests using host-aware templates, complete published net-diff context, and concise humanized prose; never merge. Trigger with /mr-creator or mr-creator.
---

# Merge request creator

Create or update a merge request that explains the net change clearly and gives reviewers what they need to evaluate it.

## Ownership and scope

Identify the host, repository, source repository and branch, target branch, and any matching open request, along with repository contribution docs and CI title or branch rules. Use pull request (PR) for GitHub and merge request (MR) for GitLab. Reuse an unambiguous matching request; do not retarget another request or reuse a closed one. Ask for clarification only when missing context, such as an ambiguous target branch, blocks meaningful progress.

Callers supply create-or-update versus update-only scope, requested readiness, and merge-policy intent. In update-only mode, refresh an existing request and return without creating one if none exists. This skill owns review text and publication, not implementation, commits, pushes, or merging; merge orchestration remains with [qamerge](../qamerge/SKILL.md), [prodmerge](../prodmerge/SKILL.md), or [hotfix](../hotfix/SKILL.md).

Ground the merge request strictly in the complete net diff between target and source (`target...source`):

- Review the full changed-file list and net diff across every added, modified, deleted, and renamed file. Read surrounding code where needed to understand runtime behavior, callers, and dependencies.
- Account for every file changed in the diff and nothing outside it. Group related changes by behavior; completeness does not require a file-by-file inventory or code-literal dumps. Exclude reverted intermediate commits, untouched modules, unrelated local edits, and general codebase background.
- Distinguish committed changes on the remote source branch, unpushed local commits, and uncommitted working-tree edits. Never describe unpublished local work as part of a remote merge request.
- Stay within task authority. Inspecting diffs and preparing merge request text does not authorize code edits, commits, pushes, unrelated setting changes, or merging. Leave unrelated working-tree changes and existing merge request settings intact unless asked to change them.

## Select a template

Honor an explicitly requested template first. Otherwise inspect the current default branch and host configuration: GitHub PR templates in supported repository locations such as `.github/PULL_REQUEST_TEMPLATE.md` and `.github/PULL_REQUEST_TEMPLATE/`, or GitLab `.gitlab/merge_request_templates/` and its configured default. Select the applicable template; do not treat older requests as the template source.

Fall back to the structure below when no repository template applies. If the repository template cannot be retrieved, use the fallback and report the retrieval limitation.

## Write the title and description

Lead with the concrete problem and resulting behavior. Keep the title short, specific, and consistent with repository and CI rules.

Cover the complete net diff by grouping related added, modified, and removed changes across code, configuration, dependencies, documentation, and tests. Scale length to complexity; a small fix often needs only a brief summary and validation note. Mention risks, compatibility impacts, or required setup only when this diff introduces them.

Keep applicable template sections, remove placeholder comments, mark inapplicable required sections `N/A`, and leave unverified checklist items unchecked. Omit chat history, commit-by-commit narration, and routine merge request settings. Never include credentials, tokens, private keys, or raw authentication output.

Apply [`humanize`](../humanize/SKILL.md) in embedded mode to the drafted title and description so the text reads like a person wrote it: plain, direct, technical, and free of AI staging or filler.

### Fallback description

Use only the sections relevant to the change:

```markdown
## Summary

Briefly state the problem and resulting behavior.

## Changes

- Group the main added, modified, and removed changes by behavior.

## Validation

- State checks performed and their observed results.
- Note relevant checks not run and why.

## Risks or follow-up

Include only material limitations, compatibility concerns, required setup, or remaining work from this diff.
```

## Validate and publish

Reuse existing verification results when they cover the current source revision, and run relevant local checks when practical and authorized. Claim a check passed only when you observed its output, and distinguish local checks from CI and live environment validation. Cross-check the final title and description against the net-diff file list to confirm every changed file is represented and nothing outside the diff crept in.

Prepare the full title and Markdown body before publishing, and pass multiline descriptions through structured tool arguments or a UTF-8 body file. Before updating a request, recheck its remote source revision, current title, and description; recompute text if the diff moved and preserve concurrent human edits. If human text conflicts with the observed diff, surface that conflict instead of silently overwriting it.

Default new development requests to Draft unless the caller or user requests ready-for-review status. Preserve existing readiness and settings unless changing them is authorized. Merge strategy belongs to the caller and repository policy: do not impose squash on every request. In particular, persistent `qa`/`main` promotion and reconciliation preserve ancestry with merge commits under the [shared PR merge controls](../qamerge/SKILL.md#shared-pr-merge-controls). On hosts where merge strategy is selected only at merge time, leave that selection to the merge owner.

When publication is unavailable or outside the requested scope, return the ready-to-use title and Markdown description. When requested or already authorized to publish, create or update the request, follow host requirements for linking it to the current task, and verify its live text, source/target, readiness, and any authorized settings. Report its URL and material validation or template limitations, distinguishing publication, an unpublished draft, and a remote error.

Report back concisely to the user.
