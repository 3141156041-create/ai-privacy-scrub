import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ai_privacy_scrub import LANGS, detect_lang, normalize_lang, scrub, t  # noqa: E402
from ai_privacy_scrub.i18n import STRINGS  # noqa: E402


class TestI18n(unittest.TestCase):
    def test_ten_languages(self):
        self.assertEqual(LANGS, ["zh", "en", "ja", "ko", "es",
                                 "fr", "de", "pt", "ru", "ar"])

    def test_all_languages_complete(self):
        reference = set(STRINGS["zh"])
        for lang in LANGS:
            self.assertEqual(set(STRINGS[lang]), reference, lang)
            self.assertTrue(all(STRINGS[lang].values()), lang)

    def test_normalize_lang(self):
        self.assertEqual(normalize_lang("zh-CN"), "zh")
        self.assertEqual(normalize_lang("jp"), "ja")
        self.assertEqual(normalize_lang("English"), "en")
        self.assertEqual(normalize_lang("fr-FR"), "fr")
        self.assertEqual(normalize_lang(None), "zh")
        self.assertEqual(normalize_lang("xx"), "en")

    def test_detect_lang_scripts(self):
        self.assertEqual(detect_lang("你好世界"), "zh")
        self.assertEqual(detect_lang("こんにちは"), "ja")
        self.assertEqual(detect_lang("안녕하세요"), "ko")
        self.assertEqual(detect_lang("Привет"), "ru")
        self.assertEqual(detect_lang("مرحبا"), "ar")
        self.assertEqual(detect_lang("hello world"), "en")

    def test_t_fallback_and_format(self):
        self.assertEqual(t("xx", "title"), STRINGS["en"]["title"])
        self.assertIn("3", t("zh", "found", n=3))
        self.assertEqual(t("zh", "no_such_key"), "no_such_key")

    def test_scrub_every_language(self):
        for lang in LANGS:
            result = scrub("手机13812345678", lang=lang)
            self.assertNotIn("13812345678", result.text, lang)
            self.assertEqual(len(result.mapping), 1, lang)



class TestAppNames(unittest.TestCase):
    """应用名随语言切换：10 语言齐全、中文名正确、UI title 跟随语言。"""

    def test_app_names_complete(self):
        from ai_privacy_scrub.i18n import APP_NAMES, LANGS
        self.assertEqual(len(APP_NAMES), 10)
        self.assertEqual(len(LANGS), 10)
        self.assertTrue(all(name.strip() for name in APP_NAMES))
        self.assertEqual(APP_NAMES[0], "隐私脱敏")

    def test_app_name_per_language_and_fallback(self):
        from ai_privacy_scrub.i18n import APP_NAMES, LANGS, app_name
        for lang, name in zip(LANGS, APP_NAMES):
            self.assertEqual(app_name(lang), name)
        self.assertEqual(app_name("zh"), "隐私脱敏")
        self.assertEqual(app_name("xx-unknown"), "Privacy Scrub")
        self.assertEqual(app_name(None), "隐私脱敏")

    def test_ui_title_switches_with_language(self):
        from ai_privacy_scrub.app_html import HTML, UI
        from ai_privacy_scrub.i18n import APP_NAMES
        langs = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]
        for lang, name in zip(langs, APP_NAMES):
            self.assertEqual(UI[lang]["title"], name)
        self.assertIn("<title>隐私脱敏</title>", HTML)
        self.assertIn("document.title = u.title", HTML)

    def test_window_titles_are_chinese_name(self):
        from ai_privacy_scrub import gui, webui
        self.assertEqual(webui.TITLE, "隐私脱敏")
        self.assertEqual(gui.TITLE, "隐私脱敏")

if __name__ == "__main__":
    unittest.main()
