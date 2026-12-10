# Skills repository architecture

The repository owns workflow contracts and reusable context. The task's project owns business requirements and implementation evidence. The host owns available tools, account sessions, and approval controls. Skills discover those boundaries through the [context guide](context.md); they do not install runtimes or change account settings merely to load instructions.

```mermaid
flowchart LR
    Host(["Host skill loader"]) --> Skill(["skill/SKILL.md"])
    Skill --> Context[["docs/context.md"]]
    Skill --> Sibling[["Sibling skills<br/>and bundled resources"]]
    Visual(["visualbrowser/SKILL.md"]) --> ChromeGuide[["Bundled Chrome profile guide"]]
    ChromeGuide --> ChromeLauncher["visualbrowser/scripts/launch_chrome.py"]
    ChromeGuide --> BrowserState[("Private persistent profile<br/>and connection pointers")]
    Visual --> Adapter
    Visual -. Optional authentication .-> Login(["login/SKILL.md"])
    Login --> Vault{{"Available authorized<br/>autofill or vault adapter"}}
    Context --> Project["Project instructions<br/>source and configuration"]
    Context --> Local["Optional local profile<br/>non-secret pointers"]
    Skill --> Adapter{{"Available authorized<br/>runtime adapter"}}
    Adapter --> Evidence["Observed task results"]
    Remote(["remote-only/SKILL.md"]) --> Revision[("Configured repository<br/>resolved commit")]
    Revision --> Skill
    Revision --> Context
    Revision --> Sibling
```

Local installs resolve bundled references relative to their source files. Remote/sparse installs load required resources from one commit, using a temporary cache when files are needed. The optional ignored profile points to existing machine/account resources without publishing credentials. The existing workstation junction remains a host installation detail and is not required on a new account.

[visualbrowser](../visualbrowser/SKILL.md) also supports a standalone folder install. Its [bundled guide](../visualbrowser/references/chrome-profile.md) and [launcher](../visualbrowser/scripts/launch_chrome.py) own dedicated Chrome setup and persistence. [login](../login/SKILL.md) remains a separate standalone authentication skill that discovers available authorized vault adapters. Shared context and cross-skill integrations are optional. Browser session data stays in user-owned local storage outside the skill package.

Git publication remains owned by the existing save, branch-update, request-text, QA, production, and hotfix skills. Their PR routes and [single-reviewer handoff](../qamerge/SKILL.md#single-reviewer-handoff) remain intact.
