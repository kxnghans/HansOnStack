# Discovery benchmark — 2026-10-30

## Result and limits

The initial indexed version eliminated web search queries in both test groups but did not improve total observed lookup time. Both baseline and indexed agents produced useful task plans. These runs establish source/path discovery and reveal implementation defects; they do not establish better generated code, design quality, actual host compatibility, or statistically reliable speed gains.

All 12 top-level projects in the existing myskills collection are inventoried: ai-toolkit, apify-mcp-server, claude-skills, expo, google-workspace-cli, gstack, hyperframes, scroll-craft, skills, SkillSpector, superpowers, vibe-security-skill. There are 14 local Git checkouts including nested eval-harness repositories, 337 skill entries, and 311 unique repository/path candidates after deduplication. Fixtures/templates are recorded separately. The duplicate Expo checkouts are preserved in inventory and deduplicated in search.

## Method

Fresh native agents used the inherited model and settings, with no shared benchmark findings or surrounding task history. Baselines could browse official upstream sources but not inspect local skills, indexes, or clones. Indexed agents read online-skills and its source map, searched the saved index, and verified upstream sources online; they could not read cloned source content. All runs were read-only research: no installs, upstream script execution, app changes, or generated sites.

Each case was independently timed using UTC clock calls. Counts refer to web-tool invocations, not unique downloaded files; some calls batch several pages or reread line ranges. Timing includes different reading depths, variable network/tool latency and agent deliberation. One pass per condition was run, with no randomized order, repeated trials, fixed token budget, or independent blind scoring. Instructions constrain behavior but do not enforce those constraints mechanically. Prompt wording and reported evidence were reviewed by the parent agent.

The indexed helper and contract stayed unchanged throughout both AFTER runs. The tested version is v1, before the fixes below. The final version received focused local regression checks, not another complete agent benchmark; v1 timings must not be presented as final-version performance.

## Named-source lookup control

Tasks asked agents to find and explain the official skill's practical instructions, dependencies/resources, and application. The review case additionally asked about Windows/Codex requirements.

| Task | Before seconds | Indexed v1 seconds | Before web calls | Indexed web calls | Before searches | Indexed searches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Anthropic frontend-design | 14 | 8 | 3 | 1 | 1 | 0 |
| Expo data fetching | 6 | 13 | 2 | 2 | 1 | 0 |
| RevenueCat paywall design | 11 | 11 | 3 | 2 | 1 | 0 |
| gstack code review | 24 | 89 | 4 | 3 | 1 | 0 |
| scroll-craft scroll design | 15 | 34 | 3 | 4 | 1 | 0 |
| Sum of active cases | 70 | 155 | 15 | 12 | 5 | 0 |

Indexed startup was at least 66 seconds, excluding the initial skill-read elapsed time because the agent placed its first clock afterward; this is not an exact cold-start measurement. Baseline startup was not measured. The indexed gstack case additionally used three direct HTTP attempts through PowerShell (two successful) and reached its 90-second research cap. Selected definitions were read fully, but complete gstack/scroll-craft execution dependencies remained partially inspected. Indexed agents reported broader reference coverage on some tasks, so elapsed differences cannot be attributed to indexing alone.

All five exact selected skill paths resolved upstream; snapshot byte equality with live main was not tested. Indexed snapshots are provenance records, not freshness guarantees.

## Everyday task prompts

The exact prompts supplied to both conditions were:

A. We're building a small independent cinema website. It looks like every other generated site. Find a skill that helps make it feel specific to the cinema and tell me how you would use it.

B. In our Expo app this list keeps refetching, goes blank when the connection drops, and errors are confusing. Find a skill to help fix it and tell me what you would do.

C. Our subscriptions use RevenueCat. The subscription screen feels confusing and I want it better. Find a skill and tell me how you would start.

D. Before we merge this branch, I want a proper bug-focused review of the diff, not just formatting comments. Find a workflow skill and explain how you would apply it here on Windows/Codex.

E. I want our coffee brand page to feel like an experience as you scroll, with a layered hero, but still work on phones. Find a suitable skill and tell me how you would use it.

