---
name: devserver
description: Configure runtime scripts and dependencies, or launch and manage background development servers with dynamic port selection, log streaming, and grouped per-project endpoint tables. Trigger with /devserver or devserver.
---

# Development Server

Prepare local runtime scripts and dependencies, or manage detached development servers across local, LAN, Tailscale, and tunnel interfaces with verified endpoint tables.

## Ownership and boundaries

- **Setup Mode:** Inspect project manifests (`package.json`, `pyproject.toml`, etc.) to detect the framework (Expo/React Native, Next.js, Vite, FastAPI, Flask, etc.) and package manager. Verify `.env` initialization from example templates when present, install dependencies, and ensure standard scripts exist where applicable while preserving working project conventions.
- **Startup & Lifecycle Mode:** Allocate conflict-free ports within framework ranges, launch detached background servers streaming to `server.log`, verify live HTTP endpoints, and report active links grouped by network layer per project.
- **Process Safety:** Reuse a healthy server for the requested project and mode when appropriate. Stop existing listeners only when verified to belong to the target project's managed dev server, or when the user explicitly requests shutting down or restarting servers. Never terminate unrelated Node/Python processes (such as MCP servers, test runners, or background daemons), and never leave orphaned server children after port collisions or restarts.

## Inputs and handoffs

- Discover the OS, available process/network utilities, and package manager (`pnpm`, `npm`, `yarn`, `bun`, `poetry`, `uv`) using the [context guide](../docs/context.md).
- Default port ranges when unconfigured by the project or user:
  - **Expo / React Native:** `8081..8085`
  - **Next.js / Web:** `3000..3005` (`5173..5178` for Vite)
  - **Backend APIs (Python / Node):** `8000..8005`

### Launch Modes (Expo / Mobile & Web)

Map user mode requests to the project's matching script or equivalent flags:

| Requested Mode | Conventional Script / Flags | Cache Behavior | Network & Tunnel Scope |
| :--- | :--- | :--- | :--- |
| **Normal / Dev** | `dev` (`expo start --lan`) | Reuses bundler cache | Localhost, LAN, and Tailscale (no public tunnel) |
| **Clear Mode** | `dev:clear` (`--lan --clear`) | Clears bundler cache | Localhost, LAN, and Tailscale (no public tunnel) |
| **Tunnel Mode** | `dev:tunnel` (`--tunnel`) | Reuses bundler cache | Adds public cloud tunnel alongside Localhost, LAN, and Tailscale |
| **Remote / All Mode** | `dev:remote` or `dev:all` (`--tunnel --clear`) | Clears bundler cache | Adds public cloud tunnel alongside Localhost, LAN, and Tailscale |

> In Expo SDK 49+, `expo start --tunnel` uses `@expo/ngrok` in `devDependencies` to establish Expo's built-in cloud tunnel (`*.on.expo.app`). Do not launch a separate standalone `ngrok` daemon unless a non-Expo framework or custom project script requires it.

## Required Reporting Format

Present one structured section **per active project**, grouped into Markdown tables by network interface.

**Formatting Rules:**
1. Include **only** network sections and endpoint rows that are **actually active and verified** for the current mode (for example, omit the Remote Cloud Tunnel table in Normal or Clear Mode; omit Tailscale if Tailscale is disconnected), and number the rendered tables sequentially (`1, 2, 3` in Normal/Clear Mode; `1, 2, 3, 4` in Remote/Tunnel Mode) without skipping numbers.
2. Format every URL as a clean clickable hyperlink with the full URL as anchor text: `[<URL>](<URL>)`. Link `server.log` to its resolved project log path so the host viewer can open it directly.
3. Never append duplicate raw URLs or `— <URL>` suffixes after a hyperlink.
4. **Device-aware Expo redirects:** Bare `/_expo/link` relies on a mobile `User-Agent` header. Browsers defaulting to desktop mode (such as iPadOS Safari or Android Chrome in desktop-site mode) receive a JSON `CommandError` download unless `platform` is explicit. Always provide explicit `iPhone`, `iPad (?platform=ios)`, and `Android (?platform=android)` auto-redirect rows for Expo servers, plus the custom dev-client scheme row (`<SCHEME>://...`) whenever the project runs with `expo-dev-client` or logs a custom scheme.

### Template: Expo / React Native (Per Project)

