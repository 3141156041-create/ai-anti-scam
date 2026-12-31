
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — Asistente antiestafas con IA

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Pega un mensaje sospechoso o la transcripción de una llamada y obtén puntuación de riesgo, señales, tipo probable de estafa y consejos claros. Pensado para que los padres pausen y verifiquen, sobre todo ante estafas con cara/voz clonada por IA.

## Funciones

- 14 señales: urgencia, transferencia, código de verificación, suplantación, secreto, amenazas, contexto IA cara/voz, inversión garantizada, phishing, tarjetas regalo/cripto, emergencia, contraseñas, pantalla compartida/control remoto, cuenta congelada
- Bonificación por combinaciones clásicas
- Puntuación 0–100 y nivel Bajo/Medio/Alto/Crítico con evidencias
- Tipo de estafa + consejos (palabra secreta familiar, llamar a número conocido, nunca compartir códigos)
- 10 idiomas de interfaz con `--lang`; detección en los 10 idiomas
- Sin dependencias, totalmente offline, salida JSON y códigos de salida

## Uso

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang es --for-parents "paste suspicious message here"
ai-anti-scam --lang es --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang es --json
PYTHONPATH=src python3 -m ai_anti_scam --lang es --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Señales

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## Para padres

Pausa, verifica por tu cuenta y luego decide. Acuerda una palabra secreta familiar; en video/voz pide esa palabra, girar la cabeza, saludar y responder algo privado. La familia real no apura envíos secretos ni pide códigos.

## Límites

Ayuda por reglas: puede perder guiones nuevos o marcar mensajes legítimos urgentes. No verifica identidad ni sustituye a policía/banco.

## Pruebas

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
