"""Optional knowledge metadata across portable v4 topics and catalogue pages."""
from test_check_index import CONTEXT, ENTRY, ProjectTest


def topic(key, status="active", replacement=None):
    # The fields can appear in any order.
    text = (f"## Parser rule {key}\n<!-- knowledge:{key} -->\n"
            "- Source — Fixture revision 3\n"
            "- Verified — 2026-12-15\n"
            f"- Status — {status}\n"
            "- Scope — Weather reports\n")
    if replacement:
        text += f"- Replaced by — {replacement}\n"
    return text + "\n"


class LifecycleTests(ProjectTest):
    def setUp(self):
        super().setUp()
        self.layout = self.root / "project-memory"
        record = "journal/2026-12-15_0001_setup.md"
        self.context = CONTEXT.replace("memory:v2", "memory:v4").replace("## Index", "## Latest")
        self.context += f"[Setup]({record})\n"
        self.write(record, ENTRY)
        self.write("CONTEXT.md", self.context)

    def test_unmarked_prose_and_fenced_examples_are_ignored(self):
        legacy = "# Existing notes\n## Earlier decision\n- Status — tentative\nPreserve blank rows.\n"
        for fence in ("```", "~~~"):
            with self.subTest(fence=fence):
                sample = f"{fence}markdown\n{topic('sample', 'invalid')}{fence}\n"
                self.write("lessons.md", legacy + sample + topic("sample"))
                self.check(True)

    def test_required_fields_and_format(self):
        page = "preferences.md"
        self.write(page, topic("parser-1.v2_a"))
        self.check(True)
        self.change(page, "parser-1.v2_a -->", "Bad -->", "-invalid -->", "two words -->")
        self.change(page, "- Status — active", "", "- Status — unknown")
        self.change(page, "- Scope — Weather reports", "", "- Scope — ")
        self.change(page, "- Source — Fixture revision 3", "", "- Source — ")
        self.change(page, "- Verified — 2026-12-15", "", "- Verified — 2026-02-29",
                    "- Verified — 15/12/2026")

    def test_replacement_chains_can_end_active_or_deprecated(self):
        self.write("decisions.md", topic("first", "superseded", "second") +
                   topic("second", "superseded", "third"))
        for terminal in ("active", "deprecated"):
            with self.subTest(terminal=terminal):
                self.write("lessons.md", topic("third", terminal))
                self.check(True)

    def test_replacement_must_resolve_without_cycles(self):
        self.write("decisions.md", topic("first", "superseded", "second"))
        self.write("references.md", topic("second", "superseded", "third"))
        self.check(False)  # Missing target.
        for key in ("first", "third"):
            with self.subTest(target=key):
                self.write("lessons.md", topic("third", "superseded", key))
                self.check(False)

    def test_only_superseded_entries_require_and_allow_replacements(self):
        self.write("references.md", topic("new"))
        self.write("decisions.md", topic("old", "superseded"))
        self.check(False)
        for status in ("active", "deprecated"):
            with self.subTest(status=status):
                self.write("decisions.md", topic("old", status, "new"))
                self.check(False)

    def test_ids_are_unique_across_topics_and_catalogue_entries(self):
        self.write("CONTEXT.md", self.context + "\n## Resources\n[Catalogue](catalogue/INDEX.md)\n")
        self.write("catalogue/INDEX.md", "[Context](../CONTEXT.md)\n[Tools](tools.md)\n"
                   "[Fixtures](fixtures.md)\n")
        self.write("lessons.md", topic("old", "superseded", "counter"))
        self.write("catalogue/tools.md", topic("counter"))
        self.write("catalogue/fixtures.md", topic("blank-row"))
        self.check(True)
        self.write("catalogue/fixtures.md", topic("old"))
        self.check(False)
        self.write("catalogue/fixtures.md", topic("blank-row"))
        self.write("preferences.md", topic("counter"))
        self.check(False)
