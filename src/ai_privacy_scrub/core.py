# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-fe227731-205cfa72
"""Core detectors + scrub/restore. Pure stdlib, offline, zero dependencies.

Design notes
------------
* Checksum validators (Chinese national ID GB 11643, bank-card Luhn, IP
  parsing via :mod:`ipaddress`) keep false positives low: a random 16-digit
  order number is *not* treated as a bank card.
* Context-gated detectors (QQ / WeChat / passport / name) only fire next to
  an explicit label or title, so ordinary numbers and words survive.
* Overlapping matches are resolved by category priority, then length.
"""
from __future__ import annotations

import hashlib
import ipaddress
import random
import re
import string
from collections import Counter
from dataclasses import dataclass, field

from .i18n import normalize_lang, t

CATEGORIES = [
    "cn_id", "bank_card", "api_key", "password", "cn_mobile", "intl_phone",
    "email", "ip", "plate", "qq", "wechat", "address", "name", "passport",
]
RISK = {
    "cn_id": "high", "bank_card": "high", "api_key": "high", "password": "high",
    "cn_mobile": "medium", "intl_phone": "medium", "email": "medium",
    "plate": "medium", "qq": "medium", "wechat": "medium",
    "address": "medium", "name": "medium", "passport": "high", "ip": "low",
}
_PRIORITY = {
    "password": 100, "api_key": 100, "cn_id": 95, "bank_card": 90,
    "passport": 88, "email": 85, "cn_mobile": 80, "plate": 75, "qq": 65,
    "wechat": 65, "address": 60, "name": 55, "intl_phone": 50, "ip": 40,
}
MODES = ("mask", "placeholder", "fake")


@dataclass
class Finding:
    category: str
    original: str
    start: int
    end: int
    risk: str = "medium"
    replacement: str = ""

    def to_dict(self, include_original: bool = False) -> dict:
        d = {
            "category": self.category, "start": self.start, "end": self.end,
            "risk": self.risk, "replacement": self.replacement,
            "original_masked": mask_value(self.category, self.original),
        }
        if include_original:
            d["original"] = self.original
        return d


@dataclass
class ScrubResult:
    text: str
    findings: list[Finding] = field(default_factory=list)
    mapping: dict[str, str] = field(default_factory=dict)
    mode: str = "placeholder"

    @property
    def counts(self) -> dict[str, int]:
        return dict(Counter(f.category for f in self.findings))

    @property
    def has_high(self) -> bool:
        return any(f.risk == "high" for f in self.findings)

    def to_dict(self, include_mapping: bool = False) -> dict:
        d = {
            "text": self.text, "mode": self.mode, "counts": self.counts,
            "has_high": self.has_high,
            "findings": [f.to_dict() for f in self.findings],
        }
        if include_mapping:
            d["mapping"] = self.mapping
        return d


# ---------------------------------------------------------------- validators
def luhn_ok(digits: str) -> bool:
    if not digits.isdigit() or not 13 <= len(digits) <= 19:
        return False
    total, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        total += d
        alt = not alt
    return total % 10 == 0


_ID_WEIGHTS = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
_ID_CHECK = "10X98765432"


def cn_id_check_digit(first17: str) -> str:
    return _ID_CHECK[sum(int(a) * b for a, b in zip(first17, _ID_WEIGHTS)) % 11]


def cn_id_ok(value: str) -> bool:
    if not re.fullmatch(r"\d{17}[\dXx]", value):
        return False
    if cn_id_check_digit(value[:17]) != value[17].upper():
        return False
    year, month, day = int(value[6:10]), int(value[10:12]), int(value[12:14])
    return 1900 <= year <= 2100 and 1 <= month <= 12 and 1 <= day <= 31


def _bank_ok(value: str) -> bool:
    digits = re.sub(r"[ -]", "", value)
    return digits[0] in "3456" and len(set(digits)) > 1 and luhn_ok(digits)


