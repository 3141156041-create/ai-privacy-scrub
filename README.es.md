🧽 ai-privacy-scrub — Elimina datos personales antes de pegarlos en una IA

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Quieres que una IA revise un contrato, un historial médico o un chat, sin entregar teléfonos, documentos, tarjetas ni claves API. ai-privacy-scrub los elimina localmente: cero dependencias, sin red.

## Instalación y uso

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang es --demo
ai-privacy-scrub --lang es --mode mask "phone 13812345678"
ai-privacy-scrub --lang es --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang es --map map.json --file reply.txt
ai-privacy-scrub --lang es --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

Documentación completa: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
