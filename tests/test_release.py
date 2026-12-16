"""Offline checks using disposable distributions, without an npm installation."""
import json
import runpy
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path

release = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/check_release.py"))
package = release["PACKAGE"]
check = release["check"]


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dist = Path(temp.name)
        self.tag = package["build"](self.dist)
        self.archive = self.dist / f"{package['NAME']}-{self.tag[1:]}.tgz"
        self.stage = self.dist / "npm"
        self.pack()

    def pack(self):
        with tarfile.open(self.archive, "w:gz") as tar:
            for path in self.stage.rglob("*"):
                if path.is_file():
                    tar.add(path, arcname="package/" + path.relative_to(self.stage).as_posix())

    def test_release_tag_and_checksums(self):
        check(self.dist, self.tag)
        with self.assertRaisesRegex(ValueError, "Tag"):
            check(self.dist, self.tag + ".1")
        (self.dist / "SHA256SUMS").write_text("wrong\n", encoding="ascii")
        with self.assertRaisesRegex(ValueError, "SHA256SUMS"):
            check(self.dist, self.tag)

    def test_packed_files_must_match_checkout_even_if_staging_changed(self):
        manifest = self.stage / "package.json"
        original = manifest.read_bytes()
        data = json.loads(original)
        for name, value in (("name", "other"), ("version", "0.0.0")):
            manifest.write_text(json.dumps({**data, name: value}), encoding="utf-8")
            self.pack()
            with self.assertRaisesRegex(ValueError, "package.json"):
                check(self.dist, self.tag)
        (self.stage / "README.md").write_text("stale", encoding="utf-8")
        manifest.write_bytes(original)
        self.pack()
        with self.assertRaisesRegex(ValueError, "README.md"):
            check(self.dist, self.tag)

    def test_changed_plugin_payload(self):
        path = self.dist / f"{package['NAME']}-plugin.zip"
        with zipfile.ZipFile(path) as archive:
            files = [(member, archive.read(member)) for member in archive.infolist()]
        with zipfile.ZipFile(path, "w") as archive:
            for member, content in files:
                archive.writestr(member, b"{}" if member.filename == "plugin.json" else content)
        with self.assertRaisesRegex(ValueError, "plugin.json"):
            check(self.dist, self.tag)

    def test_extra_entries(self):
        (self.stage / "unlisted.md").write_text("private notes", encoding="utf-8")
        self.pack()
        with self.assertRaisesRegex(ValueError, "tgz.*extra"):
            check(self.dist, self.tag)
        with zipfile.ZipFile(self.dist / f"{package['NAME']}-skill.zip", "a") as archive:
            archive.writestr("extra.md", "unlisted")
        with self.assertRaisesRegex(ValueError, "zip.*extra"):
            check(self.dist, self.tag)

    def test_version_bump(self):
        bump = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/prepare_release.py"))["next_version"]
        self.assertEqual(bump("4.1.9", "patch"), "4.1.10")
        self.assertEqual(bump("4.1.9", "minor"), "4.2.0")
        self.assertEqual(bump("4.1.9", "major"), "5.0.0")
