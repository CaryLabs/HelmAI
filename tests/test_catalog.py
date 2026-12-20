import copy
import io
from contextlib import redirect_stderr, redirect_stdout
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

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
        root = self.directory
        (root / "catalog").mkdir()
        (root / "catalog/example.json").write_text(json.dumps(self.payload))
        self.write_layers(root, ["example"])
        rows = catalog.load_catalog(root / "catalog")
        layer, = catalog.load_layers(root, rows)
        zh, en = [catalog.render_category("example", rows, lang, layer) for lang in catalog.LANGUAGES]
        self.assertIn("[示例](https://example.com/tool)", zh)
        self.assertIn("[Example](https://example.com/tool)", en)
        self.assertIn("(../../en/tools/example.md)", zh)
        self.assertIn("(../../zh/tools/example.md)", en)
        self.assertIn("(../catalog.md#foundation)", en)

    def test_add_category_without_generator_changes(self):
        root = self.directory
        data_dir = root / "catalog"
        data_dir.mkdir()
        (data_dir / "example.json").write_text(json.dumps(self.payload))
        second = copy.deepcopy(self.payload)
        second["order"] = 2
        second["tools"][0]["url"] = "https://example.com/other"
        (data_dir / "new-category.json").write_text(json.dumps(second))
        self.write_layers(root, ["example", "new-category"])
        rows = catalog.load_catalog(data_dir)
        layers = catalog.load_layers(root, rows)
        output = catalog.render_index(rows, "en", layers)
        self.assertIn("2 tools in 2 categories.", output)
        self.assertIn('<a name="new-category"></a>', output)
        self.assertIn("(tools/new-category.md)", output)
        self.assertNotIn("https://example.com/other", output)

    def test_link_validation_rejects_missing_pages_and_anchors(self):
        root = self.directory
        index = root / "catalog.md"
        category = root / "tools/model.md"
        with self.assertRaisesRegex(ValueError, "missing local link"):
            catalog.verify_local_links(root, {index:"[Models](tools/model.md)"})
        with self.assertRaisesRegex(ValueError, "unknown local anchor"):
            catalog.verify_local_links(root, {index:'<a name="foundation"></a>',
                                              category:"[Models](../catalog.md#other)"})
        catalog.verify_local_links(root, {index:'<a name="foundation"></a>',
                                          category:"[Models](../catalog.md#foundation)"})

    def test_orphan_check_reports_but_does_not_delete_manual_files(self):
        root = self.directory
        path = root / "docs/zh/tools/old.md"
        path.parent.mkdir(parents=True)
        path.write_text("hand-written file")
        with self.assertRaisesRegex(ValueError, "move or remove this page explicitly"):
            catalog.verify_orphans(root, {})
        with self.assertRaisesRegex(ValueError, "refusing to replace"):
            catalog.verify_orphans(root, {path: "new content"})
        self.assertEqual(path.read_text(), "hand-written file")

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
        markers = "\n\n<!-- layers:start -->\n<!-- layers:end -->\n"
        (root / "README.zh.md").write_text("# Chinese" + markers)
        (root / "README.md").write_text("# English" + markers)
        (root / "catalog/example.json").write_text(json.dumps(self.payload))
        self.write_layers(root, ["example"])
        for lang in catalog.LANGUAGES:
            (root / "docs" / lang).mkdir(parents=True)
            (root / "docs" / lang / "playbooks.md").write_text("# Playbooks")
        with patch.object(catalog, "ROOT", root), patch("sys.argv", ["catalog.py"]), redirect_stdout(io.StringIO()):
            self.assertEqual(catalog.main(), 0)
        category = root / "docs/zh/tools/example.md"
        self.assertTrue(category.is_file())
        stale = root / "docs/zh/catalog.md"
        stale.write_text("stale")
        with patch.object(catalog, "ROOT", root), patch("sys.argv", ["catalog.py", "--check"]), redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(catalog.main(), 1)
        self.assertIn("out of date", errors.getvalue())
        self.assertEqual(stale.read_text(),"stale")

    def write_layers(self, root, categories):
        (root / "catalog/_layers.json").write_text(json.dumps([{
            "id":"foundation", "title":{"zh":"基础","en":"Foundation"},
            "description":{"zh":"说明","en":"Description"}, "categories":categories,
        }]))

    def test_layer_mapping_rejects_repeated_and_missing_categories(self):
        root = self.directory
        data_dir = root / "catalog"
        data_dir.mkdir()
        (data_dir / "example.json").write_text(json.dumps(self.payload))
        other = copy.deepcopy(self.payload)
        other["order"] = 2
        other["tools"][0]["url"] = "https://example.com/other"
        (data_dir / "other.json").write_text(json.dumps(other))
        records = catalog.load_catalog(data_dir)
        self.write_layers(root, ["example", "example"])
        with self.assertRaisesRegex(ValueError, "repeated category"):
            catalog.load_layers(root, records)
        self.write_layers(root, ["example"])
        with self.assertRaisesRegex(ValueError, "unassigned categories"):
            catalog.load_layers(root, records)

    def test_repository_model_layer_is_first(self):
        root = catalog.ROOT
        records = catalog.load_catalog(root / "catalog")
        layers = catalog.load_layers(root, records)
        self.assertEqual(layers[0]["id"], "foundation")
        self.assertEqual(layers[0]["categories"], ["models"])
        model_names = {item["en"]["name"] for item in dict(records)["models"]["tools"]}
        self.assertTrue({"OpenAI API", "Claude API", "Gemini API"} <= model_names)

    def test_icon_is_validated_for_both_languages_and_optional(self):
        root = self.directory
        data_dir = root / "catalog"
        data_dir.mkdir()
        path = data_dir / "example.json"
        tool = self.payload["tools"][0]
        self.assertNotIn("<img", catalog.tool_link(tool, "en", ""))
        for icon, message in (("../oops", "kebab-case"), ("test.png", "missing or invalid")):
            tool["icon"] = icon
            path.write_text(json.dumps(self.payload))
            with self.assertRaisesRegex(ValueError, message):
                catalog.load_catalog(data_dir)
        asset = root / "assets/products/test.png"
        asset.parent.mkdir(parents=True)
        asset.write_bytes(b"not a PNG")
        with self.assertRaisesRegex(ValueError, "missing or invalid"):
            catalog.load_catalog(data_dir)
        asset.write_bytes(b"\x89PNG\r\n\x1a\n")
        rows = catalog.load_catalog(data_dir)
        for lang in catalog.LANGUAGES:
            link = catalog.tool_link(rows[0][1]["tools"][0], lang, "../../../")
            self.assertIn('src="../../../assets/products/test.png" width="20" height="20" alt=""', link)
            self.assertIn(f"[{tool[lang]['name']}]({tool['url']})", link)

    def test_homepage_uses_the_product_collage_without_a_promotional_banner(self):
        root = catalog.ROOT
        for home in ("README.md", "README.zh.md"):
            copy = (root / home).read_text()
            self.assertNotIn("assets/banners/", copy)
            self.assertNotIn("assets/icons/", copy)
            self.assertIn("assets/products/", copy)
            self.assertIn("assets/overview/product-map.svg", copy)
        cover = ElementTree.parse(root / "assets/overview/product-map.svg")
        images = cover.findall(".//{http://www.w3.org/2000/svg}image")
        self.assertEqual(len(images), 11)
        self.assertTrue(all(img.get("{http://www.w3.org/1999/xlink}href", "").startswith("data:image/png;base64,") for img in images))

    def test_threadkeep_link_is_inside_english_keyword_example(self):
        path = catalog.ROOT / "docs/en/playbooks.md"
        intro, tail = path.read_text().split('\n<a name="threadkeep-keyword-example"></a>\n', 1)
        case, after = tail.split('\n### B. Compare models by usable results', 1)
        self.assertIn('<a name="keyword-validation"></a>', intro)
        self.assertNotIn("threadkp.com", intro + after)
        self.assertEqual(case.count("[Threadkeep](https://threadkp.com/)"), 1)
        self.assertIn("](#threadkeep-keyword-example)", after)
        catalog.verify_local_links(catalog.ROOT, {path: path.read_text()})
        self.assertNotIn("threadkp.com", (catalog.ROOT / "docs/zh/playbooks.md").read_text())

    def test_default_home_is_english_and_links_to_chinese(self):
        root = catalog.ROOT
        en = (root / "README.md").read_text()
        zh = (root / "README.zh.md").read_text()
        self.assertIn("**English** · [简体中文](README.zh.md)", en)
        self.assertIn("**简体中文** · [English](README.md)", zh)
        self.assertIn("[English README](README.md)", (root / "README.en.md").read_text())
        for lang, home in (("en", "README.md"), ("zh", "README.zh.md")):
            for page in ("catalog.md", "playbooks.md", "tools/models.md"):
                body = (root / "docs" / lang / page).read_text()
                prefix = "../../../" if page.startswith("tools/") else "../../"
                self.assertIn(f"[HelmAI]({prefix}{home})", body)

    def test_repository_check(self):
        run = subprocess.run(["python3", str(catalog.ROOT/"scripts/catalog.py"),"--check"],capture_output=True,text=True)
        self.assertEqual(run.returncode,0,run.stderr)


if __name__ == "__main__":
    unittest.main()