def _ip_ok(value: str) -> bool:
    try:
        ipaddress.ip_address(value)
    except ValueError:
        return False
    if ":" in value:  # IPv6: require compression or full form (not times/MACs)
        return "::" in value or value.count(":") == 7
    return all(part == str(int(part)) for part in value.split("."))


def _intl_phone_ok(value: str) -> bool:
    digits = re.sub(r"\D", "", value)
    return 8 <= len(digits) <= 15 and not value.startswith(("+86", "0086"))


_ADDR_REJECT = set("是了的在和与就都也把被让给从到于为之其这那有无不没很更最已将要会能可应请住去来址")


def _address_ok(value: str) -> bool:
    return not (set(value) & _ADDR_REJECT)


def _name_ok(value: str) -> bool:
    return not any(w in value for w in ("公司", "集团", "有限", "银行", "医院", "学校"))


# ------------------------------------------------------------------- patterns
# (category, regex, group, validator-or-None)
_HAN = r"一-鿿"
# Address Han char: excludes sentence particles so "住址北京市…" starts at 北京,
# not at 住址北京 (a rejected long match would hide the valid shorter one).
_AH = r"(?:(?![是了的在和与就都也把被让给从到于为之其这那有无不没很更最已将要会能可应请住去来址])[" + _HAN + r"])"
_ADDR_TAIL = r"(?:\d{1,4}(?:栋|单元|室|楼)|-\d{1,4})*"
_PATTERNS: list[tuple[str, re.Pattern, int, object]] = [
    ("api_key", re.compile(
        r"(?<![A-Za-z0-9_-])(?:sk-ant-[A-Za-z0-9_-]{10,}|sk-(?:proj-)?[A-Za-z0-9_-]{16,}"
        r"|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
        r"|AKIA[0-9A-Z]{16}|AIza[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}"
        r"|glpat-[A-Za-z0-9_-]{16,})(?![A-Za-z0-9_-])"), 0, None),
    ("api_key", re.compile(r"(?i)\bBearer\s+([A-Za-z0-9._\-]{16,})"), 1, None),
    ("api_key", re.compile(
        r"(?i)\b(?:api[_-]?key|secret(?:[_-]?key)?|access[_-]?token|auth[_-]?token)"
        r"\s*[:=]\s*[\"']?([A-Za-z0-9._\-]{12,})"), 1, None),
    ("api_key", re.compile(r"(?:密钥|秘钥)\s*[:：=]\s*([A-Za-z0-9._\-]{6,})"), 1, None),
    ("password", re.compile(
        r"(?i)(?:password|passwd|pwd|密码|口令)\s*[:=：是]\s*[\"']?([^\s\"',;，；]{4,})"), 1, None),
    ("password", re.compile(r"https?://[^\s/:@]+:([^\s/@]{4,})@"), 1, None),
    ("cn_id", re.compile(r"(?<!\d)(\d{17}[\dXx])(?!\d)"), 1, cn_id_ok),
    ("bank_card", re.compile(r"(?<!\d)(\d{13,19})(?!\d)"), 1, _bank_ok),
    ("bank_card", re.compile(r"(?<!\d)(\d{4}(?:[ -]\d{4}){2,3}(?:[ -]\d{1,4})?)(?!\d)"), 1, _bank_ok),
    ("passport", re.compile(
        r"(?i)(?:护照号?|passport(?:\s*(?:no\.?|number))?)\s*[:：]?\s*([A-Za-z]\d{8}|\d{9})(?!\d)"), 1, None),
    ("email", re.compile(r"(?<![A-Za-z0-9._%+\-])[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}(?![A-Za-z0-9])"), 0, None),
    ("cn_mobile", re.compile(r"(?<!\d)(?:\+?86[ -]?)?1[3-9]\d{9}(?!\d)"), 0, None),
    ("cn_mobile", re.compile(r"(?<!\d)1[3-9]\d[ -]\d{4}[ -]\d{4}(?!\d)"), 0, None),
    ("plate", re.compile(
        r"(?<![A-Za-z0-9])[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼]"
        r"[A-Z][A-Z0-9]{4,5}[A-Z0-9挂学警港澳](?![A-Za-z0-9])"), 0, None),
    ("qq", re.compile(r"(?i)QQ\s*(?:号|号码)?\s*[:：]?\s*([1-9]\d{4,10})(?!\d)"), 1, None),
    ("wechat", re.compile(
        r"(?:微信号?|(?i:WeChat(?:\s*ID)?))\s*[:：]?\s*"
        r"([a-zA-Z](?=[-_a-zA-Z0-9]*[\d_-])[-_a-zA-Z0-9]{5,19})"), 1, None),
    ("address", re.compile(
        r"(?:" + _AH + r"{2,5}(?:省|自治区))?" + _AH + r"{2,4}市"
        r"(?:" + _AH + r"{1,6}(?:区|县))?(?:" + _AH + r"|[0-9]){1,20}?"
        r"(?:路|街|大道|巷|弄|胡同)\d{1,6}号" + _ADDR_TAIL), 0, _address_ok),
    ("address", re.compile(
        _AH + r"{1,6}(?:区|县)(?:" + _AH + r"|[0-9]){1,20}?"
        r"(?:路|街|大道|巷|弄|胡同)\d{1,6}号" + _ADDR_TAIL), 0, _address_ok),
    ("address", re.compile(
        r"\b\d{1,6}\s+(?:[A-Z][a-z]+\s+){1,3}"
        r"(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr)\b\.?"
        r"(?:,\s*[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)?"), 0, None),
    ("name", re.compile(
        r"(?:姓名|患者|联系人|户名|收款人|甲方|乙方|(?i:name))\s*[:：]\s*"
        r"([" + _HAN + r"]{2,4}(?![一-鿿]{0,4}(?:公司|集团|有限))|[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})"), 1, _name_ok),
    ("name", re.compile(
        r"(欧阳|司马|上官|诸葛|东方|皇甫|令狐|慕容|"
        r"[王李张刘陈杨黄周吴徐孙胡朱高林何郭马罗梁宋郑谢韩唐冯于董萧程曹袁邓许傅沈曾彭吕苏卢蒋蔡贾丁魏薛叶阎余潘杜戴夏钟汪田任姜范方石姚谭廖邹熊金陆郝孔白崔康毛邱秦江史顾侯邵孟龙万段雷钱汤尹黎易常武莫贺赖龚文])"
        r"(?:先生|女士|老师|医生|经理|主任)"), 1, None),
    ("intl_phone", re.compile(
        r"\+\d{1,3}[ -](?:\(?\d{2,4}\)?[ -])?\d{3,4}[ -]\d{4}(?!\d)"), 0, _intl_phone_ok),
    ("intl_phone", re.compile(r"(?<!\d)(?:\(\d{3}\)\s?|\d{3}-)\d{3}-\d{4}(?!\d)"), 0, None),
    ("ip", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])"), 0, _ip_ok),
    ("ip", re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{0,4}:){2,7}[0-9A-Fa-f]{0,4}(?![0-9A-Fa-f:])"), 0, _ip_ok),
]


