
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-privacy-scrub-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🧽 ai-privacy-scrub — Persönliche Daten entfernen, bevor sie in eine KI wandern

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Eine KI soll Vertrag, Krankenakte oder Chatverlauf prüfen – aber ohne Telefonnummern, Ausweise, Bankkarten und API-Schlüssel. ai-privacy-scrub entfernt sie lokal: keine Abhängigkeiten, kein Netzwerk.

## Installation und Nutzung

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang de --demo
ai-privacy-scrub --lang de --mode mask "phone 13812345678"
ai-privacy-scrub --lang de --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang de --map map.json --file reply.txt
ai-privacy-scrub --lang de --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

Vollständige Dokumentation: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
