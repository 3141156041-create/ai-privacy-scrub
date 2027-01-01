# Privacy Scrub

> 🖥️ **图形窗口版**：下载 Releases 的 `ai-privacy-scrub-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🧽 ai-privacy-scrub — Scrub personal data before you paste it into an AI

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `ai-privacy-scrub-windows.exe`（Windows）/ `ai-privacy-scrub-macos` / `ai-privacy-scrub-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


You want an AI to review a contract, a medical record, or a chat log — but pasting it means handing over phone numbers, ID numbers, bank cards and API keys. **ai-privacy-scrub** removes them locally first, in one command, with zero dependencies and no network. Nothing ever leaves your machine.

The killer feature is **restorable placeholders**: send `[PHONE_1]` / `[手机号1]` to the AI, then swap the real values back into its reply locally with `restore`. The AI still understands "call this person", but never sees the number.

## Features

- **14 categories**: Chinese national ID (GB 11643 checksum), bank card (Luhn), API keys (`sk-…`, `ghp_…`, `AKIA…`, Bearer tokens, `api_key=…`), password fields & URL credentials, Chinese mobile, international phone, email, IPv4/IPv6, Chinese license plate, QQ, WeChat ID, postal address (CN + EN patterns), names (label/title context), passport
- **Low false positives**: checksum validators mean a random 16-digit order number is *not* treated as a bank card; QQ/WeChat/name only fire next to an explicit label or title
- **3 replacement modes**: `mask` (`138****5678`), `placeholder` (`[手机号1]`, restorable, same value → same tag), `fake` (format-preserving fakes that even pass ID/Luhn checksums, deterministic per `--seed`)
- **Restore**: `restore` subcommand puts real values back into the AI's reply; longest-placeholder-first so `[手机号10]` is never clobbered by `[手机号1]`
- **Detection report**: per-category counts, positions, risk level (high/medium/low), high-risk warning
- **Script-friendly**: `--json` output (originals masked), `--check` exit codes (`0` clean · `1` findings · `2` high-risk)
- **10 UI languages** with `--lang` (zh en ja ko es fr de pt ru ar), auto-detected from input text when omitted
- Zero dependencies, pure Python ≥3.10, fully offline

## Usage

```bash
pip install -e .            # or run without installing: PYTHONPATH=src

ai-privacy-scrub --demo
ai-privacy-scrub "手机13812345678，身份证110101199003071233"
# 手机[手机号1]，身份证[身份证1]

ai-privacy-scrub --mode mask "手机13812345678"        # 手机138****5678
ai-privacy-scrub --mode fake --file contract.txt      # format-preserving fakes

# The full workflow: scrub -> ask AI -> restore
ai-privacy-scrub --file contract.txt --map-out map.json > clean.txt
#   ... paste clean.txt into any AI, save its reply as reply.txt ...
ai-privacy-scrub restore --map map.json --file reply.txt

cat chat.txt | ai-privacy-scrub --lang en --report    # report goes to stderr
ai-privacy-scrub --check --file draft.txt; echo $?    # 2 = high-risk inside
ai-privacy-scrub --json "call +1 415-555-0132"
PYTHONPATH=src python3 -m ai_privacy_scrub --demo
```

> ⚠️ `map.json` contains the real values — keep it private, never upload it with the scrubbed text.

```python
from ai_privacy_scrub import scrub, restore

result = scrub("手机13812345678，请回电13812345678")
print(result.text)        # 手机[手机号1]，请回电[手机号1]
print(result.counts)      # {'cn_mobile': 2}
restored, n = restore("已回拨 [手机号1]", result.mapping)
print(restored)           # 已回拨 13812345678
```

## Works well with the other tools

- **Before pasting into any AI** (ChatGPT/Claude/Kimi/DeepSeek…): scrub first, restore after — that's the whole point.
- **[agent-guard](https://github.com/3141156041-create/agent-guard)** guards what an agent *does*; ai-privacy-scrub guards what you *show* it.
- **[ai-anti-scam](https://github.com/3141156041-create/ai-anti-scam)**: check a suspicious message for scam signals, and scrub your own details before sharing screenshots of it.
- **[memory-vault](https://github.com/3141156041-create/memory-vault)**: keep the mapping file in your local vault next to the scrubbed notes.
- **[ai-wallet-guard](https://github.com/3141156041-create/ai-wallet-guard)**: wallet addresses + keys deserve the same treatment before asking an AI about a transaction.

## Window app & updates (v0.2.0)

Double-clicking the downloaded binary (or running with no arguments) opens a clean minimal window: **Paste in one click** reads the clipboard (only when you click), sensitive data is **auto-detected with per-kind counts** as you type, then **Scrub in one click** (mask / placeholders / fake data) and **Copy result** in one click. A sample is built in for a one-click try, and the Restore page swaps placeholders back locally. Everything runs on this computer; originals are never uploaded. The window checks GitHub Releases for a newer version and can download it in one click (offline never blocks scrubbing); the sidebar also has a manual check. CLI equivalents: `ai-privacy-scrub update [--download]`, `--tk` for the classic window, `--self-test` for a headless smoke test. 10 UI languages including Arabic (RTL), dark mode follows the system.

## Limits

Rule-based detection can miss things: names without context ("小明说…"), addresses without road/number, novel secret formats. It can also occasionally over-redact. Always eyeball the scrubbed text before sending — the report tells you what was caught, not what was missed.

## Roadmap

- [ ] Browser extension: one-click scrub in any AI chat box
- [ ] Clipboard watcher: auto-scrub on copy (opt-in, local only)
- [ ] More regions: EU IBAN / US SSN / JP My Number with checksums
- [ ] Custom dictionaries (your family/company names) and allowlists
- [ ] DOCX/PDF text extraction before scrubbing

## Tests

```bash
python3 -m unittest discover -s tests -v   # or: python3 -m pytest -q
```

## Support

If this saved you from leaking something, consider sponsoring: https://afdian.com/a/musediary

MIT License.

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-fe227731-205cfa72`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
