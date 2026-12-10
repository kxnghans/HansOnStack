---
name: visualbrowser
description: Inspect web pages, account/project identity, and browser workflows, or audit responsive layouts using the native host browser or kxnghans/HansOnHub based on user preference. Trigger with /visualbrowser or visualbrowser.
---

# Browser Inspection & Visual QA

Deliver the requested browser evidence using the user's selected session. Choose the scope from the task: page/account inspection, workflow verification, or responsive visual QA. Account inspection does not require a layout audit.

## Standalone use

Install or copy the entire `visualbrowser` folder, including its [Chrome profile guide](references/chrome-profile.md) and [portable launcher](scripts/launch_chrome.py). No sibling skill, personal credentials file, vault, fixed port, or repository checkout is required. Choose the browser backend from user preference:
- **Native host browser** (default when no preference is specified and host browser tools such as `preview_*` or built-in browser automation are available).
- **[`kxnghans/HansOnHub`](https://github.com/kxnghans/HansOnHub)** (local-first browser session hub for authorized AI agents) when the user prefers persistent hub-managed sessions across agents or asks for HansOnHub.
- **Bundled standalone Chrome CDP launcher** (`scripts/launch_chrome.py`, Python 3.9+) as a direct fallback when neither native host tools nor HansOnHub is configured.

Optional standalone skills such as `login` and `human-interaction` may be discovered through the host and reused without copying them into this folder. Discover actual capabilities before using them; report a missing runtime without claiming an inspection ran.

When installed in a larger collection, consult its shared context and optional local profile if available. Their absence does not block this skill. Project and user instructions and host controls still govern execution.

## Ownership and boundaries

- Honor explicit browser/backend selection (`native` host browser vs. `kxnghans/HansOnHub` vs. dedicated Chrome profile), subject to host controls. Prefer available native host browser tools when the user has not selected a backend. Keep an explicitly selected HansOnHub session or Chrome automation profile throughout the task; do not silently substitute another browser or profile.
- Inspect and navigate within the requested scope. Account changes, key creation/deletion, vault writes, code repairs, and publication require task authorization; inspection alone does not authorize them.
- The agent owns attachment, evidence assessment, recovery, and the closeout. Use an available `login` skill for authentication; the fallback below works when it is absent and requires no delegation.
- Keep credentials, cookies, full keys, authentication URLs with secret query parameters, and sensitive session state out of tool output, logs, screenshots, and reports. Limit collected evidence to the task. When authorized secret comparison is needed, perform it through a protected path and return only match results.

## Inputs and handoffs

- Target URL or existing tab, requested question/workflow, and any account or viewport constraints. Discover configured context before asking for missing information.
- Return the observed result, account/project context when relevant, evidence, changes made, and unresolved limitations. Include redacted screenshots and CSS/component remediation only when useful to the task.

## Approach

### Attach and establish identity

Discover the selected adapter, browser executable/profile, launcher, and endpoint from the task or optional local configuration. For dedicated Chrome, read the [profile guide](references/chrome-profile.md) before setup or launch recovery. Reuse the configured profile and launcher first. A request to set up or use dedicated Chrome includes routine creation of its missing local profile when needed, subject to host controls. Save non-secret connection pointers for next time.

For CDP, probe the configured endpoint and enumerate page targets; for host tools, use their browser/tab inventory. Bind to an explicit tab/target ID or stable host handle. Never take the first page or first URL match when several targets qualify. Check URL/title and visible account/workspace indicators; ask only if consequential ambiguity remains. After an expected popup or target replacement, identify the new target explicitly and rebind. Recheck identity after account switches and redirects before drawing conclusions or mutating data.

Read fresh DOM/accessibility state after actions before choosing the next action. Prefer supported locators. Coordinate actions require a recent screenshot. If the user is interacting with the same page, stop issuing competing actions, then reacquire state and the target after the handoff.

### Authenticate when needed

An existing authenticated session for the intended account should be reused. Otherwise use authorized autofill, a configured vault, or the host's protected secret mechanism. Never assume another user's account mapping or request passwords in chat. With no secure credential path, hand off sign-in in the existing browser and resume after observing clearance. Use host-required approval or human input for CAPTCHA, MFA, and OS biometric prompts; elapsed time is not clearance.

A persistent profile can retain website sessions; it does not guarantee permanent sign-in. Saving passwords or creating passkeys is a separate action requiring applicable user authorization and host controls. Skip optional account setup that is outside the task. After authentication, verify the displayed account and return to the requested page.

### Collect evidence appropriate to the task

- **Page/account inspection:** Record displayed account identity, project ID versus display name, and the scope of visible results. A missing vault entry or filtered list is not proof that a remote key/project never existed. If comparing credentials, an exact protected comparison supports equality; a suffix match alone is preliminary. Keep key identity, API acceptance, inference behavior, quota, account access, and ownership conclusions separate; an account's project listing alone does not establish ownership.
- **Workflow verification:** Check the relevant before/after state and resulting behavior. Report a completed interaction only when the intended result is observed. Inspect console/network failures as needed without collecting authentication headers or sensitive bodies.
- **Responsive QA:** Unless the task specifies otherwise, check mobile `375 x 812` with mobile emulation, tablet `768 x 1024`, and desktop `1440 x 900` where supported. Inspect overflow (`scrollWidth > innerWidth`), clipping, touch targets, navigation, flex/grid, typography, contrast, and stacking. Interpret contrast thresholds by text size and applicable accessibility requirements. Ground findings in selectors, computed styles, bounding rects, and design tokens. For controls that need them, use the adapter's real pointer/mouse sequence. Capture redacted `screenshot_<viewport>.png` artifacts at relevant breakpoints; report unsupported emulation instead of claiming coverage.

Apply fixes only within the requested scope and verify their resulting behavior. Restore temporary viewport/emulation changes when finished.

## Recovery and completion

- Distinguish an offline endpoint, launch failure, host policy rejection, authentication challenge, target loss, and an unsupported tool. Quote only the relevant redacted diagnostic; do not invent its cause or generalize one rejected command into a claim that Chrome cannot launch.
- Respect policy rejections. Do not repackage a denied action to bypass controls. Use only alternatives permitted by the stated restriction and host rules; otherwise explain the specific blocked action and required user step.
- On disconnection, rediscover the selected browser and target, recheck identity, and resume the last unverified step. Restart only the managed session when justified; preserve its persistent profile and unrelated browser sessions.
- Close secret-revealing panels and task-created disposable tabs. Retain tabs the user requested or is using. Preserve the profile, its sign-in state, and local connection pointers. Separate confirmed, incomplete, unavailable, and rejected outcomes in the closeout.

Report back concisely to the user.
