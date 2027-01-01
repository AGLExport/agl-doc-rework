"""Regression tests for the documentation structure check."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from validate_structure import validate


class StructureTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.home = self.docs / "index.md"
        self.home.write_text("# Home\n\n## Contents\n")
        (self.docs / "help.md").write_text("# Help\n")
        self.nav = "nav: [index.md, help.md]\n"
        self.config = self.root / "mkdocs.yml"
        self.spec = self.root / "structure.yml"
        self.config.write_text("site_name: Test\nvalidation:\n  nav: {}\n")
        self.spec.write_text(self.nav + 'headings:\n  index.md: ["# Home", "## Contents"]\n  help.md: ["# Help"]\n')

    def test_code_examples(self):
        with self.home.open("a") as f:
            f.write("\n```markdown\n# Example\n```\n\n~~~bash\n## Comment\n~~~\n")
        self.assertEqual(validate(self.root), [])

    def test_missing_and_extra_pages(self):
        self.home.rename(self.docs / "extra.md")
        errors = "\n".join(validate(self.root))
        self.assertIn("index.md: file missing", errors)
        self.assertIn("extra.md: expected one nav entry", errors)

    def test_reject_second_navigation(self):
        self.config.write_text("nav: [help.md, index.md]\n")
        self.assertIn("mkdocs.yml", validate(self.root)[0])

    def test_duplicate_page(self):
        self.spec.write_text(self.spec.read_text().replace("[index.md,", "[index.md, index.md,"))
        self.assertIn("found 2", validate(self.root)[0])

    def test_unrestricted_subheadings(self):
        self.home.write_text("# Home\n### First\n## Contents\n#### More\n##### Details\n###### Notes\n")
        self.assertEqual(validate(self.root), [])
        self.spec.write_text(self.spec.read_text().replace('"## Contents"', '"## Contents", "### Old"'))
        self.assertEqual(validate(self.root), [])

    def test_subsection_starts_with_h2(self):
        self.spec.write_text(self.spec.read_text().replace('"# Help"', '"## Help"'))
        page = self.docs / "help.md"
        page.write_text("## Help\n\n### Tips\n")
        self.assertEqual(validate(self.root), [])
        page.write_text("# Help\n")
        self.assertTrue(validate(self.root))

    def test_heading_changes(self):
        for text in ["# Home\n", "# Home\n### Contents", "## Contents\n# Home",
                     "# Home\n## New", "# Home\n# Contents"]:
            with self.subTest(text=text):
                self.home.write_text(text)
                self.assertTrue(validate(self.root))


if __name__ == "__main__":
    unittest.main()
