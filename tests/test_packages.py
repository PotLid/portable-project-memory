"""Exercise the actual release layout and the example agents are told to follow."""
import hashlib
import json
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
package = runpy.run_path(str(ROOT / "scripts/package.py"))
SKILL = package["SKILL"]
NAME = SKILL.name


class PackageTests(unittest.TestCase):
    def test_stable_semver_only(self):
        tag = package["release_tag"]
        for version in ("0.1.0", "4.0.0", "4.10.21"):
            self.assertEqual(tag(version, "v" + version), "v" + version)
        for version in ("v4.0.0", "4", "4.1", "04.0.0", "4.01.2", "4.0.0-beta", "4.0.0+local"):
            with self.assertRaises(ValueError):
                tag(version)
        with self.assertRaises(ValueError):
            tag("4.1.0", "v4.0.1")

    def test_skill_routes_to_all_bundled_prompts(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        routes = re.findall(r"\]\(([A-Z]+\.md)\)", skill)
        guides = [name for name in package["FILES"] if name.endswith(".md") and name != "SKILL.md"]
        self.assertIn("ROLES.md", guides)
        self.assertCountEqual(routes, guides)

    def test_catalog_and_packages(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_bytes())
        entry, = catalog["plugins"]
        home = ROOT / entry["source"]["path"]
        manifest = json.loads((home / "plugin.json").read_bytes())
        self.assertEqual(entry["name"], NAME)
        self.assertEqual(home, SKILL.parents[1])
        self.assertIn("name: " + NAME, (SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines())
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            tag = package["build"](output)
            self.assertEqual(tag, "v" + manifest["version"])
            with zipfile.ZipFile(output / f"{NAME}-skill.zip") as skill, \
                    zipfile.ZipFile(output / f"{NAME}-plugin.zip") as plugin:
                self.assertEqual(json.loads(plugin.read("plugin.json")), manifest)
                self.assertIn("assets/logo.svg", plugin.namelist())
                npm = json.loads((output / "npm/package.json").read_bytes())
                self.assertEqual(npm["version"], manifest["version"])
                self.assertEqual(npm["name"], NAME)
                self.assertNotIn("scripts", npm)
                self.assertNotIn("dependencies", npm)
                self.assertCountEqual(npm["files"], plugin.namelist())
                for path in npm["files"]:
                    self.assertEqual((output / "npm" / path).read_bytes(), plugin.read(path))
                self.assertEqual(plugin.read("LICENSE"), skill.read(f"{NAME}/LICENSE"))
                for file in SKILL.rglob("*"):
                    if file.is_file() and not any(s.startswith(".") or s == "__pycache__"
                                                  for s in file.relative_to(SKILL).parts):
                        rel = file.relative_to(SKILL.parent).as_posix()
                        self.assertEqual(skill.read(rel), file.read_bytes())
                        self.assertEqual(plugin.read("skills/" + rel), file.read_bytes())
                self.assertFalse(any("tests/" in path or ".git" in path for path in plugin.namelist()))
            sums = (output / "SHA256SUMS").read_bytes()
            for line in sums.decode().splitlines():
                digest, filename = line.split()
                self.assertEqual(digest, hashlib.sha256((output / filename).read_bytes()).hexdigest())
            package["build"](output, tag)
            self.assertEqual(sums, (output / "SHA256SUMS").read_bytes())

    def test_setup_example_is_a_complete_project(self):
        setup = (SKILL / "SETUP.md").read_text(encoding="utf-8")
        record, context, startup = re.findall(r"```markdown\n(.*?)```", setup, re.S)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            memory = root / "project-memory"
            (memory / "journal").mkdir(parents=True)
            (memory / "CONTEXT.md").write_text(context, encoding="utf-8")
            (memory / "journal/2026-12-16_0001_setup.md").write_text(record, encoding="utf-8")
            (root / "AGENTS.md").write_text(startup, encoding="utf-8")
            run = subprocess.run([sys.executable, "-I", "-B", str(SKILL / "tools/check_index.py"),
                                  "--startup", "AGENTS.md"], cwd=root, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("pages=2 | events=1 | startup_blocks=1", run.stdout)

            guide = (SKILL / "INDEXES.md").read_text(encoding="utf-8")
            knowledge, catalogue, lifecycle, resources = re.findall(r"```markdown\n(.*?)```", guide, re.S)
            for name, contents in {
                "knowledge/INDEX.md": knowledge,
                "catalogue/INDEX.md": catalogue,
                "decisions.md": "Keep empty rows to preserve source row numbers.",
                "journal/2026-12-16_0002_parser-pause.md": record.replace("initial-setup", "pause"),
                "lessons.md": lifecycle,
                "catalogue/tools.md": "Row counter. Reads a CSV and prints its row count.",
                "catalogue/fixtures.md": "Synthetic blank.csv contains ten rows.",
                "CONTEXT.md": context.replace("0001_setup", "0002_parser-pause") + "\n" + resources,
            }.items():
                page = memory / name
                page.parent.mkdir(exist_ok=True)
                page.write_text(contents, encoding="utf-8")
            indexed = subprocess.run(run.args, cwd=root, capture_output=True, text=True)
            self.assertEqual(indexed.returncode, 0, indexed.stderr)
            self.assertIn("pages=9 | events=2 | startup_blocks=1", indexed.stdout)