def detect(text: str, categories: list[str] | None = None,
           exclude: list[str] | None = None) -> list[Finding]:
    """Find sensitive spans in ``text`` (sorted by position, non-overlapping)."""
    wanted = set(categories) if categories else set(CATEGORIES)
    if exclude:
        wanted -= set(exclude)
    raw: list[Finding] = []
    for category, pattern, group, validator in _PATTERNS:
        if category not in wanted:
            continue
        for m in pattern.finditer(text):
            value = m.group(group)
            if not value or (validator and not validator(value)):  # type: ignore[operator]
                continue
            raw.append(Finding(category, value, m.start(group), m.end(group),
                               RISK[category]))
    raw.sort(key=lambda f: (-_PRIORITY[f.category], -(f.end - f.start), f.start))
    accepted: list[Finding] = []
    for f in raw:
        if any(f.start < a.end and a.start < f.end for a in accepted):
            continue
        accepted.append(f)
    return sorted(accepted, key=lambda f: f.start)


# ---------------------------------------------------------------- replacement
def mask_value(category: str, value: str) -> str:
    """Partial masking that keeps just enough shape to recognise the field."""
    digits = re.sub(r"\D", "", value)
    if category == "email" and "@" in value:
        local, domain = value.split("@", 1)
        return f"{local[:1]}***@{domain}"
    if category == "password":
        return "********"
    if category == "name":
        return value[:1] + "*" * max(1, len(value) - 1)
    if category == "address":
        return value[:6] + "****" if len(value) > 6 else value[:2] + "****"
    if category == "ip":
        if ":" in value:
            return value.split(":")[0] + ":****"
        parts = value.split(".")
        return ".".join(parts[:2] + ["*", "*"]) if len(parts) == 4 else "****"
    if category == "cn_mobile" and len(digits) >= 11:
        return f"{digits[-11:-8]}****{digits[-4:]}"
    if category in ("cn_id", "bank_card", "passport") and len(value) >= 8:
        return f"{value[:4]}{'*' * (len(value) - 8)}{value[-4:]}"
    if category == "api_key" and len(value) > 8:
        return f"{value[:4]}****{value[-4:]}"
    if category == "plate":
        return f"{value[:2]}***{value[-1:]}"
    if len(value) > 4:
        return f"{value[:2]}***{value[-2:]}"
    return "***"