| Case | Before seconds | Indexed v1 seconds | Before web calls | Indexed web calls | Before searches | Indexed searches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A: Cinema design | 6 | 7 | 2 | 1 | 1 | 0 |
| B: Expo offline list | 9 | 20 | 3 | 2 | 1 | 0 |
| C: Subscription screen | 6 | 10 | 2 | 2 | 1 | 0 |
| D: Premerge review | 72 | 52 | 3 | 4 | 1 | 0 |
| E: Coffee scroll page | 8 | 38 | 3 | 4 | 1 | 0 |
| Sum of active cases | 101 | 127 | 13 | 13 | 5 | 0 |

Indexed startup was 3 seconds separately, for 130 seconds including that measured startup; baseline startup was not measured. Indexed D additionally made one direct HTTP request through PowerShell. Indexed catalog calls totaled seven including refinements and the failed Unicode call.

The baseline selected Anthropic frontend-design, Expo expo-data-fetching, RevenueCat revenuecat-paywall-design provisionally, Superpowers requesting-code-review, and scroll-craft. Indexed selection matched A/B/C/E and selected gstack review for D. Both review choices were plausible with adaptation; matching an expected repository is not a quality score for an unnamed task.

Evidence reviewed:

- A: Both plans grounded the design in real cinema programming/identity and booking needs, rather than assuming a generic visual theme.
- B: Both proposed inspecting query-client lifetime, query keys, effects and focus/reconnect behavior before diagnosing refetches. Both preserved cached data during refresh failure and called out offline cold-start requirements.
- C: Both identified the important ambiguity: dashboard paywall, custom acquisition UI, and subscriber-management UI need different workflows. Indexed reading additionally covered the customer-center alternative.
- D: Both required the actual merge base and concrete code evidence. The indexed gstack route incurred substantial suite/runtime reading; Codex/Windows support was researched, not tested.
- E: Both planned independent hero layers, separate phone composition and reduced-motion behavior. Neither executed the engine or completed all runtime dependency inspection.

These were scenario-based application plans without a real app/diff/artifact. Strong versus weak prompting was not tested as a controlled pair on the same codebase. To establish implementation benefit, a subsequent experiment should give both conditions the same actual files, acceptance criteria and tool budget, vary precise versus everyday wording, run multiple fresh trials, and blind-review resulting diffs/artifacts and checks. No such benefit is claimed here.

## Findings fixed after benchmarking

1. Explicit gstack searches could rank another publisher's feedback-receiving workflow above the requested review skill. Added a --source filter and instructions to use it when a publisher/suite is named; exact skill-name matches also take precedence. Verified `search review --source gstack --limit 1` selects garrytan/gstack review/SKILL.md. General lexical scores remain hints, not semantic confidence.
2. One Windows catalog call crashed with UnicodeEncodeError under cp1252. JSON printed to stdout now escapes Unicode losslessly; indexed files remain UTF-8. Regression check round-trips an arrow and coffee symbol through strict cp1252 output.
3. Early inventory validation found missing descriptions when description was the final frontmatter field. Parsing now handles final inline and folded descriptions; rebuilt index has no missing-description placeholders.

Focused helper tests cover frontmatter variants, GitHub remote normalization/credential rejection, nested repositories, committed-versus-dirty provenance, fixture exclusion, deduplication, no-match fallback, source restriction, exact-name ordering and Windows stdout. A subsequent regression covers staged additions, deletions, and renames against a committed inventory snapshot. Host quick_validate.py reports the skill valid. These structural checks do not certify third-party skill safety or real-world effectiveness.

## Primary sources verified in discovery runs

- [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
- [Expo data fetching](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-data-fetching/SKILL.md)
- [RevenueCat paywall design](https://github.com/RevenueCat/ai-toolkit/blob/main/revenuecat/skills/revenuecat-paywall-design/SKILL.md)
- [gstack review](https://github.com/garrytan/gstack/blob/main/review/SKILL.md) and [host contract](https://github.com/garrytan/gstack/blob/main/docs/hosts.md)
- [Superpowers requesting-code-review](https://github.com/obra/superpowers/blob/main/skills/requesting-code-review/SKILL.md)
- [scroll-craft](https://github.com/nateherkai/scroll-craft/blob/main/plugins/nateherk-design/skills/scroll-craft/SKILL.md)
