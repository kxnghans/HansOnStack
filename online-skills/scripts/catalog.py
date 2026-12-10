"""Inventory existing Git skill sources or search the saved index; Python stdlib only."""
import argparse
import datetime as dt
import json
import re
import subprocess
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "references" / "sources.json"
EXCLUDED = {"test", "tests", "fixtures", "template", "templates", "node_modules"}
ALIASES = {
    "ai-toolkit": ["revenuecat", "revenue cat", "subscriptions", "paywall", "billing"],
    "claude-skills": ["anthropic", "anthropics", "claude", "frontend", "front end", "design"],
    "expo": ["expo", "react native", "mobile", "offline", "network", "fetching"],
    "skills": ["expo", "react native", "mobile"],
    "gstack": ["g stack", "garry tan", "review", "bugs", "merge", "qa"],
    "scroll-craft": ["scrollcraft", "scroll craft", "scroll", "layered hero", "cinematic"],
    "google-workspace-cli": ["google", "workspace", "gmail", "sheets", "drive", "calendar"],
    "apify-mcp-server": ["apify", "scraping", "mcp", "actors"],
    "hyperframes": ["heygen", "video", "motion", "animation"],
    "SkillSpector": ["nvidia", "skill inspector", "security", "audit"],
    "superpowers": ["obra", "debugging", "planning", "testing", "review"],
    "vibe-security-skill": ["security", "vibe", "audit"],
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True,
                                   encoding="utf-8", errors="replace").strip()


def github_url(remote):
    match = re.fullmatch(r"(?:git@github\.com:|https://github\.com/)([\w.-]+/[\w.-]+?)(?:\.git)?/?", remote)
    if not match:
        raise ValueError("Unsupported or credential-bearing remote; expected plain GitHub URL")
    return "https://github.com/" + match[1]


def description(text):
    front = re.match(r"\A---\s*\n(.*?)\n---", text, re.S)
    if not front:
        return "No frontmatter description; inspect source before use."
    match = re.search(r"^description:[ \t]*([^\n]*)(?:\n((?:[ \t]+[^\n]*\n?)*))?", front[1], re.M)
    if not match:
        return "No description; inspect source before use."
    inline = match[1].strip()
    content = ("" if inline in {"", ">", "|", ">-", "|-"} else inline) + " " + (match[2] or "")
    return " ".join(content.strip().strip('\"\'').split())[:600]


def inventory(root, output):
    root = root.resolve(strict=True)
    projects = []
    # All top-level projects, including wrapper directories and nested repositories.
    for project in sorted(root.iterdir(), key=lambda p: p.name.lower()):
        if not project.is_dir() or project.name.startswith("."):
            continue
        repositories = []
        candidates = [project] + sorted(p for p in project.rglob(".git") if "node_modules" not in p.parts)
        roots = sorted({p if p == project else p.parent for p in candidates
                        if (p / ".git").exists() or p.name == ".git"})
        for repo in roots:
            repo.resolve().relative_to(root)  # Refuse links escaping the inventoried directory.
            url = github_url(git(repo, "remote", "get-url", "origin"))
            sha = git(repo, "rev-parse", "HEAD")
            skills, excluded = [], []
            # Enumerate the same committed snapshot used for blob reads, regardless of staged edits.
            for path in sorted(git(repo, "ls-tree", "-r", "--name-only", "-z", sha).split("\0")):
                if not path or Path(path).name != "SKILL.md":
                    continue
                if EXCLUDED.intersection(Path(path).parts):
                    excluded.append({"path": path, "reason": "test fixture or template; not an executable catalog entry"})
                    continue
                # Read committed text, so uncommitted edits never masquerade as an upstream version.
                text = git(repo, "show", f"{sha}:{path}")
                name = re.search(r"^name:\s*(.+)$", text, re.M)
                skills.append({"name": name[1].strip().strip('\"\'') if name else Path(path).parent.name,
                               "path": path, "description": description(text),
                               "url": f"{url}/blob/{sha}/{path}",
                               "raw_url": f"https://raw.githubusercontent.com/{url.removeprefix('https://github.com/')}/{sha}/{path}"})
            repositories.append({"repository": url, "snapshot_commit": sha,
                                 "local_relative_path": repo.relative_to(root).as_posix(),
                                 "working_tree_changed": bool(git(repo, "status", "--porcelain")),
                                 "skills": skills, "excluded": excluded})
        projects.append({"project": project.name, "aliases": ALIASES.get(project.name, []),
                         "repositories": repositories,
                         "note": "Local snapshot, not proof of current upstream contents. Runtime tools may need installation." if repositories else "No Git source found; resolve provenance before loading."})
    data = {"schema_version": 1, "indexed_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "provenance": "Committed local Git snapshots; no network fetch or code execution.", "projects": projects}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Indexed external sources", "", "Generated from committed local snapshots; consult sources.json through catalog.py search.",
             "No clones are required for lookup. This is an inventory, not an endorsement or proof of compatibility.", "",
             "| Local project | GitHub source | Skill entries | Discovery terms |", "| --- | --- | ---: | --- |"]
    for project in projects:
        for repo in project["repositories"]:
            lines.append(f"| {project['project']} | {repo['repository']} | {len(repo['skills'])} | {', '.join(project['aliases'])} |")
        if not project["repositories"]:
            lines.append(f"| {project['project']} | Unresolved | 0 | Inspect provenance |")
    lines += ["", "The expo and skills projects contain the same expo/skills source; search deduplicates repository/path pairs.",
              "Tests and templates remain recorded under excluded in the JSON, never offered as runnable skills.",
              "Some sources ship CLIs, servers or browser engines: reading a skill does not install those tools.", ""]
    output.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"projects": len(projects), "repositories": sum(len(p['repositories']) for p in projects),
                      "skills": sum(len(r['skills']) for p in projects for r in p['repositories']), "output": str(output)}))