def _rng(seed: int, value: str) -> random.Random:
    digest = hashlib.sha256(f"{seed}:{value}".encode()).hexdigest()
    return random.Random(int(digest[:16], 16))


def _luhn_check_digit(prefix: str) -> str:
    for d in "0123456789":
        if luhn_ok(prefix + d):
            return d
    return "0"  # pragma: no cover


_FAKE_NAMES = ["张三", "李四", "王五", "赵六", "陈七", "刘八"]


def fake_value(category: str, value: str, seed: int = 42) -> str:
    """Deterministic, format-preserving fake (same input -> same fake)."""
    rng = _rng(seed, value)
    for _ in range(20):
        if category == "cn_mobile":
            fake = "1" + rng.choice("3456789") + "".join(rng.choices(string.digits, k=9))
        elif category == "cn_id":
            body = (f"110101{rng.randint(1970, 2005):04d}{rng.randint(1, 12):02d}"
                    f"{rng.randint(1, 28):02d}{rng.randint(0, 999):03d}")
            fake = body + cn_id_check_digit(body)
        elif category == "bank_card":
            prefix = "622202" + "".join(rng.choices(string.digits, k=9))
            fake = prefix + _luhn_check_digit(prefix)
        elif category == "email":
            fake = f"user{rng.randint(1000, 9999)}@example.com"
        elif category == "api_key":
            body = "".join(rng.choices(string.ascii_letters + string.digits, k=20))
            fake = ("ghp_" + body) if value.startswith("ghp_") else ("sk-fake-" + body)
        elif category == "password":
            fake = f"Fake!Pass{rng.randint(1000, 9999)}"
        elif category == "ip":
            fake = (f"2001:db8::{rng.randint(1, 9999):x}" if ":" in value
                    else f"192.0.2.{rng.randint(1, 254)}")
        elif category == "plate":
            fake = "京A" + "".join(rng.choices(string.ascii_uppercase + string.digits, k=5))
        elif category == "qq":
            fake = str(rng.randint(100000, 99999999))
        elif category == "wechat":
            fake = "wx_fake_" + "".join(rng.choices(string.ascii_lowercase + string.digits, k=6))
        elif category == "name":
            fake = "John Doe" if value.isascii() else rng.choice(_FAKE_NAMES)
        elif category == "address":
            fake = "123 Example Street" if value.isascii() else "示例市示例区示例路1号"
        elif category == "passport":
            fake = "E" + "".join(rng.choices(string.digits, k=8))
        elif category == "intl_phone":
            fake = f"+1 555-010-{rng.randint(1000, 9999)}"
        else:  # pragma: no cover
            fake = "***"
        if fake != value:
            return fake
    return fake  # pragma: no cover


