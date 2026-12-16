"""Run with Python 3.9+ to check the validator against disposable projects."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).resolve().parents[1] / "plugin" / "skills/portable-project-memory/tools/check_index.py"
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


class ProjectTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "sample project"
        self.layout = self.root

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
        return output

    def change(self, name, old, *invalid):
        original = (self.layout / name).read_text(encoding="utf-8")
        self.assertIn(old, original)
        for replacement in invalid:
            with self.subTest(page=name, replacement=replacement[:60]):
                self.write(name, original.replace(old, replacement, 1))
                self.check(False)
        self.write(name, original)


class CheckIndexTests(ProjectTest):
    def setUp(self):
        super().setUp()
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
        self.check(True, "--startup", "CLAUDE.md")
        self.write("CLAUDE.md", self.block.replace("on startup", "on explicit request"))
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

    def test_legacy_stale_warning(self):
        self.write(HOME, (self.root / HOME).read_text().replace("2026-12-15", "2026-12-14"))
        self.assertIn("newer than the Verified date", self.check(True))

    def test_history_can_reference_moved_project_evidence(self):
        evidence = self.root / "weather.py"
        self.write("weather.py", "pass\n")
        self.write(RECORD, ENTRY + "[Tested module](../../../weather.py)\n")
        self.assertNotIn("WARN", self.check(True))
        evidence.rename(self.root / "forecast.py")
        output = self.check(True)
        self.assertIn("WARN " + RECORD, output)
        self.assertIn("weather.py", output)
        self.change(RECORD, "../../../weather.py", "missing.md", "../../../../missing.py")
        self.write(HOME, (self.root / HOME).read_text() + "[Current](weather.py)\n")
        self.check(False)

    def test_startup_aliases_are_specific(self):
        other = self.root / "CLAUDE.md"
        try:
            other.symlink_to("AGENTS.md")
        except (OSError, NotImplementedError) as error:
            self.skipTest(str(error))
        self.assertIn("startup_blocks=1", self.check(True, "--startup", "CLAUDE.md"))
        other.unlink()
        self.startup.rename(other)
        self.startup.symlink_to("CLAUDE.md")
        self.check(True, "--startup", "AGENTS.md")
        self.write("CLAUDE.md", "Unrelated guidance\n")
        self.check(True)
        self.check(False, "--startup", "AGENTS.md")
        self.startup.unlink()
        self.startup.symlink_to("JOURNAL.md")
        self.check(False)
        self.startup.unlink()
        self.startup.symlink_to("../CLAUDE.md")
        self.check(False)


class CompactTests(ProjectTest):
    record = "journal/2026-12-15_0001_setup.md"
    context = CONTEXT.replace("memory:v2", "memory:v4").replace("## Index", "## Latest")
    backlink = "[Context](../CONTEXT.md)\n"

    def setUp(self):
        super().setUp()
        self.layout = self.root / "project-memory"
        self.write(self.record, ENTRY)
        self.write("CONTEXT.md", self.context + f"[Setup]({self.record})\n")

    def resources(self, *names):
        links = "".join(f"- [{name}]({name}/INDEX.md)\n" for name in names)
        self.write("CONTEXT.md", self.context + f"[Setup]({self.record})\n\n## Resources\n" + links)

    def test_two_file_default_and_optional_topic(self):
        self.assertIn("pages=2", self.check(True))
        self.write("decisions.md", "Keep input files small.\n")
        self.assertIn("pages=3", self.check(True))
        self.change("decisions.md", "Keep input files small.", "TBD", "[Missing](gone.md)")
        self.change("CONTEXT.md", "## Latest", "## Index")
        self.change("CONTEXT.md", "memory:v4", "memory:v2")
        self.change(self.record, "## Evidence", "## Examples")
        (self.root / "AGENTS.md").write_text(
            "<!-- project-memory:start -->\nRead project-memory/CONTEXT.md.\n"
            "<!-- project-memory:end -->\n", encoding="utf-8",
        )
        self.check(True, "--startup", "AGENTS.md")

    def test_knowledge_index_covers_existing_flat_topics(self):
        index = "knowledge/INDEX.md"
        self.resources("knowledge")
        self.write(index, self.backlink)
        self.check(False)
        links = self.backlink
        for topic in ("decisions", "lessons", "preferences", "references"):
            with self.subTest(topic=topic):
                self.write(topic + ".md", f"Notes about {topic} for the weather parser.\n")
                self.check(False)  # Topic saved before the index caught up.
                links += f"- [{topic}](../{topic}.md)\n"
                self.write(index, links)
                self.check(True)
        self.change(index, links, links + "[Again](../lessons.md)\n", links + "[Missing](../missing.md)\n")
        self.change(index, self.backlink, "", self.backlink * 2)

    def test_index_filename_alone_does_not_claim_an_existing_directory(self):
        for name, topic in (("knowledge", "lessons.md"), ("catalogue", "catalogue/tools.md")):
            with self.subTest(folder=name):
                self.write("CONTEXT.md", self.context + f"[Setup]({self.record})\n")
                index = f"{name}/INDEX.md"
                self.write(index, "Unrelated inventory with [its own link](outside.md).\n")
                self.assertIn("WARN", self.check(True))
                self.write(topic, "Check the row count.\n")
                page = "tools.md" if name == "catalogue" else "../lessons.md"
                link = f"[Notes]({page})\n"
                self.write(index, self.backlink + link)
                self.check(False)  # Backlink opts in, missing Resources link.
                self.resources(name)
                self.write(index, link)
                self.check(False)  # Resources opts in, missing backlink.
                self.write(index, self.backlink + link)
                self.check(True)
                (self.layout / index).unlink()
                (self.layout / topic).unlink()

    def test_resource_links_are_unique_within_resources(self):
        self.write("catalogue/tools.md", "Count the rows.\n")
        self.write("catalogue/INDEX.md", self.backlink + "[Tools](tools.md)\n")
        link = "[Tools](catalogue/INDEX.md)"
        context = self.context.replace("## Next", f"## Next\nConsult {link}.")
        self.write("CONTEXT.md", context + f"[Setup]({self.record})\n\n## Resources\n{link}\n")
        self.check(True)
        self.change("CONTEXT.md", f"## Resources\n{link}", "", f"## Resources\n{link}\n{link}")

    def test_misplaced_topic_is_reported_even_with_a_valid_flat_topic(self):
        self.resources("knowledge")
        self.write("lessons.md", "Check the row count.\n")
        self.write("knowledge/INDEX.md", self.backlink + "[Lessons](../lessons.md)\n")
        self.write("knowledge/decisions.md", "Use a stable sort.\n")
        self.assertIn("knowledge/decisions.md", self.check(False))

    def test_event_metadata_must_be_in_the_unfenced_header(self):
        marker = "<!-- event:setup-v2 -->"
        for fence in ("```markdown", "~~~md"):
            with self.subTest(fence=fence):
                example = f"{fence}\n<!-- event:example -->\n{fence[:3]}"
                self.write(self.record, ENTRY.replace(marker, example))
                self.check(False)
                self.write(self.record, ENTRY.replace(marker, marker + "\n" + example))
                self.check(True)
        self.write(self.record, ENTRY.replace(marker, "") + marker + "\n")
        self.check(False)

    def test_placeholders_in_prose_do_not_invalidate_a_record(self):
        for token in ("FIXME", "TBD", "YYYY-MM-DD"):
            with self.subTest(token=token):
                self.write(self.record, ENTRY + f"The fixture contained the literal {token}.\n")
                self.assertIn("WARN", self.check(True))
        self.change(self.record, "Keep this fixture as a control. It covers no timestamp errors.",
                    "The result is {{unknown}}.")
        self.write(self.record, ENTRY)
        self.write("lessons.md", "The old parser expected YYYY-MM-DD.\n")
        self.assertIn("WARN", self.check(True))
        self.change("lessons.md", "The old parser expected YYYY-MM-DD.", "TBD", "FIXME", "YYYY-MM-DD")

    def test_catalogue_with_either_or_both_pages(self):
        index = "catalogue/INDEX.md"
        tools, fixtures = "[Tools](tools.md)\n", "[Fixtures](fixtures.md)\n"
        for page in ("fixtures", "tools"):
            self.write(f"catalogue/{page}.md", "Sample parser notes.\n")
            self.assertIn("unindexed", self.check(True))  # Pre-existing v4.0 files stay optional.
            (self.layout / f"catalogue/{page}.md").unlink()
        self.write("catalogue/tools.md", "Check the row count.\n")
        self.resources("catalogue")
        self.check(False)  # Context points to a missing index.
        self.write(index, self.backlink + tools)
        self.check(True)
        self.write("catalogue/fixtures.md", "Small weather input.\n")
        self.check(False)
        self.write(index, self.backlink + tools + fixtures)
        self.check(True)
        self.change(index, tools, "", tools * 2)
        self.change("catalogue/tools.md", "Check the row count.", "# Tools", "[Input](absent.md)")
        (self.layout / "catalogue/tools.md").unlink()
        self.check(False)
        self.write(index, self.backlink + fixtures)
        self.check(True)
        (self.layout / "catalogue/fixtures.md").unlink()
        self.write(index, self.backlink)
        self.check(False)

    def test_both_indexes_keep_latest_independent(self):
        self.write("lessons.md", "Count blank rows.\n")
        self.write("knowledge/INDEX.md", self.backlink + "[Lessons](../lessons.md)\n")
        self.write("catalogue/fixtures.md", "Input with one blank row.\n")
        self.write("catalogue/INDEX.md", self.backlink + "[Fixtures](fixtures.md)\n")
        self.resources("knowledge", "catalogue")
        self.check(True)
        for name in ("knowledge", "catalogue"):
            link = f"- [{name}]({name}/INDEX.md)\n"
            self.change("CONTEXT.md", link, "", link * 2)
        self.change("CONTEXT.md", "## Resources", "", "## Other")
        self.write("journal/2026-12-15_0002_recheck.md", ENTRY.replace("setup-v2", "recheck"))
        self.check(False)

    def test_unrelated_catalogue_is_preserved(self):
        self.write("catalogue/tools.md", "Unrelated project file with [its own link](absent.md).")
        self.assertIn("unindexed", self.check(True))
        self.write("catalogue/INDEX.md", self.backlink + "[Tools](tools.md)\n")
        self.resources("catalogue")
        self.check(False)  # Once indexed, the broken link matters.

    def test_redirected_catalogue_page(self):
        self.resources("catalogue")
        self.write("catalogue/INDEX.md", self.backlink + "[Tools](tools.md)\n")
        self.write("other.md", "Existing tool instructions.\n")
        try:
            (self.layout / "catalogue/tools.md").symlink_to("../other.md")
        except (OSError, NotImplementedError) as error:
            self.skipTest(str(error))
        self.check(False)

    def test_mixed_layouts(self):
        for p in (self.root, self.layout):
            (p / HOME).write_text(CONTEXT, encoding="utf-8")
            self.assertIn("exactly one", self.check(False))
            (p / HOME).unlink()

    def test_interrupted_checkpoint_and_latest_link(self):
        second = "journal/2026-12-15_0002_re-check.md"
        self.write(second, ENTRY.replace("setup-v2", "recheck"))
        self.assertIn("newest record", self.check(False))
        self.write("CONTEXT.md", self.context + f"[Current]({second})\n")
        self.check(True)
        self.change("CONTEXT.md", f"[Current]({second})", f"[A]({second}) [B]({self.record})",
                    f"[A](./{second})", f"See {second}")
        self.write("journal/2026-12-16_0001_next.md", ENTRY.replace("setup-v2", "next"))
        self.assertIn("newest record", self.check(False))

    def test_duplicate_or_invalid_records(self):
        second = "journal/2026-12-15_0002_second.md"
        self.write("CONTEXT.md", self.context + f"[Latest]({second})\n")
        self.write(second, ENTRY)
        self.assertIn("duplicate event ID", self.check(False))
        self.write(second, ENTRY.replace("setup-v2", "second"))
        self.check(True)
        collision = "journal/2026-12-15_0001_other.md"
        self.write(collision, ENTRY.replace("setup-v2", "other"))
        output = self.check(False)
        self.assertIn(self.record, output)
        self.assertIn(collision, output)
        (self.layout / collision).unlink()
        for prefix in ("2026-12-15_0000", "2026-12-14_10", "2026-02-29_0001"):
            invalid = f"journal/{prefix}_other.md"
            self.write(invalid, ENTRY.replace("setup-v2", "other"))
            self.check(False)
            (self.layout / invalid).unlink()

    def test_missing_record(self):
        (self.layout / self.record).unlink()
        self.assertIn("journal must have records", self.check(False))

    def test_immutable_evidence_and_navigation(self):
        self.write(self.record, ENTRY + "[Module](../../src/moved.py)\n")
        self.assertIn("missing historical evidence", self.check(True))
        self.change(self.record, "../../src/moved.py", "../decisions.md", "../../../moved.py",
                    "../../missing/../../../moved.py")
        try:
            (self.root / "src").symlink_to("project-memory", target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest(str(error))
        self.check(False)


if __name__ == "__main__":
    unittest.main()
