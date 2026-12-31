
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-privacy-scrub-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🧽 ai-privacy-scrub — AI에 붙여넣기 전에 개인정보를 한 번에 가리기

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

계약서·진료 기록·채팅을 AI에게 보여주고 싶지만 전화번호·신분증·은행카드·API 키는 넘기고 싶지 않을 때. ai-privacy-scrub이 로컬에서 한 번에 제거합니다. 의존성 없음, 네트워크 없음.

## 설치와 사용법

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang ko --demo
ai-privacy-scrub --lang ko --mode mask "phone 13812345678"
ai-privacy-scrub --lang ko --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang ko --map map.json --file reply.txt
ai-privacy-scrub --lang ko --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

전체 문서: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
