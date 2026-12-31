
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — KI-Anti-Betrugs-Assistent

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Verdächtige Nachricht oder Gesprächsprotokoll einfügen und Risikowert, Signale, wahrscheinliche Betrugsart und klare Ratschläge erhalten — damit Eltern vor einer Überweisung anhalten und prüfen, besonders bei KI-Gesichts-/Stimmenklonen.

## Funktionen

- 14 Signale: Dringlichkeit, Überweisung, Bestätigungscode, Identitätsmissbrauch, Geheimhaltung, Drohungen, KI-Gesicht/Stimmenklon, garantierte Rendite, Phishing, Geschenkkarten/Krypto, Notfall, Passwörter, Bildschirmfreigabe/Fernsteuerung, Konto eingefroren
- Bonus für klassische Kombinationen
- Wert 0–100 und Stufe Niedrig/Mittel/Hoch/Kritisch mit Belegen
- Betrugsart + Ratschläge (Familien-Codewort, bekannte Nummer anrufen, nie Codes teilen)
- 10 UI-Sprachen per `--lang`; Erkennung in allen 10 Sprachen
- Keine Abhängigkeiten, komplett offline, JSON und Exit-Codes

## Nutzung

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang de --for-parents "paste suspicious message here"
ai-anti-scam --lang de --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang de --json
PYTHONPATH=src python3 -m ai_anti_scam --lang de --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Signale

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## Für Eltern

Anhalten, unabhängig prüfen, dann entscheiden. Familien-Codewort vereinbaren; bei Video/Stimme abfragen oder Kopf drehen, winken, private Frage stellen. Echte Familie drängt nicht zu heimlicher Überweisung oder Codes.

## Grenzen

Nur Regelhilfe: neue Skripte können übersehen, echte Eilnachrichten markiert werden. Ersetzt keine Identitäts-, Polizei- oder Bankprüfung.

## Tests

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
