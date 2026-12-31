🧽 ai-privacy-scrub — Удаляйте личные данные перед отправкой в ИИ

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Хотите, чтобы ИИ проверил договор, медкарту или переписку, но не отдавать телефоны, удостоверения, банковские карты и API-ключи? ai-privacy-scrub удаляет их локально: ноль зависимостей, без сети.

## Установка и использование

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang ru --demo
ai-privacy-scrub --lang ru --mode mask "phone 13812345678"
ai-privacy-scrub --lang ru --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang ru --map map.json --file reply.txt
ai-privacy-scrub --lang ru --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

Полная документация: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
