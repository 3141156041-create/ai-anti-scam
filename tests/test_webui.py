import json
import sys
import threading
import unittest
import unittest.mock
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ai_anti_scam import updates, webui
from ai_anti_scam.app_html import UI

LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]


class TestPage(unittest.TestCase):
    def test_ten_langs_same_keys(self):
        self.assertEqual(sorted(UI), sorted(LANGS))
        base = set(UI["zh-CN"])
        for lang in LANGS:
            self.assertEqual(set(UI[lang]), base, lang)
            for key, text in UI[lang].items():
                self.assertTrue(text.strip(), f"{lang}:{key}")

    def test_clean_minimal_no_flashy(self):
        html = webui.render_html()
        for token in ("prefers-color-scheme", "#f5f5f7", "paste_btn",
                      "parents_mode", "/api/analyze", "/api/check-update",
                      "clipboard", "nav_check", "dir = lang"):
            self.assertIn(token, html)
        for banned in ("backdrop-filter", "App Store", "苹果商店",
                       "Mac App"):
            self.assertNotIn(banned, html)

    def test_icon_embedded(self):
        self.assertIn("#D92D20", webui.render_html())


class TestApi(unittest.TestCase):
    def test_state_examples(self):
        for lang in ("zh-CN", "en", "ja"):
            data = webui.state_payload(lang)
            self.assertEqual(data["lang"], lang)
            self.assertEqual(len(data["examples"]), 4)
            self.assertTrue(all(ex["text"] for ex in data["examples"]))

    def test_examples_flagged_high(self):
        for lang in ("zh-CN", "en"):
            for ex in webui.examples_for(lang):
                result = webui.do_analyze(ex["text"], lang)
                self.assertIn(result["level"], ("medium", "high",
                                                "critical"),
                              f"{lang}:{ex['id']}={result['score']}")

    def test_analyze_parents_and_lang_mapping(self):
        result = webui.do_analyze(webui.EXAMPLES["zh-CN"][0]["text"],
                                  "zh-CN", parents=True)
        self.assertIn(result["level"], ("high", "critical"))
        self.assertTrue(result["parents"])
        self.assertTrue(result["signals"])
        self.assertTrue(result["advice"])
        self.assertTrue(result["parents_tip"])
        en = webui.do_analyze("hello, lunch tomorrow at noon?", "en")
        self.assertEqual(en["level"], "low")

    def test_bad_inputs_rejected(self):
        with self.assertRaises(ValueError):
            webui.do_analyze("   ")
        with self.assertRaises(ValueError):
            webui.do_analyze("x" * 20001)

    def test_server_roundtrip(self):
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=10) as r:
                self.assertEqual(r.status, 200)
                self.assertIn("AI Anti-Scam", r.read().decode("utf-8"))
            with urllib.request.urlopen(base + "/api/state?lang=ar",
                                        timeout=10) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertEqual(data["lang"], "ar")
            req = urllib.request.Request(
                base + "/api/analyze",
                data=json.dumps(
                    {"text": webui.EXAMPLES["zh-CN"][1]["text"],
                     "lang": "zh-CN", "parents": True}).encode("utf-8"),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertIn(data["level"], ("high", "critical"))
        finally:
            srv.shutdown()
            srv.server_close()


class TestUpdates(unittest.TestCase):
    def test_version_compare_and_pick_asset(self):
        self.assertTrue(updates.is_newer("v0.3.0", "0.2.0"))
        self.assertFalse(updates.is_newer("0.2.0", "0.2.0"))
        assets = [{"name": "ai-anti-scam-windows.exe",
                   "browser_download_url": "https://x/win"},
                  {"name": "ai-anti-scam-linux",
                   "browser_download_url": "https://x/lin"}]
        self.assertEqual(updates.pick_asset(assets, "Windows")["url"],
                         "https://x/win")
        self.assertEqual(updates.pick_asset(assets, "Linux")["url"],
                         "https://x/lin")

    def test_check_update_mocked_and_offline(self):
        payload = {"tag_name": "v9.9.9", "html_url": "https://x/r",
                   "assets": [{"name": "ai-anti-scam-linux",
                               "browser_download_url": "https://x/lin"}]}
        with unittest.mock.patch.object(updates, "_fetch_json",
                                        return_value=payload):
            info = updates.check_software_update()
        self.assertTrue(info["update"])
        self.assertEqual(info["latest"], "9.9.9")
        with unittest.mock.patch.object(updates, "_fetch_json",
                                        side_effect=OSError("offline")):
            info = updates.check_software_update()
        self.assertFalse(info["update"])
        self.assertIn("offline", info["error"])


if __name__ == "__main__":
    unittest.main()
