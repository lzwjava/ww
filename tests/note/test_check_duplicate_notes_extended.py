import os
import tempfile
import shutil
import unittest

os.environ.setdefault("OPENROUTER_API_KEY", "test-fake-key")


class TestAreNotesQuickSimilarExtended(unittest.TestCase):
    """Extended tests for _are_notes_quick_similar beyond what's in the base test file."""

    def setUp(self):
        from ww.note.check_duplicate_notes import _are_notes_quick_similar

        self.func = _are_notes_quick_similar

    def test_identical_short_strings(self):
        self.assertTrue(self.func("hello world", "hello world"))

    def test_different_short_strings(self):
        self.assertFalse(self.func("hello", "world"))

    def test_identical_long_strings_with_matching_prefix(self):
        # 500+ chars, all matching
        content = "x" * 600
        self.assertTrue(self.func(content, content))

    def test_long_strings_with_minor_differences(self):
        # Nearly identical: 500+ chars with < 50 different in first 500
        base = "a" * 500
        modified = "a" * 460 + "b" * 40  # 40 diffs out of 500 → 460 matches ≥ 450
        # But lengths must also be within 5%
        self.assertTrue(self.func(base, modified))

    def test_long_strings_with_many_differences(self):
        base = "a" * 500
        modified = (
            "a" * 200 + "b" * 100 + "a" * 200
        )  # different middle, same first/last 200
        # First 200 match, last 200 match → detected as duplicate
        self.assertTrue(self.func(base, modified))

    def test_different_first_and_last_chars_returns_false(self):
        content1 = "a" * 250 + "x" * 250
        content2 = "b" * 250 + "y" * 250
        self.assertFalse(self.func(content1, content2))

    def test_length_difference_exceeds_5_percent(self):
        # Even if first 500 match, if lengths differ > 5%, should fail
        content1 = "a" * 1000
        content2 = "a" * 900  # diff = 100/1000 = 10% > 5%
        self.assertFalse(self.func(content1, content2))

    def test_length_difference_within_5_percent(self):
        content1 = "a" * 500
        content2 = "a" * 480  # diff = 20/500 = 4% ≤ 5%
        # But content2 is only 480 < 500, so first500_2 is 480 chars
        # len(first500_2) = 480 >= 250, so it enters the long path
        self.assertTrue(self.func(content1, content2))

    def test_content_with_frontmatter_like_structure(self):
        content = "---\ntitle: Test\n---\nBody content here."
        self.assertTrue(self.func(content, content))

    def test_none_like_empty(self):
        self.assertFalse(self.func("", "anything"))
        self.assertFalse(self.func("anything", ""))

    def test_whitespace_only_content(self):
        self.assertTrue(self.func("   ", "   "))
        self.assertFalse(self.func("   ", "abc"))


