
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — AI 사기 방지 도우미

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

의심스러운 메시지나 통화 기록을 붙여넣으면 위험 점수, 사기 신호, 의심 유형, 쉬운 대처법을 알려줍니다. AI 얼굴/목소리 복제 사기로부터 부모님을 지키기 위해 만들었습니다.

## 기능

- 14개 신호: 긴급함, 송금 요구, 인증번호, 신분 사칭, 비밀 요구, 협박, AI 얼굴/목소리 맥락, 보장 수익 투자, 피싱 링크/QR, 기프트카드/가상화폐, 긴급 상황, 비밀번호 요구, 화면 공유/원격 제어, 계좌 동결
- 전형적 수법 조합 가산점
- 0–100 점수와 낮음/중간/높음/매우 높음, 일치 근거 포함
- 사기 유형 + 맞춤 조언(가족 암호, 아는 번호로 재통화, 코드 공유 금지)
- UI 10개 언어 `--lang`, 탐지 키워드 10개 언어 지원
- 의존성 없음, 완전 오프라인, JSON 출력과 종료 코드

## 사용법

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang ko --for-parents "paste suspicious message here"
ai-anti-scam --lang ko --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang ko --json
PYTHONPATH=src python3 -m ai_anti_scam --lang ko --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## 탐지 신호

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## 부모님께

먼저 멈추고, 따로 확인한 뒤 결정하세요. 가족만 아는 암호를 정하고 영상/음성 돈 요청 시 암호, 고개 돌리기, 손 흔들기, 사적인 질문으로 확인하세요. 진짜 가족은 비밀 송금이나 인증번호를 재촉하지 않습니다.

## 한계

규칙 기반 보조 도구입니다. 새 수법을 놓치거나 정상 긴급 메시지를 오탐할 수 있으며 신원 확인이나 경찰/은행 확인을 대신하지 못합니다.

## 테스트

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
