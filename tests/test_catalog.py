import copy
import io
from contextlib import redirect_stderr, redirect_stdout
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import catalog


def item(url="https://example.com/tool"):
    return {
        "url": url,
        "zh": {"name": "示例", "use": "试用", "limits": "只用于测试"},
        "en": {"name": "Example", "use": "Try it", "limits": "Test fixture only"},
    }


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        self.payload = {"order": 1, "title": {"zh": "示例", "en": "Examples"}, "tools": [item()]}

    def write(self, payload=None, name="example"):
        (self.directory / f"{name}.json").write_text(
            json.dumps(self.payload if payload is None else payload), encoding="utf-8"
        )

    def test_same_source_renders_both_languages(self):
        self.write()
        rows = catalog.load_catalog(self.directory)
        zh, en = [catalog.render(rows, lang) for lang in ("zh", "en")]
        self.assertIn("[示例](https://example.com/tool)", zh)
        self.assertIn("[Example](https://example.com/tool)", en)
        self.assertIn('<a name="example"></a>', zh)
        self.assertIn('<a name="example"></a>', en)

    def test_add_category_without_generator_changes(self):
        self.write()
        second = copy.deepcopy(self.payload)
        second["order"] = 2
        second["tools"][0]["url"] = "https://example.com/other"
        self.write(second, "new-category")
        output = catalog.render(catalog.load_catalog(self.directory), "en")
        self.assertIn("2 tools in 2 categories.", output)
        self.assertIn('<a name="new-category"></a>', output)

    def test_reject_missing_translation(self):
        self.payload["tools"][0]["en"]["limits"] = ""
        self.write()
        with self.assertRaisesRegex(ValueError, "en.limits: must not be empty"):
            catalog.load_catalog(self.directory)

    def test_reject_duplicate_normalized_url_across_categories(self):
        self.write()
        second = copy.deepcopy(self.payload)
        second["order"] = 2
        second["tools"][0]["url"] = "https://EXAMPLE.com/tool/#docs"
        self.write(second, "other")
        with self.assertRaisesRegex(ValueError, "duplicate tool URL"):
            catalog.load_catalog(self.directory)

    def test_reject_unsafe_or_out_of_scope_urls(self):
        for url in ("http://example.com", "https://user@example.com", "https://threadkp.com/", "https://www.threadkp.com/"):
            with self.subTest(url=url):
                self.payload["tools"][0]["url"] = url
                self.write()
                with self.assertRaises(ValueError):
                    catalog.load_catalog(self.directory)

    def test_reject_duplicate_keys(self):
        (self.directory / "example.json").write_text('{"order": 1, "order": 2}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            catalog.load_catalog(self.directory)

    def test_prospective_case_link_policy(self):
        with self.assertRaisesRegex(ValueError, "generated tool listing"):
            catalog.verify_case_link_policy(self.directory, {"zh": "https://threadkp.com/"})

    def test_check_cli_fails_on_drift_without_rewriting(self):
        root = self.directory
        (root / "catalog").mkdir()
        (root / "README.md").write_text("# Chinese")
        (root / "README.en.md").write_text("# English")
        (root / "catalog/example.json").write_text(json.dumps(self.payload))
        for lang in catalog.LANGUAGES:
            (root / "docs" / lang).mkdir(parents=True)
            (root / "docs" / lang / "playbooks.md").write_text("# Playbooks")
        with patch.object(catalog, "ROOT", root), patch("sys.argv", ["catalog.py"]), redirect_stdout(io.StringIO()):
            self.assertEqual(catalog.main(), 0)
        stale = root / "docs/zh/catalog.md"
        stale.write_text("stale")
        with patch.object(catalog, "ROOT", root), patch("sys.argv", ["catalog.py", "--check"]), redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(catalog.main(), 1)
        self.assertIn("out of date", errors.getvalue())
        self.assertEqual(stale.read_text(),"stale")

    def test_repository_check(self):
        run = subprocess.run(["python3", str(catalog.ROOT/"scripts/catalog.py"),"--check"],capture_output=True,text=True)
        self.assertEqual(run.returncode,0,run.stderr)


if __name__ == "__main__":
    unittest.main()
