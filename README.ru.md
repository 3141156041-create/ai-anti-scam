
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — ИИ-помощник против мошенников

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Вставьте подозрительное сообщение или расшифровку звонка — получите оценку риска, признаки, вероятный тип мошенничества и понятные советы. Чтобы родители остановились и проверили, особенно при ИИ-клонах лица/голоса.

## Возможности

- 14 признаков: срочность, перевод, код подтверждения, выдача себя, секретность, угрозы, контекст ИИ-лица/голоса, гарантированная прибыль, фишинг, подарочные карты/крипто, чрезвычайная ситуация, пароли, демонстрация экрана/удалённый доступ, заморозка счёта
- Бонус за классические комбинации
- Оценка 0–100 и уровень Низкий/Средний/Высокий/Критический с доказательствами
- Тип мошенничества + советы (семейное кодовое слово, перезвон на известный номер, никогда не сообщать коды)
- 10 языков интерфейса `--lang`; обнаружение на всех 10 языках
- Без зависимостей, полностью офлайн, JSON и коды выхода

## Использование

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang ru --for-parents "paste suspicious message here"
ai-anti-scam --lang ru --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang ru --json
PYTHONPATH=src python3 -m ai_anti_scam --lang ru --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Признаки

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## Для родителей

Пауза, независимая проверка, затем решение. Договоритесь о семейном кодовом слове; по видео/голосу спрашивайте его или попросите повернуть голову, помахать, ответить на личный вопрос. Настоящая семья не торопит с тайным переводом и не просит коды.

## Ограничения

Только помощь по правилам: может пропустить новые сценарии или отметить настоящее срочное сообщение. Не проверяет личность и не заменяет полицию/банк.

## Тесты

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
