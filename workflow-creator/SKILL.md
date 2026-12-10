---
name: workflow-creator
description: Create or refine agent skills with clear ownership, scoped authority, adaptive workflows, and verifiable handoffs. Trigger with /workflow-creator or workflow creator.
---

# Workflow Creator

Build concise skills that help capable agents exercise judgment and deliver observable results. Preserve the user's intended outcome and project principles. Use the smallest structure that explains ownership, constraints, and completion; a skill is not a script disguised as prose.

## Authoring principles

- **Separate judgment from enforcement.** Agents choose investigation depth, interpret evidence, resolve disagreement, and decide within their authority. Helpers handle useful repeatable mechanics, calculations, persistence, schema checks, and hard safety controls. Never turn a heuristic, model vote, or successful script exit into final approval.
- **Specify outcomes before procedures.** State the role's responsibility, required inputs, allowed actions, output, and recipient. Prescribe exact sequences only for real dependencies or consequential controls. Label defaults and examples; do not turn one incident's workaround into a universal rule.
- **Match structure to the job.** A simple skill may need a few paragraphs; a delegated workflow may need role sections and handoff contracts. Do not add managers, subagents, phases, or new skills merely to fill a template. Preserve required independent review paths when narrowing a follow-up's subject.
- **Scope authority explicitly.** Distinguish research, file writes, code repair, execution, and publication where relevant. Do not give every role vault access or blanket self-modification rights. Use authorized adapters and the minimum necessary credentials; redact secrets. Skills cannot expand the user's authorization.
- **Make evidence inspectable.** Name the relevant schema, artifact, or observable result. Distinguish instructions from implemented controls, claimed work from tool evidence, structural validation from factual truth, and review completion from execution permission.
- **Keep recovery agent-owned.** Agents diagnose failures, choose bounded retries or alternatives, and explain unresolved gaps. Scripts expose genuine diagnostics and enforce resource bounds. Missing critical inputs block dependent actions; optional failures need not halt unrelated work. Failed runs still receive an honest closeout.
- **Keep one source for each detail.** Link to maintained project policy, schemas, configuration, or sibling skills. Avoid copied thresholds, model lists, stale schedules, and duplicate rule sections. Stable contract names and exact output paths are useful when ambiguity would break a handoff; portability does not mean vagueness.
- **Bundle portable context.** Use the [context guide](../docs/context.md) for shared engineering defaults and environment discovery. Identify required sibling resources and runtime capabilities; distinguish bundled context from optional project/account data. Keep machine-specific pointers in an ignored local profile, never hardcode account IDs or assume a personal credentials file exists. A fresh-account walkthrough must cover missing project docs, credentials, adapters, and sparse/standalone installs while preserving configured working defaults.
- **Clarify proportionately.** Inspect available context and use reasonable defaults for reversible details. Ask when missing information changes scope, authority, or a consequential outcome. Do not add a mandatory confirmation gate to every skill. Headless roles report missing inputs to their parent instead of waiting for an unavailable human.

## Create or refine

1. **Inspect the actual workflow.** Read the target skill, relevant project principles, its callers/helpers, and the user's accepted examples. Identify the source skill directory and any catalog entry; do not edit installed cache copies by assumption. For revisions, preserve useful invariants and unrelated work.
2. **Define ownership.** Identify who decides, who executes, who validates, and who receives the result. Reuse an existing skill with explicit role branches when appropriate. A parent must inspect child findings rather than concatenate them or assume delegation succeeded.
3. **Write the smallest contract.** Include only relevant parts of the outline below. Use portable project-relative paths or resolve the configured skill root; never embed personal absolute paths. Prefer one `SKILL.md`; add references or helpers only when they reduce real repetition or improve reliability.
4. **Walk through behavior.** Trace the existing configured environment, a fresh account with no personal files, a failed dependency, and a targeted follow-up if supported. Verify the decision owner, recovery, output, evidence, and handoff. Check missing tools/delegation and load bundled references when distributing only part of the repository. Do not fabricate successful child work.
5. **Validate and finish.** Check frontmatter, referenced resources, available tool interfaces, and contradictions with policy/callers. Use the host's skill validator when available. Test changed executable helpers with focused, isolated cases. Report what was verified and what remains untested; formatting validation is not proof of real-world effectiveness.

## Optional contract outline

Use only sections that improve the task; these headings are not mandatory.

```markdown
---
name: <skill-name>
description: <Capability and when to use it.>
---

# <Role or outcome>

<Purpose and authoritative project references.>

## Ownership and boundaries
<Who makes judgments, allowed actions, protected controls, and relevant exclusions.>

## Inputs and handoffs
<Required context, relevant scope, recipient, schema, output location, persistence owner.>

## Approach
<Outcome-oriented guidance; exact ordering only where necessary.>

## Recovery and completion
<Observable success/failure, bounded alternatives, retained evidence, and final decision owner.>

Report back concisely to the user, honoring any established user communication preferences or output format.
```

For delegated work, pass role/parent, scope or mode, identifiers needed to isolate artifacts, the applicable skill contract, output/schema, and completion expectations. Include time/as-of context when freshness matters. Give related follow-ups distinct artifacts linked to the initial work. Do not force this metadata onto simple standalone tasks.

## Review and cleanup checklist

- Can the agent exercise useful judgment without overriding protected controls?
- Does every necessary handoff name a responsible owner and a reviewable result?
- Does focused follow-up narrow the question while preserving required reviewers?
- Are successful, incomplete, unavailable, and rejected outcomes distinguishable?
- Are failures visible without exposing secrets or inventing evidence?
- Is each hard rule justified by a real dependency, user requirement, or safety boundary?
- Can duplicated instructions, stale values, unnecessary phases, or generic advice be removed?

Keep frontmatter and catalog descriptions consistent in meaning; do not repeat them verbatim in an opening sentence. Synchronize only the relevant catalog entry, preserving its order and unrelated entries. Do not enforce slash-command delegation when the host uses a different skill mechanism.

Use "Report back concisely to the user." as the default closing instruction. Preserve established user preferences for response format, detail, recipient, or whether a response is needed, and adapt the closing instruction to that contract. Do not overwrite a meaningful output requirement with boilerplate, force a separate output section, or add a user-facing response when the agreed recipient is a parent workflow. Use a communication skill only when applicable; do not mandate one for every response. Leave `humanize/SKILL.md` unchanged unless explicitly requested.

Cleanup is limited to obsolete material owned by this change. Do not automatically rewrite sibling skills, prune unrelated files, stage the whole repository, or publish changes. Commit, push, and external messages require existing task authorization; skill authoring alone does not grant it.

Report back concisely to the user, honoring any established user communication preferences or output format.
