import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ai_privacy_scrub.cli import main  # noqa: E402


def run(argv, stdin=""):
    out, err = io.StringIO(), io.StringIO()
    with mock.patch.object(sys, "stdin", io.StringIO(stdin)), \
            redirect_stdout(out), redirect_stderr(err):
        code = main(argv)
    return code, out.getvalue(), err.getvalue()


class TestCli(unittest.TestCase):
    def test_positional_placeholder(self):
        code, out, _ = run(["手机13812345678"])
        self.assertEqual(code, 0)
        self.assertIn("[手机号1]", out)

    def test_mask_and_lang(self):
        code, out, _ = run(["--mode", "mask", "--lang", "en", "phone 13812345678"])
        self.assertEqual(code, 0)
        self.assertIn("138****5678", out)

    def test_stdin(self):
        code, out, _ = run([], stdin="邮箱a@example.com")
        self.assertEqual(code, 0)
        self.assertIn("[邮箱1]", out)

    def test_file_map_and_restore_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "in.txt")
            mapping = os.path.join(tmp, "map.json")
            reply = os.path.join(tmp, "reply.txt")
            with open(src, "w", encoding="utf-8") as fh:
                fh.write("手机13812345678，身份证110101199003071233")
            code, out, err = run(["--file", src, "--map-out", mapping])
            self.assertEqual(code, 0)
            self.assertIn("[手机号1]", out)
            self.assertIn("映射表已保存", err)
            with open(reply, "w", encoding="utf-8") as fh:
                fh.write("已确认 [手机号1] 与 [身份证1]")
            code, out, err = run(["restore", "--map", mapping, "--file", reply])
            self.assertEqual(code, 0)
            self.assertIn("13812345678", out)
            self.assertIn("110101199003071233", out)
            self.assertIn("已还原 2", err)

    def test_check_exit_codes(self):
        self.assertEqual(run(["--check", "你好世界"])[0], 0)
        self.assertEqual(run(["--check", "手机13812345678"])[0], 1)
        code, out, _ = run(["--check", "身份证110101199003071233"])
        self.assertEqual(code, 2)
        self.assertIn("检测报告", out)

    def test_json_output(self):
        code, out, _ = run(["--json", "手机13812345678"])
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["counts"], {"cn_mobile": 1})
        self.assertNotIn("13812345678", out)

    def test_demo_and_report(self):
        code, out, err = run(["--demo"])
        self.assertEqual(code, 0)
        self.assertIn("[手机号1]", out)
        self.assertIn("检测报告", err)

    def test_only_filter_and_bad_category(self):
        code, out, _ = run(["--only", "email", "手机13812345678 邮箱a@example.com"])
        self.assertEqual(code, 0)
        self.assertIn("13812345678", out)
        self.assertEqual(run(["--only", "nope", "x"])[0], 3)

    def test_errors(self):
        self.assertEqual(run(["--file", "/nonexistent/x.txt"])[0], 3)
        self.assertEqual(run(["restore", "--map", "/nonexistent/m.json", "hi"])[0], 3)
        self.assertEqual(run([], stdin="")[0], 3)

    def test_fake_mode_cli(self):
        code, out, _ = run(["--mode", "fake", "--seed", "1", "手机13812345678"])
        self.assertEqual(code, 0)
        self.assertNotIn("13812345678", out)


if __name__ == "__main__":
    unittest.main()
