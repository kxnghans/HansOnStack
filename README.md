# HansOnStack

An opinionated, portable collection of AI engineering skills for planning, building, verifying, testing, and shipping software across Codex, Claude Code, Antigravity, and other `SKILL.md`-compatible agent hosts.

## 1. Quick Start

Clone the repository into your agent host's configured skills directory (or symlink/junction individual skills you want mounted):

```bash
git clone https://github.com/kxnghans/HansOnStack.git
```

- **Shared defaults & portability:** See [docs/context.md](docs/context.md) for bundled engineering defaults and environment discovery.
- **Standalone use:** Most skills work standalone if you copy their folder; keep `docs/` alongside the catalog when using the full stack.
- **Local workstation overrides:** Non-secret machine pointers may live in a gitignored `skills-context.local.md`; credentials always stay in your host's protected secret flow or authorized vault.

## 2. Skills Catalog (18 Skills)

### Planning, Execution & Documentation
| Skill | Description | Trigger |
| :--- | :--- | :--- |
| **[`map`](./map/SKILL.md)** | Investigate the codebase, analyze dependencies, and formulate a grounded implementation plan. | `/map` |
| **[`roadmap`](./roadmap/SKILL.md)** | Distill project context and checklists into a structured Execution & Context Tracker. | `/roadmap` |
| **[`go-on`](./go-on/SKILL.md)** | Execute tasks autonomously, continuously update checklists, and verify codebase stability. | `/go-on` |
| **[`refactor`](./refactor/SKILL.md)** | Plan safe, atomic refactors through complexity-gain analysis and verifiable blueprints. | `/refactor` |
| **[`refinedocs`](./refinedocs/SKILL.md)** | Author, refine, deduplicate, and synchronize technical docs and Mermaid architecture diagrams to code reality. | `/refinedocs` or `/documentation` |

### Runtime, Testing & Quality
| Skill | Description | Trigger |
| :--- | :--- | :--- |
| **[`devserver`](./devserver/SKILL.md)** | Launch and manage background dev servers with dynamic port selection, log streaming, and grouped endpoint tables. | `/devserver` |
| **[`verify`](./verify/SKILL.md)** | Iteratively run linting, type-checking, tests, builds, and Expo native prebuild checks until clean. | `/verify` or `/prebuild` |
| **[`review-project`](./review-project/SKILL.md)** | Run deep, multi-vector project audits with concurrent subagents across coding principles, security, performance, and blind spots. | `/review-project` |
| **[`visualbrowser`](./visualbrowser/SKILL.md)** | Inspect web pages, workflows, and responsive layouts via the native host browser or [`kxnghans/HansOnHub`](https://github.com/kxnghans/HansOnHub) per user preference. | `/visualbrowser` |
| **[`sim-test`](./sim-test/SKILL.md)** | Test iOS Simulators and Android Emulators (local or remote Mac hosts) with UI traversal, screenshots, and rendering audits. | `/sim-test` |

### Git & Release Lifecycle
| Skill | Description | Trigger |
| :--- | :--- | :--- |
| **[`checkpoint`](./checkpoint/SKILL.md)** | Save safe WIP on the current feature branch (branching off protected HEADs) without rebasing or opening a PR. | `/checkpoint` |
| **[`updategit`](./updategit/SKILL.md)** | Sync the feature branch, refine docs/roadmap, verify, commit, push, and refresh an existing PR via `mr-creator`. | `/updategit` |
| **[`mr-creator`](./mr-creator/SKILL.md)** | Create or refresh host-aware PRs/MRs covering the full published net diff without merging. | `/mr-creator` |
| **[`qamerge`](./qamerge/SKILL.md)** | Integrate a feature into `qa` via PR with one focused subagent review and required checks. | `/qamerge` |
| **[`prodmerge`](./prodmerge/SKILL.md)** | Promote the validated `qa` candidate into `main` via PR. | `/prodmerge` |
| **[`hotfix`](./hotfix/SKILL.md)** | Patch from production `main`, verify and merge its PR, then reconcile the fix back into `qa`. | `/hotfix` |

### Meta & Discovery
| Skill | Description | Trigger |
| :--- | :--- | :--- |
| **[`online-skills`](./online-skills/SKILL.md)** | Discover and apply useful skills from indexed repositories or the web, even without knowing a skill's name. | `/online-skills` |
| **[`workflow-creator`](./workflow-creator/SKILL.md)** | Author or refine agent skills with clear ownership, portable context, and verifiable handoffs. | `/workflow-creator` |

## 3. Authoring & Contributing

1. Use [`workflow-creator`](./workflow-creator/SKILL.md) to keep skills portable, scoped, and verifiable.
2. Keep Section 2 of this `README.md` synchronized with any added, renamed, or merged skills.
3. Never commit personal paths, vault IDs, or secrets into skills or docs.