def search(query, index, limit, source=None):
    data = json.loads(index.read_text(encoding="utf-8"))
    tokens = set(re.findall(r"[a-z0-9]+", query.lower())) - {"the", "a", "an", "our", "in", "to", "for", "and", "of", "it", "is", "with", "skill", "find"}
    results, seen = [], set()
    for project in data["projects"]:
        source_text = " ".join([project["project"], *project["aliases"]]).lower()
        for repo in project["repositories"]:
            if source:
                normalize = lambda value: re.sub(r"[^a-z0-9]", "", value.lower())
                needle = normalize(source)
                if not needle or not any(needle in normalize(value) for value in (project["project"], repo["repository"])):
                    continue
            for skill in repo["skills"]:
                name_tokens = set(re.findall(r"[a-z0-9]+", skill["name"].lower()))
                desc_tokens = set(re.findall(r"[a-z0-9]+", skill["description"].lower()))
                source_tokens = set(re.findall(r"[a-z0-9]+", source_text + " " + repo["repository"].lower()))
                score = 5 * len(tokens & name_tokens) + 2 * len(tokens & desc_tokens) + len(tokens & source_tokens)
                if query.strip().lower() == skill["name"].lower():
                    score += 25
                key = (repo["repository"], skill["path"])
                if score and key not in seen:
                    seen.add(key)
                    results.append({"score": score, "project": project["project"], "repository": repo["repository"],
                                    "snapshot_commit": repo["snapshot_commit"], **skill})
    results.sort(key=lambda r: (-r["score"], r["repository"], r["path"]))
    # Escaped JSON remains lossless under Windows legacy stdout encodings.
    print(json.dumps({"indexed_at_utc": data["indexed_at_utc"], "query": query, "source": source,
                      "matches": results[:limit], "total_matches": len(results)}, indent=2, ensure_ascii=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    inv = sub.add_parser("inventory")
    inv.add_argument("root", type=Path, help="Existing myskills directory; reads only")
    inv.add_argument("--output", type=Path, default=INDEX)
    find = sub.add_parser("search")
    find.add_argument("query")
    find.add_argument("--index", type=Path, default=INDEX)
    find.add_argument("--limit", type=int, default=5)
    find.add_argument("--source", help="Restrict an explicitly named project, GitHub owner or repository; e.g. gstack or RevenueCat")
    args = parser.parse_args()
    if args.command == "inventory":
        inventory(args.root, args.output)
    else:
        if not 1 <= args.limit <= 20:
            parser.error("--limit must be between 1 and 20")
        search(args.query, args.index, args.limit, args.source)


if __name__ == "__main__":
    main()
