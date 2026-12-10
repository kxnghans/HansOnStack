"""Focused checks for indexing provenance, exclusions, deduplication and fallback results."""
import contextlib
import importlib.util
import io
import json
import subprocess
import tempfile
import unittest
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("catalog", Path(__file__).with_name("catalog.py"))
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class CatalogTests(unittest.TestCase):
    def test_frontmatter_descriptions(self):
        for field in ["description: A useful last field", "description: >\n  A useful\n  last field", "description:\n  A useful last field"]:
            with self.subTest(field=field):
                self.assertEqual(catalog.description("---\nname: demo\n" + field + "\n---\nBody"), "A useful last field")

    def test_remote_sanitization(self):
        self.assertEqual(catalog.github_url("git@github.com:vendor/skills.git"), "https://github.com/vendor/skills")
        self.assertEqual(catalog.github_url("https://github.com/vendor/skills.git"), "https://github.com/vendor/skills")
        with self.assertRaises(ValueError):
            catalog.github_url("https://secret@github.com/vendor/skills.git")

    def test_inventory_committed_provenance_and_search(self):
        with tempfile.TemporaryDirectory(prefix="online-skills-test-") as tmp:
            root = Path(tmp) / "collection"
            repo = root / "wrapper" / "nested"
            repo.mkdir(parents=True)
            def git(*args):
                subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
            git("init")
            git("config", "user.name", "Catalog Test")
            git("config", "user.email", "catalog-test@example.invalid")
            git("remote", "add", "origin", "https://github.com/vendor/skills.git")
            skill = repo / "skills" / "offline" / "SKILL.md"
            skill.parent.mkdir(parents=True)
            committed = "---\nname: offline\ndescription: Fetch data offline\n---\nInstructions\n"
            skill.write_text(committed, encoding="utf-8")
            fixture = repo / "tests" / "fixtures" / "bad" / "SKILL.md"
            fixture.parent.mkdir(parents=True)
            fixture.write_text(committed, encoding="utf-8")
            git("add", ".")
            git("commit", "-m", "Test fixture")
            skill.write_text(committed.replace("Fetch data offline", "UNCOMMITTED"), encoding="utf-8")
            (root / "no-source").mkdir()
            index = Path(tmp) / "sources.json"
            with contextlib.redirect_stdout(io.StringIO()):
                catalog.inventory(root, index)
            data = json.loads(index.read_text(encoding="utf-8"))
            self.assertEqual(len(data["projects"]), 2)
            project = next(p for p in data["projects"] if p["project"] == "wrapper")
            source = project["repositories"][0]
            self.assertTrue(source["working_tree_changed"])
            self.assertEqual(len(source["skills"]), 1)
            self.assertEqual(len(source["excluded"]), 1)
            self.assertEqual(source["skills"][0]["description"], "Fetch data offline")
            self.assertIn(source["snapshot_commit"], source["skills"][0]["raw_url"])
            # Duplicate checkout should not produce duplicate candidates.
            data["projects"].append(project)
            index.write_text(json.dumps(data), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                catalog.search("offline data", index, 5)
            self.assertEqual(len(json.loads(out.getvalue())["matches"]), 1)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                catalog.search("unfindablexyz", index, 5)
            self.assertEqual(json.loads(out.getvalue())["matches"], [])

    def test_inventory_ignores_staged_add_delete_and_rename(self):
        with tempfile.TemporaryDirectory(prefix="online-skills-staged-test-") as tmp:
            root = Path(tmp) / "collection"
            repo = root / "source"
            repo.mkdir(parents=True)

            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

            git("init", "--quiet")
            git("config", "user.name", "Catalog Test")
            git("config", "user.email", "catalog-test@example.invalid")
            git("remote", "add", "origin", "https://github.com/vendor/skills.git")
            content = "---\nname: demo\ndescription: Committed description\n---\nInstructions\n"
            for name in ["deleted", "renamed"]:
                path = repo / name / "SKILL.md"
                path.parent.mkdir()
                path.write_text(content, encoding="utf-8")
            git("add", ".")
            git("commit", "--quiet", "-m", "Committed inventory")
            snapshot = git("rev-parse", "HEAD")
            git("rm", "--quiet", "deleted/SKILL.md")
            git("mv", "renamed", "moved")
            added = repo / "added" / "SKILL.md"
            added.parent.mkdir()
            added.write_text(content, encoding="utf-8")
            git("add", "added/SKILL.md")

            # Staging must neither introduce unreadable HEAD paths nor hide committed entries.
            index = Path(tmp) / "sources.json"
            with contextlib.redirect_stdout(io.StringIO()):
                catalog.inventory(root, index)
            source = json.loads(index.read_text(encoding="utf-8"))["projects"][0]["repositories"][0]
            self.assertEqual(source["snapshot_commit"], snapshot)
            self.assertTrue(source["working_tree_changed"])
            self.assertEqual({s["path"] for s in source["skills"]},
                             {"deleted/SKILL.md", "renamed/SKILL.md"})

    def test_explicit_source_and_legacy_stdout(self):
        with tempfile.TemporaryDirectory(prefix="online-skills-search-test-") as tmp:
            index = Path(tmp) / "index.json"
            def project(label, name, desc):
                return {"project": label, "aliases": [], "repositories": [{"repository": f"https://github.com/owner/{label}",
                        "snapshot_commit": "abc", "skills": [{"name": name, "path": f"{name}/SKILL.md", "description": desc}]}]}
            data = {"indexed_at_utc": "test", "projects": [project("gstack", "review", "Review diff \u2192 investigate \u2615"),
                                                           project("other", "receiving-code-review", "code review review review")]}
            index.write_text(json.dumps(data), encoding="utf-8")
            buffer = io.BytesIO()
            legacy_stdout = io.TextIOWrapper(buffer, encoding="cp1252", errors="strict")
            with contextlib.redirect_stdout(legacy_stdout):
                catalog.search("code review", index, 5, source="g stack")
            legacy_stdout.flush()
            found = json.loads(buffer.getvalue().decode("cp1252"))
            self.assertEqual(len(found["matches"]), 1)
            self.assertEqual(found["matches"][0]["project"], "gstack")
            self.assertIn("\u2615", found["matches"][0]["description"])
            data["projects"][0]["repositories"][0]["skills"].append(
                {"name": "plan-review", "path": "plan-review/SKILL.md", "description": "Review a plan"})
            index.write_text(json.dumps(data), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                catalog.search("review", index, 5, source="gstack")
            self.assertEqual(json.loads(out.getvalue())["matches"][0]["name"], "review")


if __name__ == "__main__":
    unittest.main()
