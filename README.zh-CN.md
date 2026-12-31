
> 🖥️ **简约窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 双击打开简约窗口——一键从剪贴板粘贴并检测（需你点击授权）、示例一键试、大白话模式（给爸妈）直白结论加风险等级；打开时自动检查软件更新（侧边栏也可手动查），10 大语言。带参数运行仍是原命令行，`--tk` 为旧窗口。

![窗口](screenshots/window-main.png)
🛡️ ai-anti-scam — AI 防骗助手

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载对应系统的包（`ai-anti-scam-windows.exe` / `ai-anti-scam-macos` / `ai-anti-scam-linux`），双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：双击对应系统的启动脚本（`start-windows.bat` / `start-mac.command`），或运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


把可疑消息或通话转写粘贴进来，得到风险评分、命中的诈骗信号、疑似骗局类型和大白话应对建议——专为帮爸妈在转账前先停、先核实而做，尤其防 AI 换脸/克隆声音诈骗。

## 功能

- 14 类信号：紧迫感、转账要求、验证码索要、冒充身份（家人/领导/警察/银行）、要求保密、威胁、AI换脸/克隆声音语境、稳赚投资、钓鱼链接/二维码、礼品卡/虚拟币付款、突发紧急事件、密码/银行卡索要、屏幕共享/远程控制、账户冻结话术
- 经典话术组合加分（冒充+转账+保密+紧迫……）
- 风险评分 0–100 与等级：低/中/高/极高，附命中原文证据
- 疑似骗局类型 + 针对性建议（家人暗号、用已知号码回拨、验证码谁都不给……）
- 10 种界面语言 `--lang` 切换；检测关键词覆盖 10 种语言，与界面语言无关
- 零依赖；检测完全离线、文本不出本机（只有可选的软件更新检查联网：`ai-anti-scam update`）；支持 JSON 输出与退出码，方便自动化

## 用法

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang zh --for-parents "paste suspicious message here"
ai-anti-scam --lang zh --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang zh --json
PYTHONPATH=src python3 -m ai_anti_scam --lang zh --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## 检测信号

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## 给爸妈的话

先停、先核实、再决定。和家人约定一句只有家里人知道的暗号——视频/语音一谈钱先对暗号，也可让对方转头、挥手、回答私密问题。真家人不会催你瞒着所有人马上转账，更不会向你要验证码。

## 局限

仅为规则辅助：可能漏掉新话术，也可能误报真紧急消息；不能验证身份，不能替代警方/银行核实。拿不准就挂断，用早就存好的号码回拨。报警 110 / 反诈专线 96110。

## 测试

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.

## 版权与许可证

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)。MIT 许可证（见 `LICENSE`）；使用与分发
必须保留版权声明与水印（`MUSE-WM-f861e5d2-5b696be2`），名称/图标不随 MIT 授权。详见
`NOTICE.md`；防篡改校验：`python pack_entry.py --verify-integrity`。
