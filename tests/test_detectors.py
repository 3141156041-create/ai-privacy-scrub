import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ai_privacy_scrub import detect  # noqa: E402
from ai_privacy_scrub.core import cn_id_ok, luhn_ok  # noqa: E402


def cats(text):
    return [f.category for f in detect(text)]


class TestDetectors(unittest.TestCase):
    def test_cn_mobile(self):
        self.assertEqual(cats("手机13812345678"), ["cn_mobile"])
        self.assertEqual(cats("call +86 13912345678"), ["cn_mobile"])
        self.assertEqual(cats("138 1234 5678"), ["cn_mobile"])

    def test_cn_id_checksum(self):
        self.assertTrue(cn_id_ok("110101199003071233"))
        self.assertEqual(cats("身份证110101199003071233"), ["cn_id"])
        # Same digits, wrong check digit -> not an ID.
        self.assertNotIn("cn_id", cats("编号110101199003071234"))

    def test_bank_card_luhn(self):
        self.assertTrue(luhn_ok("6222021234567894"))
        self.assertEqual(cats("卡号6222021234567894"), ["bank_card"])
        self.assertEqual(cats("4111 1111 1111 1111"), ["bank_card"])
        # 16-digit order number failing Luhn must survive untouched.
        self.assertEqual(cats("订单号1234567890123456"), [])

    def test_email(self):
        self.assertEqual(cats("邮箱wang.xm+tag@example.cn"), ["email"])
        self.assertEqual(cats("meet @ noon"), [])

    def test_api_keys(self):
        self.assertIn("api_key", cats("key sk-abcdefghij1234567890"))
        self.assertIn("api_key", cats("ghp_abcdefghij1234567890abcd"))
        self.assertIn("api_key", cats("AKIAIOSFODNN7EXAMPLE"))
        self.assertIn("api_key", cats("api_key=abcdefgh12345678"))
        self.assertIn("api_key", cats("Authorization: Bearer abcdefghij1234567890"))
        self.assertIn("api_key", cats("密钥：abcdef123456"))

    def test_password_fields(self):
        findings = detect("password: hunter2pass")
        self.assertEqual([f.category for f in findings], ["password"])
        self.assertEqual(findings[0].original, "hunter2pass")  # label kept
        self.assertIn("password", cats("密码是abc12345"))
        self.assertIn("password", cats("https://user:s3cretpass@example.com/x"))

    def test_ip(self):
        self.assertEqual(cats("服务器192.168.1.10"), ["ip"])
        self.assertEqual(cats("addr 2001:db8::1"), ["ip"])
        self.assertEqual(cats("version 999.1.1.1"), [])
        self.assertEqual(cats("time 12:30:45"), [])
        self.assertEqual(cats("mac aa:bb:cc:dd:ee:ff"), [])

    def test_plate(self):
        self.assertEqual(cats("车牌京A12345"), ["plate"])
        self.assertEqual(cats("粤B88888"), ["plate"])
        self.assertEqual(cats("room A12345"), [])

    def test_qq_wechat_need_context(self):
        self.assertEqual(cats("QQ：12345678"), ["qq"])
        self.assertEqual(cats("微信号：wang_xm2024"), ["wechat"])
        self.assertEqual(cats("数字12345678"), [])  # bare number: no context

    def test_address(self):
        self.assertIn("address", cats("住址北京市朝阳区建国路88号"))
        self.assertIn("address", cats("他住在广东省深圳市南山区科技园路100号2栋301室"))
        self.assertIn("address", cats("office at 123 Main Street, Springfield"))
        self.assertNotIn("address", cats("我去北京市出差"))

    def test_name_context_and_title(self):
        self.assertIn("name", cats("姓名：王小明"))
        self.assertIn("name", cats("王先生您好"))
        self.assertIn("name", cats("欧阳女士"))
        self.assertNotIn("name", cats("甲方：某某科技有限公司"))

    def test_passport_and_intl_phone(self):
        self.assertIn("passport", cats("护照号E12345678"))
        self.assertIn("intl_phone", cats("call +1 415-555-0132"))
        self.assertIn("intl_phone", cats("call (415) 555-0132"))

    def test_benign_text_untouched(self):
        text = "会议2026-12-31下午3点，预算10000元，共137章，评分4.5，温度36.5度"
        self.assertEqual(detect(text), [])

    def test_overlap_no_duplicates(self):
        findings = detect("邮箱12345678@qq.com，手机13812345678")
        spans = [(f.start, f.end) for f in findings]
        self.assertEqual(len(spans), len(set(spans)))
        for a, b in zip(findings, findings[1:]):
            self.assertLessEqual(a.end, b.start)


if __name__ == "__main__":
    unittest.main()
