
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-privacy-scrub-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🧽 ai-privacy-scrub — 发给 AI 前，一键脱敏

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `ai-privacy-scrub-windows.exe`（Windows）/ `ai-privacy-scrub-macos` / `ai-privacy-scrub-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


想让 AI 帮你看合同、病历、聊天记录，又怕把手机号、身份证、银行卡、API 密钥一起贴出去？**ai-privacy-scrub** 在本地一条命令先脱敏：零依赖、不联网，原文永不离开你的电脑。

核心卖点是**可还原占位符**：发给 AI 的是 `[手机号1]`，AI 回复后用 `restore` 在本地把真值换回来。AI 知道"打给这个人"，但永远看不到号码。

## 功能

- **14 类检测**：身份证号（GB 11643 校验位）、银行卡号（Luhn 校验）、API 密钥（`sk-…`、`ghp_…`、`AKIA…`、Bearer、`api_key=…`）、密码字段与 URL 凭据、手机号、国际电话、邮箱、IPv4/IPv6、车牌号、QQ 号、微信号、地址（中英文模式）、姓名（标签/称谓上下文）、护照号
- **低误报**：校验位把关，普通 16 位订单号不会被当银行卡；QQ/微信/姓名只在有明确标签或称谓时才检出
- **三种替换模式**：`mask` 打码（`138****5678`）、`placeholder` 占位符（`[手机号1]`，可还原，同值同号）、`fake` 假数据（格式相同、甚至能过身份证/Luhn 校验，`--seed` 可复现）
- **还原**：`restore` 子命令把 AI 回复里的占位符换回真值；长占位符优先，`[手机号10]` 不会被 `[手机号1]` 误伤
- **检测报告**：每类数量、位置、风险等级（高/中/低）、高危警告
- **方便接脚本**：`--json` 输出（原文已打码）、`--check` 退出码（`0` 干净 · `1` 有检出 · `2` 有高危）
- **10 大语言** `--lang` 切换（中英日韩西法德葡俄阿），不指定时按输入文本自动识别
- 零依赖，纯 Python ≥3.10，完全离线

## 用法

```bash
pip install -e .            # 或免安装运行：PYTHONPATH=src

ai-privacy-scrub --demo
ai-privacy-scrub "手机13812345678，身份证110101199003071233"
# 手机[手机号1]，身份证[身份证1]

ai-privacy-scrub --mode mask "手机13812345678"        # 手机138****5678
ai-privacy-scrub --mode fake --file 合同.txt          # 格式相同的假数据

# 完整流程：脱敏 -> 问 AI -> 还原
ai-privacy-scrub --file 合同.txt --map-out map.json > 脱敏版.txt
#   ……把脱敏版.txt 贴给任意 AI，回复存为 回复.txt……
ai-privacy-scrub restore --map map.json --file 回复.txt

cat 聊天记录.txt | ai-privacy-scrub --report          # 报告走 stderr，不污染管道
ai-privacy-scrub --check --file 草稿.txt; echo $?     # 2 = 含高危信息
PYTHONPATH=src python3 -m ai_privacy_scrub --demo
```

> ⚠️ `map.json` 含真值，务必自己保管，绝不要和脱敏文本一起上传。

```python
from ai_privacy_scrub import scrub, restore

result = scrub("手机13812345678，请回电13812345678")
print(result.text)        # 手机[手机号1]，请回电[手机号1]
print(result.counts)      # {'cn_mobile': 2}
restored, n = restore("已回拨 [手机号1]", result.mapping)
print(restored)           # 已回拨 13812345678
```

## 与已有工具配合

- **贴给任何 AI 之前**（ChatGPT/Claude/Kimi/DeepSeek…）：先脱敏、后还原，就是这个工具的全部意义。
- **[agent-guard](https://github.com/3141156041-create/agent-guard)** 管智能体"能做什么"，ai-privacy-scrub 管你"给它看什么"。
- **[ai-anti-scam](https://github.com/3141156041-create/ai-anti-scam)**：先查可疑消息的诈骗信号，分享截图前再脱敏自己的信息。
- **[memory-vault](https://github.com/3141156041-create/memory-vault)**：映射表和脱敏笔记一起放本地第二大脑。
- **[ai-wallet-guard](https://github.com/3141156041-create/ai-wallet-guard)**：问 AI 交易问题前，钱包地址和密钥同样先脱敏。

## 窗口版与在线更新（v0.2.0）

双击下载的程序（或无参数运行）打开简约窗口：**一键粘贴**读取剪贴板（只在你点击时读），输入时**自动检测敏感信息并按类型计数**，再**一键脱敏**（打码 / 占位符 / 假数据）、**一键复制结果**；内置示例一键试，还原页在本机把占位符换回真值。全程在本机处理，原文不上传。窗口会查 GitHub Releases 有无新版并可一键下载（离线不影响脱敏），侧边栏也可手动检查。命令行对应：`ai-privacy-scrub update [--download]` 检查/下载新版，`--tk` 打开经典窗口，`--self-test` 无界面冒烟测试。10 大语言含阿拉伯语（RTL），深色模式自动适配。

## 局限

规则检测可能漏检：无上下文的人名（"小明说…"）、没有路号的地址、新格式的密钥；也可能偶尔多删。发送前请人工扫一遍——报告告诉你抓到了什么，不保证没漏什么。

## 路线图

- [ ] 浏览器插件：任意 AI 对话框一键脱敏
- [ ] 剪贴板监听：复制时自动脱敏（可选开启，纯本地）
- [ ] 更多地区：欧盟 IBAN / 美国 SSN / 日本 My Number（带校验）
- [ ] 自定义词典（家人/公司名）与白名单
- [ ] DOCX/PDF 抽文本后脱敏

## 测试

```bash
python3 -m unittest discover -s tests -v   # 或：python3 -m pytest -q
```

## 支持

如果它帮你避免了一次泄露，欢迎赞助：https://afdian.com/a/musediary

MIT License.

## 版权与许可证

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)。MIT 许可证（见 `LICENSE`）；使用与分发
必须保留版权声明与水印（`MUSE-WM-fe227731-205cfa72`），名称/图标不随 MIT 授权。详见
`NOTICE.md`；防篡改校验：`python pack_entry.py --verify-integrity`。
