"""Offline installer checks. Only synthetic archives and temporary destinations."""
import hashlib
import io
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tarfile
import tempfile
import unittest
import zipfile


TOOLS = Path(__file__).resolve().parents[1] / "plugin" / "skills" / "portable-project-memory" / "tools"
SYSTEM = platform.system().lower()
VERSION = "9.8.7"  # Prove a checksum entry alone can enable another release.
PAYLOAD = b"synthetic CLI fixture"


class PinTests(unittest.TestCase):
    def test_each_release_covers_each_platform_once(self):
        releases = {}
        for line in (TOOLS / "beads.sha256").read_text(encoding="ascii").splitlines():
            self.assertRegex(line, r"^[0-9a-f]{64}  beads_[0-9]+\.[0-9]+\.[0-9]+_")
            _, version, asset = line.split("_", 2)
            releases.setdefault(version, []).append(asset)
        self.assertTrue(releases)
        platforms = [f"{system}_{cpu}.{suffix}" for cpu in ("amd64", "arm64")
                     for system, suffix in (("darwin", "tar.gz"), ("linux", "tar.gz"), ("windows", "zip"))]
        for version, assets in releases.items():
            self.assertCountEqual(assets, platforms, version)


@unittest.skipUnless(SYSTEM in {"windows", "darwin", "linux"}, "Unsupported installer OS")
class InstallerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="Beads test ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.bin = self.root / "local bin"
        self.env = os.environ.copy()
        if SYSTEM == "windows":
            shell = shutil.which("pwsh") or shutil.which("powershell")
            self.assertIsNotNone(shell, "Windows installer tests need PowerShell")
            self.env["PATH"] = str(Path(os.environ["SystemRoot"]) / "System32")
            cpu = self.env.get("PROCESSOR_ARCHITEW6432") or self.env["PROCESSOR_ARCHITECTURE"]
            self.target = self.bin / "bd.exe"
            script = "install-bd.ps1"
            self.command = [shell, "-NoProfile", "-NonInteractive", "-File", script,
                            "-BinDirectory", str(self.bin), "-OfflineDirectory", str(self.root), "-Version"]
            self.archive = self.root / f"beads_{VERSION}_windows_{cpu.lower()}.zip"
            with zipfile.ZipFile(self.archive, "w") as archive:
                archive.writestr("bd.exe", PAYLOAD)
        else:
            self.env.update(PATH=os.defpath, HOME=str(self.root), PPM_BIN=str(self.bin))
            machine = os.uname().machine
            cpu = {"x86_64": "amd64", "aarch64": "arm64"}.get(machine, machine)
            self.target = self.bin / "bd"
            script = "install-bd.sh"
            self.command = ["sh", script]
            self.archive = self.root / f"beads_{VERSION}_{SYSTEM}_{cpu}.tar.gz"
            with tarfile.open(self.archive, "w:gz") as archive:
                member = tarfile.TarInfo("./bd" if SYSTEM == "darwin" else "bd")
                member.size = len(PAYLOAD)
                archive.addfile(member, io.BytesIO(PAYLOAD))
        shutil.copyfile(TOOLS / script, self.root / script)
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        self.pins = self.root / "beads.sha256"
        self.pins.write_text(f"{digest}  {self.archive.name}\n", encoding="ascii")

    def install(self, version=VERSION, *, success=False):
        command = self.command + [version]
        if SYSTEM != "windows":
            command.append(str(self.root))
        run = subprocess.run(command, cwd=self.root, env=self.env, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, errors="replace", timeout=30)
        self.assertEqual(run.returncode == 0, success, run.stdout)
        self.assertEqual(list(self.bin.glob(".bd-*")), [])
        return run.stdout

    def test_install_and_refuse_to_overwrite(self):
        self.install(success=True)
        self.assertEqual(self.target.read_bytes(), PAYLOAD)
        self.target.write_bytes(b"existing")
        self.install()
        self.assertEqual(self.target.read_bytes(), b"existing")

    def test_skip_existing_cli_on_path(self):
        existing = self.root / self.target.name
        existing.write_bytes(PAYLOAD)
        existing.chmod(0o755)
        self.env["PATH"] = str(self.root) + os.pathsep + self.env["PATH"]
        self.assertIn("Left unchanged", self.install(success=True))
        self.assertFalse(self.target.exists())

    def test_corrupt_archive(self):
        self.archive.write_bytes(b"changed")
        self.assertIn("SHA-256 mismatch", self.install())
        self.assertFalse(self.target.exists())

    def test_require_one_matching_pin(self):
        self.install("9.8.8")
        original = self.pins.read_text(encoding="ascii")
        self.pins.write_text(original.replace(VERSION, "latest"), encoding="ascii")
        self.install("latest")
        self.pins.write_text(original * 2, encoding="ascii")
        self.install()
        self.assertFalse(self.bin.exists())