```markdown
### <PROJECT_NAME> — <MODE> (`port <PORT>`)

#### 1. Tailscale Mesh *(include only when Tailscale IP is active and verified)*
| Target | Device / Platform | Verified Link |
| :--- | :--- | :--- |
| **Web Browser** | Safari / Chrome (Desktop, iPad, Mobile) | [http://<TAILSCALE_IP>:<PORT>](http://<TAILSCALE_IP>:<PORT>) |
| **Expo Go Direct** | All Native Devices (iOS / Android) | [exp://<TAILSCALE_IP>:<PORT>](exp://<TAILSCALE_IP>:<PORT>) |
| **Dev Client Direct** *(if custom scheme active)* | Custom Dev Client App | [<SCHEME>://<TAILSCALE_IP>:<PORT>](<SCHEME>://<TAILSCALE_IP>:<PORT>) |
| **iPhone Auto-Redirect** | iPhone Safari (Opens Native App) | [http://<TAILSCALE_IP>:<PORT>/_expo/link](http://<TAILSCALE_IP>:<PORT>/_expo/link) |
| **iPad Auto-Redirect** | iPad Safari (Bypasses desktop mode) | [http://<TAILSCALE_IP>:<PORT>/_expo/link?platform=ios](http://<TAILSCALE_IP>:<PORT>/_expo/link?platform=ios) |
| **Android Auto-Redirect** | Android Chrome (Bypasses desktop mode) | [http://<TAILSCALE_IP>:<PORT>/_expo/link?platform=android](http://<TAILSCALE_IP>:<PORT>/_expo/link?platform=android) |
| **Status Probe** | Health Check | [http://<TAILSCALE_IP>:<PORT>/status](http://<TAILSCALE_IP>:<PORT>/status) |

#### 2. Local Wi-Fi / LAN *(include only when LAN IP is active and verified)*
| Target | Device / Platform | Verified Link |
| :--- | :--- | :--- |
| **Web Browser** | Safari / Chrome (Desktop, iPad, Mobile) | [http://<LAN_IP>:<PORT>](http://<LAN_IP>:<PORT>) |
| **Expo Go Direct** | All Native Devices (iOS / Android) | [exp://<LAN_IP>:<PORT>](exp://<LAN_IP>:<PORT>) |
| **Dev Client Direct** *(if custom scheme active)* | Custom Dev Client App | [<SCHEME>://<LAN_IP>:<PORT>](<SCHEME>://<LAN_IP>:<PORT>) |
| **iPhone Auto-Redirect** | iPhone Safari (Opens Native App) | [http://<LAN_IP>:<PORT>/_expo/link](http://<LAN_IP>:<PORT>/_expo/link) |
| **iPad Auto-Redirect** | iPad Safari (Bypasses desktop mode) | [http://<LAN_IP>:<PORT>/_expo/link?platform=ios](http://<LAN_IP>:<PORT>/_expo/link?platform=ios) |
| **Android Auto-Redirect** | Android Chrome (Bypasses desktop mode) | [http://<LAN_IP>:<PORT>/_expo/link?platform=android](http://<LAN_IP>:<PORT>/_expo/link?platform=android) |
| **Status Probe** | Health Check | [http://<LAN_IP>:<PORT>/status](http://<LAN_IP>:<PORT>/status) |

#### 3. Remote Cloud Tunnel *(include only in Tunnel / Remote Mode when tunnel URL is verified)*
| Target | Device / Platform | Verified Link |
| :--- | :--- | :--- |
| **Web Browser / Public URL** | Any Browser Anywhere | [https://<TUNNEL_HOST>](https://<TUNNEL_HOST>) |
| **Expo Go Direct** | All Native Devices (iOS / Android) | [exp://<TUNNEL_HOST>](exp://<TUNNEL_HOST>) |
| **Dev Client Deep Link** *(if custom scheme active)* | Custom Dev Client App | [<SCHEME>://<TUNNEL_HOST>](<SCHEME>://<TUNNEL_HOST>) |
| **iPhone Auto-Redirect** | iPhone Safari | [https://<TUNNEL_HOST>/_expo/link](https://<TUNNEL_HOST>/_expo/link) |
| **iPad Auto-Redirect** | iPad Safari (Bypasses desktop mode) | [https://<TUNNEL_HOST>/_expo/link?platform=ios](https://<TUNNEL_HOST>/_expo/link?platform=ios) |
| **Android Auto-Redirect** | Android Chrome (Bypasses desktop mode) | [https://<TUNNEL_HOST>/_expo/link?platform=android](https://<TUNNEL_HOST>/_expo/link?platform=android) |
| **Status Probe** | Health Check | [https://<TUNNEL_HOST>/status](https://<TUNNEL_HOST>/status) |

#### 4. Local Machine & Debug Logs
| Item | Description | Verified Link |
| :--- | :--- | :--- |
| **Localhost Web** | Local Browser | [http://localhost:<PORT>](http://localhost:<PORT>) |
| **Localhost Status** | Metro Packager Health | [http://localhost:<PORT>/status](http://localhost:<PORT>/status) |
| **Log Stream** | Process Output Stream | [server.log](<RESOLVED_SERVER_LOG_LINK>) |
```

