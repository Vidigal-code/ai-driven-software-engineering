"""Regression tests for the project documentation validator."""

import importlib.util
import shutil
import unittest
from pathlib import Path
from tempfile import gettempdir, mkdtemp
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "validate_project", Path(__file__).with_name("validate-project.py")
)
if spec is None or spec.loader is None:
    raise RuntimeError("Unable to load project validator")
validate_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_project)


class DocumentationValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(mkdtemp(prefix="library-docs-test-"))
        self.addCleanup(self.cleanup_root)
        (self.root / "specs").mkdir()
        root_patch = patch.object(validate_project, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def cleanup_root(self) -> None:
        root = self.root.resolve()
        temp_root = Path(gettempdir()).resolve()
        if root.parent != temp_root or not root.name.startswith("library-docs-test-"):
            raise RuntimeError("Refusing to remove an unexpected test directory")
        shutil.rmtree(root)

    def write_locale(self, language: str, content: str = "# Library\n") -> None:
        folder = self.root / "gitpagedocs" / "docs" / "versions" / "1.0.0" / language
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.md").write_text(content, encoding="utf-8")

    def test_localized_pages_pass_without_bilingual_wrappers(self) -> None:
        for language in ("pt", "en", "es"):
            self.write_locale(language)

        self.assertEqual(validate_project.validate_documentation(), 3)


    def test_missing_locale_is_rejected(self) -> None:
        self.write_locale("pt")
        self.write_locale("en")

        with self.assertRaisesRegex(ValueError, "Missing localized counterpart"):
            validate_project.validate_documentation()

    def test_missing_localized_page_is_rejected(self) -> None:
        for language in ("pt", "en", "es"):
            self.write_locale(language)
        extra_page = self.root / "gitpagedocs/docs/versions/1.0.0/pt/architecture.md"
        extra_page.write_text("# Architecture\n", encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "Missing localized counterpart"):
            validate_project.validate_documentation()

    def test_general_document_still_requires_bilingual_markers(self) -> None:
        docs = self.root / "docs"
        docs.mkdir()
        (docs / "guide.md").write_text("# Guide\n", encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "Missing bilingual structure"):
            validate_project.validate_documentation()

    def test_general_document_still_requires_two_details_blocks(self) -> None:
        docs = self.root / "docs"
        docs.mkdir()
        content = "\n".join(validate_project.GENERAL_MARKERS)
        (docs / "guide.md").write_text(
            f"# Guide\n{content}\n<details>\n</details>\n", encoding="utf-8"
        )

        with self.assertRaisesRegex(ValueError, "Invalid details blocks"):
            validate_project.validate_documentation()

    def test_localized_page_requires_title(self) -> None:
        for language in ("pt", "en", "es"):
            self.write_locale(language)
        self.write_locale("es", "Missing title\n")

        with self.assertRaisesRegex(ValueError, "Missing localized title"):
            validate_project.validate_documentation()

if __name__ == "__main__":
    unittest.main()