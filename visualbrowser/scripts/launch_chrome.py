"""Launch persistent dedicated Chrome; use only Python's standard library."""

import argparse
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import ProxyHandler, build_opener


def state_root():
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local")) / "visualbrowser"
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/visualbrowser"
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")) / "visualbrowser"


def discover_browser():
    for name in ("google-chrome", "google-chrome-stable", "chrome"):
        found = shutil.which(name)
        if found:
            return Path(found).resolve()
    candidates = []
    if sys.platform == "win32":
        for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            if os.environ.get(variable):
                candidates.append(Path(os.environ[variable]) / "Google/Chrome/Application/chrome.exe")
    elif sys.platform == "darwin":
        for root in (Path("/Applications"), Path.home() / "Applications"):
            candidates.append(root / "Google Chrome.app/Contents/MacOS/Google Chrome")
    return next((p.resolve() for p in candidates if p.is_file()), None)


def resolve_settings(args):
    config = args.config.expanduser().resolve()
    saved = json.loads(config.read_text(encoding="utf-8")) if config.exists() else {}
    if not isinstance(saved, dict) or set(saved) - {"browser", "profile", "port"}:
        raise ValueError("Config must contain only browser, profile, and port pointers.")
    for name in ("browser", "profile"):
        if name in saved and (not isinstance(saved[name], str) or not saved[name].strip()):
            raise ValueError(f"Saved {name} must be a non-empty path string.")

    def saved_path(name):
        value = Path(saved[name]).expanduser()
        return value if value.is_absolute() else config.parent / value

    if args.browser:
        browser = Path(args.browser).expanduser().resolve()
    elif saved.get("browser"):
        browser = saved_path("browser").resolve()
    else:
        browser = discover_browser()
    if browser is None or not browser.is_file():
        raise ValueError("Chrome was not found. Provide --browser with its installed executable.")
    profile = state_root() / "chrome-profile"
    if args.profile:
        profile = Path(args.profile).expanduser()
    elif saved.get("profile"):
        profile = saved_path("profile")
    profile = profile.resolve()
    port = args.port if args.port is not None else saved.get("port", 0)
    if type(port) is not int or not 0 <= port <= 65535:
        raise ValueError("Port must be an integer from 0 through 65535.")

    # A dedicated directory keeps debugging away from everyday browser data.
    defaults = [Path.home() / "Library/Application Support/Google/Chrome"]
    linux_config = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    defaults.extend(linux_config / name for name in ("google-chrome", "chromium"))
    if os.environ.get("LOCALAPPDATA"):
        defaults.extend(Path(os.environ["LOCALAPPDATA"]) / name for name in ("Google/Chrome/User Data", "Chromium/User Data"))
    if any(profile == p.resolve() or p.resolve() in profile.parents for p in defaults):
        raise ValueError("Refusing the default Chrome data directory; select a dedicated profile.")
    if profile.exists() and not profile.is_dir():
        raise ValueError("Profile path is not a directory.")
    return config, browser, profile, port


def probe(port):
    # Never route loopback discovery through an inherited proxy configuration.
    try:
        with build_opener(ProxyHandler({})).open(f"http://127.0.0.1:{port}/json/version", timeout=1) as response:
            value = json.load(response)
        if not isinstance(value, dict):
            return None
        ws = urlsplit(value.get("webSocketDebuggerUrl", ""))
        if ws.scheme == "ws" and ws.hostname in {"127.0.0.1", "localhost", "::1"} and ws.port == port:
            return value
    except (OSError, URLError, ValueError):
        pass
    return None


def active_endpoint(profile):
    try:
        lines = (profile / "DevToolsActivePort").read_text(encoding="utf-8").splitlines()
        port = int(lines[0])
        if 1 <= port <= 65535 and len(lines) >= 2:
            return port, lines[1]
    except (OSError, ValueError, IndexError):
        pass
    return None


def occupied(port):
    with socket.socket() as connection:
        connection.settimeout(0.5)
        return connection.connect_ex(("127.0.0.1", port)) == 0


def private_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with open(path, "w", encoding="utf-8", opener=lambda name, flags: os.open(name, flags, 0o600)) as output:
        json.dump(value, output, indent=2)
        output.write("\n")


def launch(args):
    config, browser, profile, port = resolve_settings(args)
    command = [str(browser), f"--user-data-dir={profile}", "--remote-debugging-address=127.0.0.1", f"--remote-debugging-port={port}", "about:blank"]
    if args.dry_run:
        return {"status": "planned", "command": command, "config": str(config)}

    # A response proves endpoint availability, not which profile owns a fixed port.
    active = active_endpoint(profile) if port == 0 else None
    check_port = active[0] if active else port
    existing = probe(check_port) if check_port else None
    if existing:
        linked = bool(active and urlsplit(existing["webSocketDebuggerUrl"]).path == active[1])
        return {"status": "endpoint_available", "endpoint": f"http://127.0.0.1:{check_port}", "profile": str(profile), "profile_linked_by_active_port": linked, "config_saved": False}
    if port and occupied(port):
        raise ValueError("Configured port is occupied by an unrecognized service; no browser was launched.")

    profile.mkdir(parents=True, exist_ok=True, mode=0o700)
    before = active_endpoint(profile)
    log = config.parent / "chrome-launch.log"
    log.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    options = {"stdin": subprocess.DEVNULL, "close_fds": True}
    if sys.platform == "win32":
        startup = subprocess.STARTUPINFO()
        startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup.wShowWindow = subprocess.SW_HIDE
        options.update(startupinfo=startup, creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP)
    else:
        options["start_new_session"] = True
    with open(log, "ab", opener=lambda name, flags: os.open(name, flags, 0o600)) as output:
        process = subprocess.Popen(command, stdout=output, stderr=output, **options)

    deadline = time.monotonic() + args.timeout
    while time.monotonic() < deadline:
        active = active_endpoint(profile)
        # A new browser WebSocket path distinguishes fresh startup from a stale file.
        candidate_port = active[0] if port == 0 and active and active != before else port
        version = probe(candidate_port) if candidate_port else None
        if version:
            linked = bool(active and active != before and urlsplit(version["webSocketDebuggerUrl"]).path == active[1])
            private_write(config, {"browser": str(browser), "profile": str(profile), "port": port})
            return {"status": "endpoint_available_after_launch", "endpoint": f"http://127.0.0.1:{candidate_port}", "profile": str(profile), "profile_linked_by_active_port": linked, "config": str(config), "config_saved": True, "pid": process.pid}
        if process.poll() not in (None, 0):
            raise ValueError(f"Chrome exited before its endpoint became available. Private log: {log}")
        time.sleep(0.25)
    raise ValueError(f"Chrome endpoint did not become available; config was not saved. A browser may still be open. Inspect only the managed profile. Private log: {log}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=state_root() / "browser.local.json")
    parser.add_argument("--browser", help="Installed Chrome executable")
    parser.add_argument("--profile", help="Persistent dedicated user-data directory")
    parser.add_argument("--port", type=int, help="Loopback port; 0 selects a dynamic port")
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--dry-run", action="store_true", help="Resolve launch settings without writing files or starting Chrome")
    args = parser.parse_args()
    try:
        if not 0 < args.timeout <= 60:
            raise ValueError("Timeout must be greater than zero and at most 60 seconds.")
        result = launch(args)
    except (OSError, ValueError, TypeError) as error:
        # Browser output stays in the private log and is never echoed unredacted.
        print(json.dumps({"status": "unavailable", "error": str(error)}))
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