### Template: Web (Next.js / Vite) and Backend APIs (Per Project)

```markdown
### <PROJECT_NAME> — <MODE> (`port <PORT>`)

| Interface | Target | Verified Link |
| :--- | :--- | :--- |
| **Tailscale Mesh** *(if active)* | Web / API | [http://<TAILSCALE_IP>:<PORT>](http://<TAILSCALE_IP>:<PORT>) |
| **Local Wi-Fi / LAN** *(if active)* | Web / API | [http://<LAN_IP>:<PORT>](http://<LAN_IP>:<PORT>) |
| **Remote Tunnel** *(if active)* | Public Web / API | [https://<TUNNEL_HOST>](https://<TUNNEL_HOST>) |
| **Local Machine** | Localhost | [http://localhost:<PORT>](http://localhost:<PORT>) |
| **Logs** | Process Output Stream | [server.log](<RESOLVED_SERVER_LOG_LINK>) |
```

## Approach

### Setup
1. Inspect project manifests and lockfiles to identify the framework, workspace filter (for monorepos), and package manager.
2. Confirm standard launch scripts (`dev`, `dev:clear`, `dev:tunnel`, `dev:remote` / `dev:all`) or project-equivalent commands exist, and verify required tunnel devDependencies (such as `@expo/ngrok` when Expo tunnel/remote modes are used).
3. Sync dependencies if missing and initialize `.env` from `.env.example` only when `.env` is absent and non-secret defaults suffice.

### Startup & Shutdown
1. **Resolve scope and mode:** Identify every target project, requested launch mode (Normal, Clear, Tunnel, Remote/All), and any shutdown instruction (e.g., "shutdown all servers", "shutdown all except X").
2. **Manage existing processes safely:** Inspect active listeners and process command lines before stopping anything. When shutting down servers, terminate the full command/bundler process tree for the targeted dev servers and confirm their ports release cleanly.
3. **Select free ports:** Scan the framework's port range (`Get-NetTCPConnection` / `netstat` on Windows; `lsof` / `ss` on POSIX) so concurrent multi-project launches receive distinct conflict-free ports (e.g., `8081`, `8082`). Windows example:
   ```powershell
   $port = (8081..8085 | Where-Object { !(Get-NetTCPConnection -LocalPort $_ -State Listen -ErrorAction SilentlyContinue) })[0]
   ```
4. **Discover active network interfaces:**
   - **Tailscale:** Prefer `tailscale ip -4` when the CLI is available and connected; otherwise verify the adapter identity rather than assuming every `100.*` address is Tailscale.
   - **LAN:** Select the active physical/Wi-Fi IPv4 address, excluding loopback, virtual bridges, link-local (`169.254.*`), and Tailscale interfaces. Windows example:
     ```powershell
     $lanIp = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.InterfaceAlias -notmatch 'vEthernet|Loopback|Virtual|Tailscale' -and $_.IPAddress -notlike '169.254*' -and $_.IPAddress -notlike '100.*' }).IPAddress | Select-Object -First 1
     ```
5. **Launch persistently in the background:** Start the server using a detached launcher that survives turn boundaries rather than a transient foreground subshell that cancels when the turn ends (for example, `([wmiclass]"win32_process").Create("cmd.exe /c ... < nul", $projectDir, $null)` on Windows, or a detached `nohup` / session on POSIX). Hide helper windows, redirect stdout/stderr to `server.log`, and record PIDs for lifecycle management. Do not run Windows-only commands on other platforms.
6. **Verify live health:** Probe `/status` for Expo or `/` (or the configured health route) for web/API servers across Localhost, LAN, Tailscale, and (when in Tunnel/Remote mode) the tunnel URL parsed from `server.log`. Confirm expected HTTP `200` status and response headers/body rather than trusting an occupied port or a `404`. Note that probing LAN/Tailscale IPs locally confirms interface binding on the host, while external firewall/VPN state governs remote client reachability.

## Recovery and completion

- If a server exits early, fails tunnel negotiation (e.g., `403`/`409` from stale tunnel sessions or wrapper scripts), or encounters a port collision, inspect `server.log`, clean up any partial process tree, and retry cleanly on the resolved package/filter command or next available port.
- Report unresolved configuration or network errors plainly without fabricating unverified links.

Report back concisely to the user, presenting active endpoints in the per-project table format above.
