# Skill portability audit

All 31 tracked skill contracts were inspected, including skills outside the current sparse prompt mount. The working baseline was clean `main`; the existing junction and configured runtime/account state are preserved. Shared context is maintained in the [context guide](context.md), not copied across individual workflows.

## Coverage and disposition

| Skill | Dependency assessment and disposition |
| --- | --- |
| af-doc-review | Form limits are configurable drafting preferences; actual user/form requirements govern. |
| android-test | Discover SDK/device/account context; bound boot waits rather than assuming a Windows SDK or personal vault. |
| autostart-daemon | Discover installed product settings; preserve approval policies, unrelated processes, and conversation data. Runtime remains optional. |
| checkpoint | Repository/remote discovery and scoped save behavior are already portable; unchanged. |
| devserver | Preserve configured scripts/links; select platform adapters and verify network-interface identity instead of assuming Windows or any `100.*` address is Tailscale. |
| documentation | Reuse canonical host/project docs; do not require a new account to have `GEMINI.md` or create a duplicate document suite. |
| full-theme-builder | Keep bundled palettes; existing project branding takes precedence over fallback Teal. |
| go-on | Resolve the canonical tracker and apply bundled engineering standards even without personal/project instruction files. |
| hotfix | Repository-specific source/target discovery and scoped authority remain unchanged. |
| human-interaction | In-session/protected-secret fallback works without Telegram or a personal mapping file; external alerts require an opted-in channel. |
| humanize | Text-only instructions have no account/runtime dependency; unchanged. |
| login | Remove shared account/vault IDs; discover authorized browser, mapping, and secret adapters while preserving local CDP/Infisical context. |
| map | Source-grounded planning uses bundled defaults when optional project docs are absent. |
| mediagen | Keep configured provider preferences, but require actual capabilities/entitlements and preserve cost boundaries; no named personal photo library assumed. |
| mr-creator | Host/repository/template discovery is already scoped; unchanged. |
| onenote-to-pdf | Resolve output location; distinguish Windows/OneNote/COM prerequisites from portable PDF processing. Preserve unrelated sessions and small valid sections. |
| online-skills | Bundled index/helper and stdlib tests are portable; existing remote provenance and host-compatibility checks remain unchanged. |
| prebuild | Discover Expo/project tooling and preserve authored native sources before clean regeneration. |
| prodmerge | Existing repository-derived routes, review evidence, and PR controls remain unchanged. |
| qamerge | The single-reviewer and direct-review paths now explicitly flag unnecessary code, complexity, dependencies, and prose while preserving behavior and reporting regression risks. Review ownership and merge controls are preserved. |
| refactor | Planning uses project contracts plus bundled engineering defaults; no execution authority added. |
| refinedocs | Canonical paths are defaults; reuse existing docs and preserve unique context. |
| remote-only | Resolve installed root/remote and load bundled dependencies at one revision, without a fixed owner/path. |
| review-project | Use shared standards and available agent/source tools; do not require invented tool API names or treat heuristic budgets as proof of defects. |
| roadmap | Reuse canonical tracker paths; completion follows applicable evidence without requiring tests for an instruction-only artifact. |
| skills-update | Resolve an existing collection root; handle worktrees and fast-forward safely without assuming a personal directory. |
| tailscale | Discover account/CLI/pairing context; public exposure remains distinct from private-network diagnostics. |
| updategit | Existing scoped synchronization, documentation, verification, and publication handoffs remain unchanged. |
| verify | Discover project commands and platform syntax; report missing/inapplicable checks instead of inventing tooling or success. |
| visualbrowser | Prefer configured host browser tools with dedicated loopback CDP as an available adapter; personal vault/profile paths are not prerequisites. |
| workflow-creator | Authoring now checks configured and fresh-account cases, bundled dependencies, unavailable adapters, and preservation of working defaults. |

## Validation boundaries

All 31 contracts pass the host structural validator; bundled Markdown links/anchors and catalog coverage were checked, and all five existing Python catalog tests pass. Configured, fresh-account, and missing-adapter cases were walked through as instruction contracts, not executed on a new account. Git routes and review ownership are preserved; text-humanizing instructions, executable helpers, and the source index remain unchanged.

Account authorization, external vault contents, browser sessions, installed vendor CLI schemas, OneNote export, mobile SDKs, media generation, and network services require their actual runtimes. No service, account, startup configuration, database, or existing mount was changed or exercised by this audit.

The non-secret local profile preserves the workstation's existing credential-mapping, Infisical, browser, collection, and export pointers. It is ignored and is not part of the reusable distribution. New accounts discover their own context as described in the guide. A source file named in a skill is never proof that the destination account has that dependency.
