🧽 ai-privacy-scrub — احذف البيانات الشخصية قبل لصقها في ذكاء اصطناعي

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

تريد أن يراجع ذكاء اصطناعي عقدًا أو سجلًا طبيًا أو محادثة، دون تسليم أرقام الهواتف والهويات والبطاقات البنكية ومفاتيح API. يزيلها ai-privacy-scrub محليًا: دون تبعيات ودون شبكة.

## التثبيت والاستخدام

```bash
pip install -e .            # or: PYTHONPATH=src
ai-privacy-scrub --lang ar --demo
ai-privacy-scrub --lang ar --mode mask "phone 13812345678"
ai-privacy-scrub --lang ar --file contract.txt --map-out map.json > clean.txt
ai-privacy-scrub restore --lang ar --map map.json --file reply.txt
ai-privacy-scrub --lang ar --check --file draft.txt   # exit 2 = high-risk
```

`--mode placeholder` (default) replaces values with restorable tags like `[PHONE_1]`; `--mode mask` gives `138****5678`; `--mode fake` generates format-preserving fakes. Detection covers national ID / bank card (checksum-validated), API keys, passwords, phones, email, IP, plates, QQ/WeChat, addresses, names and passports.

التوثيق الكامل: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md)

Support: https://afdian.com/a/musediary

MIT License.