class TestExtractContentWithoutFrontmatterExtended(unittest.TestCase):
    """Extended tests for _extract_content_without_frontmatter."""

    def setUp(self):
        from ww.note.check_duplicate_notes import _extract_content_without_frontmatter

        self.func = _extract_content_without_frontmatter
        self.tmpdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def test_file_with_full_frontmatter(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\ntitle: Hello\ndate: 2026-01-01\n---\n\nThe actual content.")
        result = self.func(fp)
        self.assertEqual(result, "The actual content.")

    def test_file_with_no_frontmatter(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("Just some plain text content.")
        result = self.func(fp)
        self.assertEqual(result, "Just some plain text content.")

    def test_file_with_only_one_separator(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\nPartial frontmatter")
        result = self.func(fp)
        # Only one ---, so sections < 3, returns full content stripped
        self.assertEqual(result, "---\nPartial frontmatter")

    def test_file_with_two_separators(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\ntitle: Test\n---")
        result = self.func(fp)
        # Three sections: ["", "title: Test\n", ""]
        self.assertEqual(result, "")

    def test_empty_file(self):
        fp = os.path.join(self.tmpdir, "empty.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("")
        result = self.func(fp)
        self.assertEqual(result, "")

    def test_nonexistent_file_returns_empty(self):
        result = self.func("/nonexistent/path/file.md")
        self.assertEqual(result, "")

    def test_frontmatter_with_extra_dashes_in_body(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\ntitle: Test\n---\nContent with --- inside.")
        result = self.func(fp)
        self.assertEqual(result, "Content with --- inside.")

    def test_utf8_content(self):
        fp = os.path.join(self.tmpdir, "note.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\ntitle: 测试\n---\n这是中文内容。")
        result = self.func(fp)
        self.assertEqual(result, "这是中文内容。")

    def test_multiline_frontmatter(self):
        fp = os.path.join(self.tmpdir, "note.md")
        content = "---\ntitle: Multi\nauthor: Test\ntags: [a, b]\n---\n\nLine 1\nLine 2\nLine 3"
        with open(fp, "w", encoding="utf-8") as f:
            f.write(content)
        result = self.func(fp)
        self.assertEqual(result, "Line 1\nLine 2\nLine 3")


if __name__ == "__main__":
    unittest.main()


class TestWhitespaceNormalizedDuplicates(unittest.TestCase):
    """Regression: raw queue input vs post-processed note on disk.

    The queue stores LLM output with trailing double-spaces, extra blank lines
    and "Answer: " spacing; the file on disk has been normalized by the
    pipeline and pre-commit hooks. Those differences used to shift every
    character and hide the duplicate until the pre-commit hook failed the
    commit *after* the note had been written.
    """

    RAW = (
        "Question: In Hong Kong, what platforms are similar?\n\n"
        "Answer: \n\n"
        + "A long answer paragraph with details. "
        * 40
        + "\n\n| Platform | Base |\n|---|---|\n| SleekFlow | Hong Kong |  \n"
        "\nReferences:  \n- https://example.com/a  \n"
    )

    PROCESSED = (
        "Question: In Hong Kong, what platforms are similar?\n\n"
        "Answer:\n\n"
        + "A long answer paragraph with details. "
        * 40
        + "\n\n| Platform | Base |\n| --- | --- |\n| SleekFlow | Hong Kong |\n"
        "\nReferences:\n- https://example.com/a\n"
    )

    def test_whitespace_and_table_padding_ignored(self):
        self.assertTrue(self.func_call(self.RAW, self.PROCESSED))
        self.assertTrue(self.func_call(self.RAW, self.RAW))

    @staticmethod
    def func_call(a, b):
        from ww.note.check_duplicate_notes import _are_notes_quick_similar

        return _are_notes_quick_similar(a, b)

    def test_genuinely_different_notes_not_duplicates(self):
        from ww.note.check_duplicate_notes import _are_notes_quick_similar

        other = self.PROCESSED.replace("Hong Kong", "Singapore").replace(
            "SleekFlow", "DifferentPlatform"
        )
        self.assertFalse(_are_notes_quick_similar(other, self.PROCESSED))

    def test_find_duplicate_note_normalizes_whitespace(self):
        import shutil
        import tempfile

        from ww.note.check_duplicate_notes import find_duplicate_note

        tmpdir = tempfile.mkdtemp()
        try:
            note_path = os.path.join(tmpdir, "2026-12-02-hk-platforms-en.md")
            with open(note_path, "w", encoding="utf-8") as f:
                f.write("---\ntitle: HK\n---\n\n" + self.PROCESSED)
            found = find_duplicate_note(self.RAW, notes_dir=tmpdir)
            self.assertIsNotNone(found)
            self.assertEqual(found.name, "2026-12-02-hk-platforms-en.md")
            # Unrelated content is not flagged.
            self.assertIsNone(
                find_duplicate_note(
                    "Totally different content. " * 30, notes_dir=tmpdir
                )
            )
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)
