# Persistent Chrome automation profile

Use this guide when a dedicated Chrome session is selected and needs setup, launch, or recovery. It is bundled with visualbrowser and has no sibling dependencies.

## Discover before creating

Resolve the current user's platform, installed Chrome executable, dedicated user-data directory, launcher, and loopback CDP endpoint from the task and existing host configuration. Optional collection-level `skills-context.local.md` pointers take precedence over the defaults below when the task has not overridden them. Resolve relative pointers against their configuration file. Preserve working settings.

A new profile is only needed when no suitable dedicated profile is configured. Choose a durable, user-owned local directory outside repositories, temporary folders, and cloud-sync roots. Example state roots:

| Platform | Example state root |
| :--- | :--- |
| Windows | `%LOCALAPPDATA%\visualbrowser` |
| macOS | `~/Library/Application Support/visualbrowser` |
| Linux | `$XDG_DATA_HOME/visualbrowser`, falling back to `~/.local/share/visualbrowser` |

Before choosing a new directory, check for `browser.local.json` under that state root. Use `chrome-profile` beneath the root as the fresh default. If a configured dedicated directory is missing, create it at the configured location when authorized instead of silently replacing its pointer. Do not copy an everyday Chrome profile, cookies, or password databases into it. Never reset an existing directory to resolve a launch problem.

Chrome uses `--user-data-dir` to select its data directory. Current Chrome requires a non-default directory for remote-debugging switches; see the [Chrome debugging change](https://developer.chrome.com/blog/remote-debugging-port) and [Chromium directory documentation](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/user_data_dir.md).

## Start and verify

Prefer the existing configured launcher after inspecting its executable, arguments, and profile. For fresh setup, discover the executable through host inventory, OS application registration, or installed command paths. Do not assume a personal installation path or install a browser silently.

The [bundled launcher](../scripts/launch_chrome.py) uses Python 3.9+ and its standard library. Run it from this skill's directory when no working launcher is configured. It does not parse collection-level Markdown pointers; pass an existing profile/port explicitly or select its saved JSON configuration:

```text
python scripts/launch_chrome.py --dry-run
python scripts/launch_chrome.py
```

It discovers common Chrome installations, creates a durable dedicated profile on launch, redirects browser streams, waits for a loopback endpoint, and saves local connection pointers after startup. `--browser`, `--profile`, `--port`, and `--config` can select an existing setup; these are non-secret pointers. Use its `--help` for supported arguments. Dry-run does not create files or launch Chrome. Startup failures return diagnostics without printing browser logs.

For an already responding endpoint the helper makes no changes and does not save new configuration. Its output distinguishes endpoint availability from linkage through the profile's `DevToolsActivePort` file. For fixed ports without that linkage, verify the listener's process/profile through supported host inventory before attaching. An endpoint response or helper exit code alone cannot establish profile identity or task completion.

If Python is unavailable but a permitted host launcher exists, use that adapter with these arguments, replacing descriptive placeholders with resolved local values:

```text
--user-data-dir=<dedicated-directory>
--remote-debugging-address=127.0.0.1
--remote-debugging-port=<available-loopback-port>
```

Reuse a configured port, including `9222` on existing setups, after checking its listener. For a new session, select an unused port or let Chrome select one with port `0` and read the newly written `DevToolsActivePort` in the dedicated directory. A file left by an earlier process is not proof of a current endpoint. Verify the listener is loopback-only and belongs to this managed browser before attachment; do not attach to an unrelated service or change its port configuration.

Use a host-supported detached/background launch so browser handles do not keep the terminal call open. On Windows prefer the configured launcher, or `Start-Process -WindowStyle Hidden` with correctly quoted arguments and redirected standard streams. On macOS/Linux use the supported process API with detached execution and redirected streams. Shell quoting is platform-specific; never interpolate untrusted page text into a launch command. Allow a visible sign-in handoff when the user needs to interact.

Do not add incognito/guest/temporary-profile flags, wildcard debugging origins, public debug binding, certificate bypasses, or sandbox-disabling switches. If the dedicated directory is already open without debugging, a second launch may reuse that process and ignore new flags. Diagnose that case and restart only the managed session if authorized; never kill all Chrome processes or remove lock files from a running profile.

Poll `/json/version` for a bounded startup interval, then inspect `/json/list` and use the returned connection details. A launcher exit code alone is not success. Keep browser WebSocket URLs and diagnostics private. Preserve the selected tab ID across calls and handle target replacement explicitly.

If the host rejects an action, follow the skill's policy-rejection handling. A launcher or different process API is not permission to evade a denied operation.

## Remember the setup

After verifying a fresh setup, persist only the browser executable, dedicated directory, launcher reference if created, and endpoint/port selection method. Use the host's private configuration facility or `browser.local.json` under the user-owned state root above. Tell the user where it was saved so the next run can discover it. A collection's optional local profile can point to that file instead of duplicating its contents. For an existing setup, keep its current source of configuration.

Keep Chrome automation code in this skill's `scripts` directory. Store only machine-specific connection pointers outside the package, with user-only permissions where supported. The bundled launcher's local JSON contains `browser`, `profile`, and `port`; relative saved paths resolve against that file's directory. Existing external launchers can remain compatibility entry points. Keep local connection data out of source control and shared skill packages. Never put passwords, API keys, cookies, tokens, or authentication URLs in it. Dynamic ports must be rediscovered after each launch.

Without a writable configuration location, report the verified directory and how to select it next time; do not claim setup was saved. If Chrome or an automation adapter is missing, report that dependency. Missing project docs or a vault do not prevent creating and using the profile.

## Retain sign-in state

Chrome maintains profile data on disk. Reopen the same directory under the same OS user to reuse website sessions where they remain valid. Do not delete it at task completion, log accounts out as cleanup, export its cookies, enable browser sync, or copy it to another user. Protect the profile directory because it contains session data.

First-time website sign-in may still need user input. Use the skill's authentication handoff, then verify the intended account in the application. Retained sessions are distinct from saved passwords; password saving follows explicit user authorization and host controls. MFA, session expiry, and site policy can require sign-in again. Verify later reuse from authenticated UI state rather than promising credentials will always work.
