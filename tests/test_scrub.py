import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ai_privacy_scrub import format_report, restore, scrub  # noqa: E402
from ai_privacy_scrub.core import cn_id_ok, luhn_ok  # noqa: E402

SAMPLE = ("甲方：王小明，手机13812345678，邮箱wangxm@example.cn，"
          "身份证110101199003071233，银行卡6222021234567894，"
          "住址北京市朝阳区建国路88号，再打13812345678确认")


class TestMaskMode(unittest.TestCase):
    def test_mask_formats(self):
        out = scrub(SAMPLE, mode="mask").text
        self.assertIn("138****5678", out)
        self.assertIn("w***@example.cn", out)
        self.assertIn("1101**********1233", out)
        self.assertIn("6222********7894", out)
        self.assertIn("王**", out)
        self.assertNotIn("13812345678", out)

    def test_mask_password_and_ip(self):
        out = scrub("password: hunter2pass ip 192.168.1.10", mode="mask").text
        self.assertIn("password: ********", out)
        self.assertIn("192.168.*.*", out)


class TestPlaceholderMode(unittest.TestCase):
    def test_placeholder_and_dedupe(self):
        result = scrub(SAMPLE)
        self.assertIn("[手机号1]", result.text)
        self.assertEqual(result.text.count("[手机号1]"), 2)  # same value, same tag
        self.assertEqual(result.mapping["[手机号1]"], "13812345678")
        self.assertEqual(result.counts["cn_mobile"], 2)
        self.assertTrue(result.has_high)

    def test_numbering_per_category(self):
        result = scrub("13812345678 和 13912345678")
        self.assertIn("[手机号1]", result.text)
        self.assertIn("[手机号2]", result.text)

    def test_english_placeholders(self):
        result = scrub("phone 13812345678", lang="en")
        self.assertIn("[PHONE_1]", result.text)

    def test_restore_roundtrip(self):
        result = scrub(SAMPLE)
        ai_reply = f"已核对：[姓名1] 的手机 [手机号1]，身份证 [身份证1] 无误。"
        restored, count = restore(ai_reply, result.mapping)
        self.assertEqual(count, 3)
        self.assertIn("王小明", restored)
        self.assertIn("13812345678", restored)
        self.assertIn("110101199003071233", restored)

    def test_restore_longest_first(self):
        mapping = {"[手机号1]": "111", "[手机号10]": "222"}
        restored, count = restore("[手机号10] 与 [手机号1]", mapping)
        self.assertEqual(restored, "222 与 111")
        self.assertEqual(count, 2)

    def test_restore_unknown_placeholder_kept(self):
        restored, count = restore("[手机号9]", {"[手机号1]": "111"})
        self.assertEqual((restored, count), ("[手机号9]", 0))


class TestFakeMode(unittest.TestCase):
    def test_fake_formats_valid(self):
        result = scrub(SAMPLE, mode="fake", seed=7)
        self.assertNotIn("13812345678", result.text)
        fake_id = re.search(r"\d{17}[\dX]", result.text).group()
        self.assertTrue(cn_id_ok(fake_id))  # fake ID passes checksum too
        fake_card = re.search(r"622202\d{10}", result.text).group()
        self.assertTrue(luhn_ok(fake_card))
        self.assertIn("@example.com", result.text)

    def test_fake_deterministic_and_deduped(self):
        a = scrub(SAMPLE, mode="fake", seed=7)
        b = scrub(SAMPLE, mode="fake", seed=7)
        self.assertEqual(a.text, b.text)
        fake_phone = next(k for k, v in a.mapping.items() if v == "13812345678")
        self.assertEqual(a.text.count(fake_phone), 2)  # same original -> same fake

    def test_fake_restore(self):
        result = scrub("手机13812345678", mode="fake")
        fake = next(iter(result.mapping))
        restored, count = restore(f"回拨 {fake}", result.mapping)
        self.assertEqual((restored, count), ("回拨 13812345678", 1))


class TestOptionsAndReport(unittest.TestCase):
    def test_only_and_exclude(self):
        text = "手机13812345678 邮箱a@example.com"
        self.assertEqual(scrub(text, categories=["email"]).counts, {"email": 1})
        self.assertEqual(scrub(text, exclude=["email"]).counts, {"cn_mobile": 1})

    def test_invalid_mode(self):
        with self.assertRaises(ValueError):
            scrub("x", mode="delete")

    def test_report(self):
        report = format_report(scrub(SAMPLE), "zh")
        self.assertIn("检测报告", report)
        self.assertIn("cn_mobile", report)
        self.assertIn("警告", report)  # high-risk warning
        self.assertIn("未检出", format_report(scrub("你好世界"), "zh"))
        self.assertIn("Detection report", format_report(scrub(SAMPLE), "en"))

    def test_json_dict_hides_originals(self):
        data = scrub(SAMPLE).to_dict()
        self.assertNotIn("mapping", data)
        self.assertNotIn("13812345678", str(data["findings"]))


if __name__ == "__main__":
    unittest.main()
