
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — AI Anti-Scam Assistant

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `ai-anti-scam-windows.exe`（Windows）/ `ai-anti-scam-macos` / `ai-anti-scam-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


Paste a suspicious message or call transcript. Get a risk score, the scam signals found, the likely scam type, and plain-language advice — built to help parents pause and verify before sending money, especially against AI face/voice-clone scams.

## Features

- 14 signal categories: urgency, transfer requests, verification codes, impersonation (family/boss/police/bank), secrecy, threats, AI face/voice-clone context, guaranteed-profit investment, phishing links/QR, gift-card/crypto payment, sudden emergencies, password/card requests, screen-sharing/remote control, account-freeze claims
- Combination bonuses for classic scripts (impersonation + transfer + secrecy + urgency…)
- Risk score 0–100 and level: Low / Medium / High / Critical, with matched evidence
- Likely scam type + targeted advice (family safe-word, call back on a known number, never share codes…)
- 10 UI languages with `--lang`; detection keywords cover all 10 languages regardless of UI language
- Zero dependencies, fully offline, no text leaves your machine. JSON output and exit codes for automation

## Usage

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang en --for-parents "paste suspicious message here"
ai-anti-scam --lang en --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang en --json
PYTHONPATH=src python3 -m ai_anti_scam --lang en --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Signals detected

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## For parents

Pause, verify independently, then decide. Agree a family safe-word only you know — on any video/voice money request, ask for it, or ask them to turn their head, wave, and answer a private question. Real family never rushes you to secretly send money or share a verification code.

## Limits

Rule-based aid only: it can miss new scripts and can flag legitimate urgent messages. It cannot verify identity or replace police/bank checks. If unsure, hang up and call back on a number you already trust. In China: 110 / anti-fraud 96110.

## Tests

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
