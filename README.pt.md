
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-privacy-scrub-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🧽 ai-privacy-scrub — Remova dados pessoais antes de colar numa IA

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Quer que uma IA reveja um contrato, processo clínico ou conversa, sem entregar telefones, documentos, cartões nem chaves API. O ai-privacy-scrub remove tudo localmente: zero dependências, sem rede.

## Instalação e uso

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang pt --demo
ai-privacy-scrub --lang pt --mode mask "phone 13812345678"
ai-privacy-scrub --lang pt --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang pt --map map.json --file reply.txt
ai-privacy-scrub --lang pt --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

Documentação completa: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