def placeholder_for(category: str, index: int, lang: str = "zh") -> str:
    label = t(lang, f"ph_{category}")
    if normalize_lang(lang) == "zh":
        return f"[{label}{index}]"
    return f"[{label}_{index}]"


def scrub(text: str, mode: str = "placeholder", lang: str = "zh", seed: int = 42,
          categories: list[str] | None = None,
          exclude: list[str] | None = None) -> ScrubResult:
    """Replace every detected span according to ``mode``.

    ``placeholder``/``fake`` dedupe identical values and build a
    replacement -> original mapping usable by :func:`restore`.
    """
    if mode not in MODES:
        raise ValueError(f"unknown mode: {mode!r} (expected one of {MODES})")
    lang = normalize_lang(lang)
    findings = detect(text, categories, exclude)
    mapping: dict[str, str] = {}
    seen: dict[tuple[str, str], str] = {}
    counters: Counter = Counter()
    for f in findings:
        key = (f.category, f.original)
        if key in seen:
            f.replacement = seen[key]
            continue
        if mode == "mask":
            f.replacement = mask_value(f.category, f.original)
        elif mode == "fake":
            f.replacement = fake_value(f.category, f.original, seed)
            mapping[f.replacement] = f.original
        else:
            counters[f.category] += 1
            f.replacement = placeholder_for(f.category, counters[f.category], lang)
            mapping[f.replacement] = f.original
        seen[key] = f.replacement
    out, cursor = [], 0
    for f in findings:
        out.append(text[cursor:f.start])
        out.append(f.replacement)
        cursor = f.end
    out.append(text[cursor:])
    return ScrubResult("".join(out), findings, mapping, mode)


def restore(text: str, mapping: dict[str, str]) -> tuple[str, int]:
    """Swap placeholders/fakes in an AI reply back to real values.

    Returns ``(restored_text, number_of_replacements)``. Longest keys first
    so ``[手机号10]`` is never clobbered by ``[手机号1]``.
    """
    count = 0
    for key in sorted(mapping, key=len, reverse=True):
        hits = text.count(key)
        if hits:
            text = text.replace(key, mapping[key])
            count += hits
    return text, count


# --------------------------------------------------------------------- report
def format_report(result: ScrubResult, lang: str = "zh") -> str:
    lang = normalize_lang(lang)
    lines = [f"== {t(lang, 'title')} · {t(lang, 'report')} =="]
    if not result.findings:
        lines.append(t(lang, "none"))
    else:
        lines.append(t(lang, "found", n=len(result.findings)))
        by_cat: dict[str, list[Finding]] = {}
        for f in result.findings:
            by_cat.setdefault(f.category, []).append(f)
        for category in CATEGORIES:
            items = by_cat.get(category)
            if not items:
                continue
            positions = ", ".join(f"{f.start}-{f.end}" for f in items)
            lines.append(
                f"- {t(lang, 'cat_' + category)} ({category})"
                f" x{len(items)}"
                f" · {t(lang, 'risk')}: {t(lang, items[0].risk)}"
                f" · {t(lang, 'position')}: {positions}"
                f" · {items[0].replacement}")
        if result.has_high:
            lines.append(t(lang, "warning"))
        if result.mode == "placeholder":
            lines.append(t(lang, "placeholder_note"))
    lines.append(t(lang, "disclaimer"))
    return "\n".join(lines)
