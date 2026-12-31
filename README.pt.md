
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — Assistente anti-golpe com IA

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

Cole uma mensagem suspeita ou transcrição de chamada e receba pontuação de risco, sinais, tipo provável de golpe e conselhos claros — para pais pausarem e verificarem, sobretudo contra rosto/voz clonados por IA.

## Recursos

- 14 sinais: urgência, transferência, código de verificação, falsificação, segredo, ameaças, contexto IA rosto/voz, investimento garantido, phishing, vale-presente/cripto, emergência, senhas, compartilhar tela/controle remoto, conta congelada
- Bônus para combinações clássicas
- Pontuação 0–100 e nível Baixo/Médio/Alto/Crítico com evidências
- Tipo de golpe + conselhos (palavra secreta familiar, ligar para número conhecido, nunca compartilhar códigos)
- 10 idiomas de interface com `--lang`; detecção nos 10 idiomas
- Sem dependências, totalmente offline, JSON e códigos de saída

## Uso

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang pt --for-parents "paste suspicious message here"
ai-anti-scam --lang pt --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang pt --json
PYTHONPATH=src python3 -m ai_anti_scam --lang pt --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## Sinais

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## Para pais

Pause, verifique por conta própria e depois decida. Combine uma palavra secreta familiar; em vídeo/voz peça-a ou virar a cabeça, acenar e responder algo privado. Família de verdade não apressa envio secreto nem pede códigos.

## Limites

Ajuda por regras: pode perder roteiros novos ou marcar mensagens urgentes legítimas. Não verifica identidade nem substitui polícia/banco.

## Testes

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
