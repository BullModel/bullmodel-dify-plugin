import ast
import glob
import os
import unittest
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED_TAGS = {
    "agent", "business", "design", "education", "entertainment", "finance",
    "image", "news", "other", "productivity", "rag", "search", "social",
    "travel", "utilities", "videos", "weather", "llm", "model_provider",
    "audio", "document", "devtools", "database", "security", "translation",
}


class BullModelDifyPluginTests(unittest.TestCase):
    def test_manifest_and_assets_match_marketplace_rules(self):
        manifest_path = os.path.join(ROOT, "manifest.yaml")
        with open(manifest_path, "r", encoding="utf-8") as fp:
            m = yaml.safe_load(fp)

        self.assertEqual(m["type"], "plugin")
        self.assertEqual(m["author"], "bullmodel")
        self.assertEqual(m["name"], "bullmodel")
        self.assertTrue(m["tags"])
        for t in m["tags"]:
            self.assertIn(t, ALLOWED_TAGS)

        for key in ("icon", "icon_dark"):
            icon_file = os.path.join(ROOT, "_assets", m[key])
            self.assertTrue(os.path.isfile(icon_file), f"missing {icon_file}")

        privacy_file = os.path.join(ROOT, m["privacy"])
        self.assertTrue(os.path.isfile(privacy_file), "PRIVACY.md must exist")

    def test_provider_and_predefined_models_are_valid(self):
        prov_path = os.path.join(ROOT, "provider", "bullmodel.yaml")
        with open(prov_path, "r", encoding="utf-8") as fp:
            p = yaml.safe_load(fp)

        self.assertEqual(p["provider"], "bullmodel")
        self.assertEqual(p["identity"]["author"], "bullmodel")

        for lang_map in (p["icon_small"], p["icon_large"]):
            for filename in lang_map.values():
                self.assertTrue(os.path.isfile(os.path.join(ROOT, "_assets", filename)))

        pos_path = os.path.join(ROOT, p["models"]["llm"]["position"])
        with open(pos_path, "r", encoding="utf-8") as fp:
            pos_list = yaml.safe_load(fp)

        yaml_models = {}
        for pattern in p["models"]["llm"]["predefined"]:
            for filepath in glob.glob(os.path.join(ROOT, pattern)):
                with open(filepath, "r", encoding="utf-8") as fp:
                    doc = yaml.safe_load(fp)
                yaml_models[doc["model"]] = doc

        self.assertGreaterEqual(len(yaml_models), 15)
        self.assertIn("gpt-5-nano", yaml_models)
        self.assertEqual(set(pos_list), set(yaml_models.keys()))

    def test_python_sources_compile_cleanly_without_ssrf_base_url(self):
        for rel in ("main.py", "provider/bullmodel.py", "models/llm/llm.py"):
            full = os.path.join(ROOT, rel)
            with open(full, "r", encoding="utf-8") as fp:
                src = fp.read()
            ast.parse(src, filename=rel)

        with open(os.path.join(ROOT, "models/llm/llm.py"), "r", encoding="utf-8") as fp:
            llm_src = fp.read()
        self.assertIn("https://api.bullmodel.com/v1", llm_src)


if __name__ == "__main__":
    unittest.main()
