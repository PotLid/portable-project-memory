"""Run with Python 3.9+ to check the validator against disposable projects."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).resolve().with_name("check_index.py")
HOME = "CONTEXT_INDEX.md"
RECORD = "memory/journal/records/2026-12-15_setup.md"
TOPICS = {
    "journal": ("records/2026-12-15_setup.md",),
    "knowledge": ("decisions.md", "lessons.md", "user-rules.md"),
    "catalogue": ("fixtures.md", "tools.md"),
    "references": (),
}
CONTEXT = """<!-- portable-project-memory:v2 -->
# Sample project

## Project
A command-line parser for synthetic weather reports.

## Verified
2026-12-15

## Scope
Revision abc1234, worktree main, no uncommitted changes.

## Objective
Check how the parser handles blank fields.

## Result
The sample report passed the parser checks.

## Open
Missing timestamps remain untested.

## Next
Run the fixture without a timestamp.

## Index
"""
ENTRY = """# Set up the parser guide
<!-- event:setup-v2 -->

## Evidence
The sample parser accepted a blank field in the local fixture.

## Decision and limits
Keep this fixture as a control. It covers no timestamp errors.
"""


class CheckIndexTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "sample project"
        self.layout = self.root
        self.write(HOME, CONTEXT + "".join(
            f"- [{name}](memory/{name}/INDEX.md)\n" for name in TOPICS
        ) + "- [Maintenance](memory/README.md)\n")
        self.write("JOURNAL.md", "[Journal](memory/journal/INDEX.md)\n")
        self.write("memory/README.md", "Update the topic indexes after each milestone.\n")
        for name, pages in TOPICS.items():
            links = "[Project context](../../CONTEXT_INDEX.md)\n"
            for page in pages:
                links += f"- [{Path(page).stem}]({page})\n"
                self.write(f"memory/{name}/{page}", "No verified entries yet\n")
            self.write(f"memory/{name}/INDEX.md", links)
        self.write(RECORD, ENTRY)
        self.startup = self.root / "AGENTS.md"
        self.block = ("<!-- project-memory:start -->\n"
                      "Read CONTEXT_INDEX.md on startup and memory/README.md before saving.\n"
                      "<!-- project-memory:end -->\n")
        self.startup.write_text(self.block, encoding="utf-8")

    def write(self, name, text):
        path = self.layout / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def check(self, valid, *args):
        run = subprocess.run(
            [sys.executable, "-I", "-B", str(CHECKER), *args],
            cwd=self.root, capture_output=True, text=True, timeout=15,
        )
        output = run.stdout + run.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(run.returncode == 0, valid, output)

    def change(self, name, old, *invalid):
        original = (self.layout / name).read_text(encoding="utf-8")
        self.assertIn(old, original)
        for replacement in invalid:
            with self.subTest(page=name, replacement=replacement[:60]):
                self.write(name, original.replace(old, replacement, 1))
                self.check(False)
        self.write(name, original)

    def test_repeatable_read_only(self):
        def snapshot():
            return {p: (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                    for p in self.root.rglob("*")}
        before = snapshot()
        self.check(True)
        self.check(True, "--startup", "AGENTS.md")
        self.assertEqual(before, snapshot())

    def test_fallback_requires_a_unique_marker_and_matching_startup(self):
        self.layout = self.root / "project-memory"
        self.layout.mkdir()
        for name in (HOME, "JOURNAL.md", "memory"):
            (self.root / name).rename(self.layout / name)
        home = self.root / HOME
        home.write_text("# Unrelated notes\n", encoding="utf-8")
        self.check(False)  # Existing startup block still points to the unrelated root file.
        self.startup.unlink()
        self.check(True)
        self.check(False, "--startup", "AGENTS.md")
        block = self.block.replace(HOME, "project-memory/" + HOME)
        self.startup.write_text(block.replace("and memory/", "and project-memory/memory/"),
                                encoding="utf-8")
        self.check(True, "--startup", "AGENTS.md")
        home.write_bytes((self.layout / HOME).read_bytes())
        self.check(False)

    def test_startup_blocks(self):
        for text in ("# Instructions\n", self.block * 2, self.block.split("<!-- project-memory:end")[0]):
            with self.subTest(text=text[:40]):
                self.write("AGENTS.md", text)
                self.check(False, "--startup", "AGENTS.md")

    def test_context(self):
        self.change(HOME, "2026-12-15", "2026-02-29", "2026-13-01", "2026-12-15 extra")
        self.change(HOME, "## Objective", "## Result", "## Other")
        self.change(HOME, "Check how the parser handles blank fields.", "", "{{objective}}", "word " * 301)

    def test_records(self):
        self.change(RECORD, "## Evidence", "## Notes")
        self.change(RECORD, "<!-- event:setup-v2 -->", "")
        previous = "records/2026-12-14_initial.md"
        index = self.root / "memory/journal/INDEX.md"
        with index.open("a", encoding="utf-8") as file:
            file.write(f"- [Initial report]({previous})\n")
        self.write("memory/journal/" + previous, ENTRY.replace("setup-v2", "initial-v2"))
        self.check(True)
        self.change("memory/journal/" + previous, "initial-v2", "setup-v2")

    def test_topic_coverage(self):
        link = "[lessons](lessons.md)"
        self.change("memory/knowledge/INDEX.md", link, "", link + "\n- " + link,
                    f"`{link}`", f"\n```md\n{link}\n```", f"\n~~~\n{link}\n~~~")
        self.change("memory/knowledge/lessons.md", "No verified entries yet", "  ", "# Lessons\n")
        self.change(HOME, "memory/README.md", "memory/readme.md", "memory/missing.md")

    def test_parentheses(self):
        self.write("memory/references/report (v1).md", "The first report defines the column order.\n")
        for target in ("report%20(v1).md", "report%20%28v1%29.md"):
            with self.subTest(target=target):
                self.write("memory/references/INDEX.md",
                           f"[Project context](../../CONTEXT_INDEX.md)\n- [Report]({target})\n")
                self.check(True)

    def test_escape_to_existing_file(self):
        outside = self.root.parent / "outside.md"
        outside.write_text("This page is outside the project.\n", encoding="utf-8")
        self.change(HOME, "## Index", "## Index\n[Outside](../outside.md)",
                    "## Index\n[Outside](%2e%2e/outside.md)")

    def test_unfilled_guide_and_record(self):
        self.change("memory/README.md", "Update the topic indexes after each milestone.",
                    "  ", "# Guide", "TBD")
        self.change(RECORD, "Set up the parser guide", "Outcome in a few words")
        self.change(RECORD, "The sample parser accepted a blank field in the local fixture.", "")
        self.change(HOME, "<!-- portable-project-memory:v2 -->", "")

    def test_unindexed_topic_and_multiple_startup_files(self):
        self.write("CLAUDE.md", self.block)
        self.check(False)
        (self.root / "CLAUDE.md").unlink()
        self.write("memory/orphan.md", "Quarantined note.")
        self.check(False)

    def test_order_and_record_name(self):
        journal = "memory/journal/INDEX.md"
        index = (self.root / journal).read_text(encoding="utf-8")
        extra = ENTRY.replace("setup-v2", "new-finding")
        for date in ("2026-12-16", "2026-02-29"):
            record = "records/" + date + "_other.md"
            self.write(journal, index + f"- [Other]({record})\n")
            self.write("memory/journal/" + record, extra)
            self.check(False)
            (self.root / "memory/journal" / record).unlink()

    def test_comment_or_fenced_link_does_not_count(self):
        link = "[lessons](lessons.md)"
        self.change("memory/knowledge/INDEX.md", link, f"<!-- {link} -->", f"\n````\n```\n{link}\n````")

    def test_fallback_local_evidence(self):
        self.layout = self.root / "project-memory"
        self.layout.mkdir()
        for name in (HOME, "JOURNAL.md", "memory"):
            (self.root / name).rename(self.layout / name)
        self.startup.unlink()
        (self.root / "README.md").write_text("Project overview.", encoding="utf-8")
        self.write("memory/references/INDEX.md",
                   "[Project context](../../CONTEXT_INDEX.md)\n[Source](../../../README.md)\n")
        self.check(True)

    def test_redirected_topic(self):
        page = self.root / "memory/knowledge/lessons.md"
        outside = self.root.parent / "outside.md"
        page.rename(outside)
        try:
            page.symlink_to(outside)
        except (OSError, NotImplementedError) as error:
            self.skipTest(str(error))
        self.check(False)


if __name__ == "__main__":
    unittest.main()
