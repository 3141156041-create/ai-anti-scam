# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


class TestAppNames(unittest.TestCase):
    """应用名随语言切换：10 语言齐全、中文名正确、UI title 跟随语言。"""

    def test_app_names_complete(self):
        from ai_anti_scam.i18n import APP_NAMES, LANGS
        self.assertEqual(len(APP_NAMES), 10)
        self.assertEqual(len(LANGS), 10)
        self.assertTrue(all(name.strip() for name in APP_NAMES))
        self.assertEqual(APP_NAMES[0], "AI防骗助手")

    def test_app_name_per_language_and_fallback(self):
        from ai_anti_scam.i18n import APP_NAMES, LANGS, app_name
        for lang, name in zip(LANGS, APP_NAMES):
            self.assertEqual(app_name(lang), name)
        self.assertEqual(app_name("zh"), "AI防骗助手")
        self.assertEqual(app_name("xx-unknown"), "AI Anti-Scam Assistant")
        self.assertEqual(app_name(None), "AI防骗助手")

    def test_ui_title_switches_with_language(self):
        from ai_anti_scam.app_html import HTML, UI
        from ai_anti_scam.i18n import APP_NAMES
        langs = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]
        for lang, name in zip(langs, APP_NAMES):
            self.assertEqual(UI[lang]["title"], name)
        self.assertIn("<title>AI防骗助手</title>", HTML)
        self.assertIn("document.title = u.title", HTML)

    def test_window_titles_are_chinese_name(self):
        from ai_anti_scam import gui, webui
        self.assertEqual(webui.TITLE, "AI防骗助手")
        self.assertEqual(gui.TITLE, "AI防骗助手")


if __name__ == "__main__":
    unittest.main()
