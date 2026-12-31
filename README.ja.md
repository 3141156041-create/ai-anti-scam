
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — AI詐欺防止アシスタント

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

不審なメッセージや通話の文字起こしを貼ると、リスクスコア、詐欺サイン、疑われる詐欺の種類、わかりやすい対処法を表示します。AI顔・声クローン詐欺から親を守るために。

## 機能

- 14カテゴリ：緊急性、送金要求、認証コード、なりすまし、秘密要求、脅迫、AI顔・声クローン文脈、必ず儲かる投資、フィッシング、ギフトカード／暗号資産、緊急事態、パスワード要求、画面共有／遠隔操作、口座凍結
- 典型手口の組み合わせボーナス
- 0–100スコアと低／中／高／非常に高い、一致した証拠付き
- 詐欺タイプ＋具体的アドバイス（家族の合言葉、既知番号へかけ直し、コードを渡さない）
- UI 10言語 `--lang`、検出キーワードは10言語対応
- 依存なし・完全オフライン、JSON出力と終了コード対応

## 使い方

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang ja --for-parents "paste suspicious message here"
ai-anti-scam --lang ja --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang ja --json
PYTHONPATH=src python3 -m ai_anti_scam --lang ja --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## 検出サイン

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## 親御さんへ

まず止まる、独立に確認、それから決める。家族だけの合言葉を決め、ビデオ／音声でお金の話なら合言葉、横を向く・手を振る・私的な質問で確認。本物の家族は秘密の即時送金や認証コードを急かしません。

## 限界

ルールベースの補助のみ。新手口を見逃したり、正当な緊急連絡を誤検出することがあります。本人確認や警察・銀行確認の代わりにはなりません。

## テスト

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
