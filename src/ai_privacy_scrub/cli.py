# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-fe227731-205cfa72
"""CLI: scrub (default) and restore subcommands. Offline, zero dependencies.

Examples
--------
    ai-privacy-scrub "手机13812345678"                 # placeholder mode
    ai-privacy-scrub --mode mask --file contract.txt
    cat chat.txt | ai-privacy-scrub --map-out map.json
    ai-privacy-scrub restore --map map.json --file ai-reply.txt
    ai-privacy-scrub --check --file draft.txt          # exit 2 if high-risk

Exit codes: 0 ok / nothing found · 1 findings in --check mode ·
2 high-risk findings in --check mode · 3 usage or IO error.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__, updates
from .core import CATEGORIES, MODES, format_report, restore, scrub
from .i18n import LANGS, detect_lang, normalize_lang, t

DEMO = (
    "合同：甲方：王小明，手机13812345678，邮箱wangxm@example.cn，"
    "身份证110101199003071233，银行卡6222021234567894，"
    "住址北京市朝阳区建国路88号，车牌京A12345，QQ：12345678，"
    "微信号：wang_xm2024，服务器192.168.1.10，"
    "api_key=sk-demo1234567890abcdef，password: hunter2pass"
)


def _read_input(args: argparse.Namespace) -> str:
    if getattr(args, "demo", False):
        return DEMO
    if getattr(args, "file", None):
        with open(args.file, encoding="utf-8") as fh:
            return fh.read()
    if args.text:
        return " ".join(args.text)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def _write_output(args: argparse.Namespace, text: str) -> None:
    if getattr(args, "output", None):
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text if text.endswith("\n") else text + "\n")
    else:
        print(text)


def _add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("text", nargs="*", help="text to process (or use --file / stdin)")
    p.add_argument("--file", "-f", help="read input from file")
    p.add_argument("--output", "-o", help="write result to file instead of stdout")
    p.add_argument("--lang", default=None,
                   help=f"UI language: {' '.join(LANGS)} (default: auto/zh)")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-privacy-scrub",
        description="Scrub personal data before pasting text into an AI. "
                    "Fully local, no network. Use the 'restore' subcommand to "
                    "put real values back into the AI's reply.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    _add_common(parser)
    parser.add_argument("--mode", choices=MODES, default="placeholder",
                        help="mask=138****5678, placeholder=[手机号1] (restorable), "
                             "fake=format-preserving fake values")
    parser.add_argument("--map-out", help="save placeholder/fake -> real mapping JSON here")
    parser.add_argument("--show-map", action="store_true",
                        help="print mapping to stderr (contains real values!)")
    parser.add_argument("--report", action="store_true",
                        help="print detection report to stderr")
    parser.add_argument("--json", action="store_true",
                        help="print JSON {text, counts, findings} (originals masked)")
    parser.add_argument("--check", action="store_true",
                        help="only report; exit 1 if anything found, 2 if high-risk")
    parser.add_argument("--seed", type=int, default=42, help="seed for --mode fake")
    parser.add_argument("--only", help=f"comma list of categories: {','.join(CATEGORIES)}")
    parser.add_argument("--exclude", help="comma list of categories to skip")
    parser.add_argument("--demo", action="store_true", help="run on fictional demo text")
    return parser


def build_restore_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-privacy-scrub restore",
        description="Restore real values into an AI reply using a mapping file.")
    _add_common(parser)
    parser.add_argument("--map", "--map-in", dest="map", required=True,
                        help="mapping JSON saved by --map-out")
    parser.add_argument("--json", action="store_true",
                        help="print JSON {text, restored}")
    return parser


def _run_update(argv):
    """Check GitHub Releases for a newer version; --download fetches it."""
    import argparse as _ap
    parser = _ap.ArgumentParser(prog="ai-privacy-scrub update",
                                description="Check for a newer version")
    parser.add_argument("--download", action="store_true",
                        help="download the new version into Downloads")
    parser.add_argument("--lang", default=None)
    args = parser.parse_args(argv)
    zh = str(args.lang or "").lower().startswith("zh")
    info = updates.check_software_update()
    if info["error"]:
        print(("检查更新失败（离线不影响使用）: " if zh else
               "Update check failed (offline is fine): ") + info["error"])
        return 1
    if not info["update"]:
        print((f"已是最新版 {info['current']}" if zh else
               f"Already up to date ({info['current']})"))
        return 0
    print((f"有新版 {info['latest']}（当前 {info['current']}）: {info['url']}"
           if zh else
           f"New version {info['latest']} (current {info['current']}): "
           f"{info['url']}"))
    if args.download:
        if not info["asset"]:
            print("no downloadable asset for this system")
            return 1
        path = updates.download_update(info["asset"])
        updates.open_path(os.path.dirname(path))
        print(("已下载到: " if zh else "Downloaded to: ") + path)
    return 0


def _split(value: str | None) -> list[str] | None:
    if not value:
        return None
    items = [v.strip() for v in value.split(",") if v.strip()]
    unknown = [v for v in items if v not in CATEGORIES]
    if unknown:
        raise ValueError(f"unknown categories: {', '.join(unknown)}")
    return items


def _run_restore(argv: list[str]) -> int:
    args = build_restore_parser().parse_args(argv)
    lang = normalize_lang(args.lang) if args.lang else "zh"
    try:
        text = _read_input(args)
        with open(args.map, encoding="utf-8") as fh:
            mapping = json.load(fh)
        if not isinstance(mapping, dict):
            raise ValueError("mapping file must contain a JSON object")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 3
    restored, count = restore(text, {str(k): str(v) for k, v in mapping.items()})
    if args.json:
        print(json.dumps({"text": restored, "restored": count}, ensure_ascii=False))
    else:
        _write_output(args, restored)
        print(t(lang, "restored", n=count), file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "update":
        return _run_update(argv[1:])
    if argv and argv[0] == "restore":
        return _run_restore(argv[1:])
    args = build_parser().parse_args(argv)
    try:
        text = _read_input(args)
        only, exclude = _split(args.only), _split(args.exclude)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 3
    if not text.strip():
        build_parser().print_help(sys.stderr)
        return 3
    lang = normalize_lang(args.lang) if args.lang else (
        "zh" if args.demo else detect_lang(text))
    result = scrub(text, mode=args.mode, lang=lang, seed=args.seed,
                   categories=only, exclude=exclude)
    if args.demo:
        print(t(lang, "demo_note"), file=sys.stderr)
    if args.map_out:
        try:
            with open(args.map_out, "w", encoding="utf-8") as fh:
                json.dump(result.mapping, fh, ensure_ascii=False, indent=2)
        except OSError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 3
        print(t(lang, "mapping_saved", path=args.map_out), file=sys.stderr)
    if args.show_map:
        print(json.dumps(result.mapping, ensure_ascii=False), file=sys.stderr)
    if args.check:
        print(format_report(result, lang))
        if result.has_high:
            print(t(lang, "check_high"), file=sys.stderr)
            return 2
        return 1 if result.findings else 0
    if args.json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        _write_output(args, result.text)
    if args.report or args.demo:
        print(format_report(result, lang), file=sys.stderr)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
