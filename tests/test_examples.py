"""Check the projects and evidence shipped in the repository walkthrough."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / 'plugin/skills/portable-project-memory/tools/check_index.py'


class ExampleTests(unittest.TestCase):
    def test_two_sizes(self):
        for name, events in (("small", 1), ("mature", 3)):
            with self.subTest(name=name):
                example = ROOT / "examples" / name
                run = subprocess.run([sys.executable, "-B", "-I", str(CHECK)], cwd=example,
                                     capture_output=True, text=True, timeout=10)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertNotIn("WARN", run.stdout)
                self.assertIn(f"events={events}", run.stdout)
                if name == "small":
                    self.assertIn("pages=2", run.stdout)

    def test_mature_fixture(self):
        example = ROOT / "examples/mature"
        fixture = example / "fixtures/blank.csv"
        lines = fixture.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[3:5], ["", "05,16"])
        hours = [int(line.split(",")[0]) for line in lines if line]
        self.assertEqual(hours, [1, 2, 3, 5, 6, 7, 8, 9, 10])
        count = subprocess.check_output([sys.executable, "-B", "-I", "scripts/count_rows.py",
                                         str(fixture)], cwd=example, text=True, timeout=10)
        self.assertEqual(count.strip(), "10")
