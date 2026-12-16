"""Task handoffs share one project journal and keep their own resume points."""
from test_check_index import CONTEXT, ENTRY, ProjectTest


class TaskHandoffTests(ProjectTest):
    context = CONTEXT.replace("memory:v2", "memory:v4").replace("## Index", "## Latest")
    marker = "<!-- portable-project-memory:task-v1 -->"
    pause = "Repeat the empty-field check with the second fixture."

    def setUp(self):
        super().setUp()
        self.layout = self.root / "project-memory"
        self.initial = self.record(1)

    def record(self, sequence, task=None):
        filename = f"2026-12-15_{sequence:04d}_check.md"
        entry = ENTRY.replace("setup-v2", f"event-{sequence}")
        if task:
            entry = entry.replace(" -->", f" -->\n<!-- task:{task} -->", 1)
        self.write(f"journal/{filename}", entry)
        self.write("CONTEXT.md", self.context + f"[Last change](journal/{filename})\n")
        return filename

    def handoff(self, task, latest):
        body = self.context.replace("<!-- portable-project-memory:v4 -->", self.marker)
        body = body.replace("## Project", f"## Task\n{task}\n\n## Project")
        link = f"[Evidence](../journal/{latest})" if latest else "None"
        page = f"tasks/{task}.md"
        self.write(page, body + link + "\n")
        return page

    def test_switch_back_to_paused_task(self):
        first = self.record(2, "PR-12_A")
        page = self.handoff("PR-12_A", first)
        self.check(True)
        paused = (self.layout / page).read_text().replace("Run the fixture without a timestamp.", self.pause)
        self.write(page, paused)
        second = self.record(3, "B")
        self.handoff("B", second)
        self.check(True)
        context = self.context.replace("## Project", "## Task\nPR-12_A\n\n## Project")
        self.write("CONTEXT.md", context + f"[Last change](journal/{second})\n")
        self.check(True)
        self.assertIn(self.pause, (self.layout / page).read_text())
        self.change("CONTEXT.md", second, first)  # Global Latest still points to B.

    def test_task_without_events(self):
        page = self.handoff("A", None)
        self.check(True)
        other = self.record(2, "B")
        self.check(True)  # B has a tagged event but no task page.
        self.handoff("A", other)
        self.check(False)
        self.handoff("A", None)
        self.change(page, "## Task\nA", "## Task\nB", "## Other\nA")

    def test_task_requires_valid_id_and_complete_handoff(self):
        self.handoff("A_", None)
        self.check(False)
        (self.layout / "tasks/A_.md").unlink()
        page = self.handoff("A", None)
        self.change(page, "## Next", "## Notes")
        self.change(page, "2026-12-15", "2026-02-29")

    def test_latest_must_be_newest_for_that_task(self):
        first = self.record(2, "A")
        latest = self.record(3, "A")
        other = self.record(4, "B")
        page = self.handoff("A", latest)
        self.check(True)
        self.change(page, latest, first, other, self.initial)
        self.handoff("A", None)
        self.check(False)

    def test_legacy_record_is_accepted_with_warning(self):
        self.handoff("legacy", self.initial)
        self.assertIn("WARN", self.check(True))

    def test_case_conflict_between_task_records_and_context(self):
        first = self.record(2, "PR-12")
        self.handoff("PR-12", first)
        self.record(3, "pr-12")
        self.check(False)
        self.record(3, "PR-12")
        self.handoff("PR-12", "2026-12-15_0003_check.md")
        self.check(True)
        self.write("CONTEXT.md", (self.layout / "CONTEXT.md").read_text() + "\n## Task\npr-12\n")
        self.check(False)

    def test_linked_page_must_be_marked(self):
        page = self.handoff("A", None)
        self.write("CONTEXT.md", (self.layout / "CONTEXT.md").read_text() +
                   "\n## Resources\n[Paused](tasks/A.md)\n")
        self.check(True)
        self.write(page, "")
        self.assertIn("tasks/A.md", self.check(False))

    def test_unrelated_tasks_file_is_preserved(self):
        self.write("tasks", "Existing content")
        self.assertIn("WARN", self.check(True))

    def test_unmarked_files_are_not_claimed(self):
        text = "Other notes with a [missing reference](elsewhere.md).\n"
        self.write("tasks/A.md", text)
        self.check(True)
        self.assertEqual((self.layout / "tasks/A.md").read_text(), text)
