import json
import sys
import threading
import unittest
import unittest.mock
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ai_privacy_scrub import cli, updates, webui
from ai_privacy_scrub.app_html import UI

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
        for token in ("prefers-color-scheme", "#f5f5f7", "paste_clip",
                      "/api/detect", "/api/scrub", "/api/restore",
                      "/api/check-update", "navigator.clipboard.readText"):
            self.assertIn(token, html)
        for banned in ("linear-gradient", "backdrop-filter", "App Store",
                       "苹果商店"):
            self.assertNotIn(banned, html)

    def test_icon_embedded(self):
        self.assertIn("#0e9488", webui.render_html())


class TestApi(unittest.TestCase):
    def test_state_payload(self):
        data = webui.state_payload("en")
        self.assertTrue(data["ready"])
        self.assertEqual(len(data["categories"]), 14)
        self.assertEqual(data["modes"], ["mask", "placeholder", "fake"])
        self.assertTrue(data["sample"])

    def test_detect_counts_no_originals(self):
        out = webui.detect_payload("手机13812345678，邮箱a@example.cn", "zh-CN")
        self.assertEqual(out["total"], 2)
        labels = {c["category"]: c["count"] for c in out["counts"]}
        self.assertEqual(labels.get("cn_mobile"), 1)
        self.assertNotIn("13812345678", json.dumps(out, ensure_ascii=False))

    def test_scrub_modes_and_restore(self):
        text = "手机13812345678，请回电13812345678"
        ph = webui.scrub_payload(text, "placeholder", "zh-CN")
        self.assertNotIn("13812345678", ph["text"])
        back = webui.restore_payload(ph["text"], ph["mapping"])
        self.assertEqual(back["text"], text)
        self.assertGreaterEqual(back["restored"], 1)
        mask = webui.scrub_payload(text, "mask", "zh-CN")
        self.assertIn("138****5678", mask["text"])
        fake = webui.scrub_payload(text, "fake", "zh-CN")
        self.assertNotIn("13812345678", fake["text"])

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            webui.scrub_payload("x", "nope")
        with self.assertRaises(ValueError):
            webui.detect_payload(123)
        with self.assertRaises(ValueError):
            webui.restore_payload("x", ["not", "a", "dict"])

    def test_server_roundtrip(self):
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=10) as r:
                self.assertEqual(r.status, 200)
            with urllib.request.urlopen(base + "/api/state?lang=ar",
                                        timeout=10) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertEqual(data["lang"], "ar")
            body = json.dumps({"text": "手机13812345678"}).encode()
            req = urllib.request.Request(
                base + "/api/detect", data=body,
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as r:
                out = json.loads(r.read().decode("utf-8"))
            self.assertEqual(out["total"], 1)
        finally:
            srv.shutdown()
            srv.server_close()


class TestUpdates(unittest.TestCase):
    def test_version_compare(self):
        self.assertTrue(updates.is_newer("v9.9.9", "0.2.0"))
        self.assertFalse(updates.is_newer("0.2.0", "0.2.0"))
        self.assertFalse(updates.is_newer("0.1.9", "0.2.0"))

    def test_pick_asset(self):
        assets = [
            {"name": "ai-privacy-scrub-windows.exe",
             "browser_download_url": "https://x/win.exe"},
            {"name": "ai-privacy-scrub-macos.zip",
             "browser_download_url": "https://x/mac.zip"},
            {"name": "ai-privacy-scrub-linux",
             "browser_download_url": "https://x/linux"},
        ]
        self.assertTrue(updates.pick_asset(assets, "Windows")["url"]
                        .endswith("win.exe"))
        self.assertTrue(updates.pick_asset(assets, "Darwin")["url"]
                        .endswith("mac.zip"))
        self.assertTrue(updates.pick_asset(assets, "Linux")["url"]
                        .endswith("linux"))
        self.assertIsNone(updates.pick_asset([], "Linux"))

    def test_check_offline_never_raises(self):
        with unittest.mock.patch.object(
                updates.urllib.request, "urlopen",
                side_effect=OSError("offline")):
            info = updates.check_software_update()
        self.assertFalse(info["update"])
        self.assertIn("offline", info["error"])

    def test_cli_update_mocked(self):
        fake = {"current": "0.2.0", "latest": "0.2.0", "update": False,
                "url": updates.RELEASES_PAGE, "asset": None, "error": ""}
        with unittest.mock.patch.object(
                cli.updates, "check_software_update", return_value=fake):
            self.assertEqual(cli.main(["update"]), 0)


if __name__ == "__main__":
    unittest.main()
