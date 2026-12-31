
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — Assistant anti-arnaque IA

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Collez un message suspect ou la transcription d'un appel : score de risque, signaux, type d'arnaque probable et conseils simples. Pour aider les parents à faire une pause et vérifier, surtout face aux visages/voix clonés par IA.

## Fonctionnalités

- 14 signaux : urgence, virement, code de vérification, usurpation, secret, menaces, contexte IA visage/voix, investissement garanti, phishing, cartes cadeaux/crypto, urgence soudaine, mots de passe, partage d'écran/contrôle à distance, compte gelé
- Bonus pour les combinaisons classiques
- Score 0–100 et niveau Faible/Moyen/Élevé/Critique avec preuves
- Type d'arnaque + conseils (mot secret familial, rappeler un numéro connu, ne jamais partager de code)
- 10 langues d'interface `--lang` ; détection dans les 10 langues
- Zéro dépendance, 100 % hors ligne, JSON et codes de sortie

## Usage

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang fr --for-parents "paste suspicious message here"
ai-anti-scam --lang fr --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang fr --json
PYTHONPATH=src python3 -m ai_anti_scam --lang fr --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Signaux

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## Pour les parents

Pause, vérifiez indépendamment, puis décidez. Convenez d'un mot secret familial ; en vidéo/voix demandez-le, ou de tourner la tête, saluer, répondre à une question privée. La vraie famille ne presse pas d'envoi secret ni de code.

## Limites

Aide par règles : peut manquer de nouveaux scripts ou signaler un vrai message urgent. Ne vérifie pas l'identité et ne remplace ni police ni banque.

## Tests

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
