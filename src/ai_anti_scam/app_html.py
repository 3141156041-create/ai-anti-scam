# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f861e5d2-5b696be2
"""Clean minimal window page: paste, check, plain-language verdict.

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icon and pill buttons. Same visual language as our other
apps. ``__UI_JSON__`` / ``__ICON_SVG__`` are replaced at render time.
"""

_KEYS = [
    "title", "sub", "nav_check", "nav_guide", "detecting", "detected",
    "input_label", "input_ph", "paste_btn", "check_btn", "clear_btn",
    "examples", "ex_family", "ex_official", "ex_investment", "ex_code",
    "parents_mode", "parents_hint", "score", "type_label", "signals",
    "no_signals", "advice", "parents_tip_label", "clipboard_failed",
    "clipboard_empty", "need_text", "failed", "check_update",
    "new_version", "download_update", "up_to_date", "updating",
    "version_label", "privacy", "working", "verdict_low",
    "verdict_medium", "verdict_high", "verdict_critical", "guide_title",
    "guide_sub", "guide1", "guide2", "guide3", "guide4", "guide5",
    "signals_count", "offline_note",
]
_ROWS = {
    "zh-CN": ["AI防骗助手", "粘贴可疑消息 · 一键判断风险 · 大白话告诉你怎么办",
              "检测", "防骗指南", "正在准备…", "已自动检测",
              "可疑消息 / 通话内容", "把对方说的话粘贴到这里，例如：妈，我出车祸了，马上转账…",
              "从剪贴板粘贴并检测", "立即检测", "清空", "示例一键试",
              "冒充家人急借钱", "冒充警察/银行", "稳赚投资", "索要验证码",
              "大白话模式（给爸妈）", "字更大，结论更直白，适合给爸妈看",
              "风险评分", "疑似骗局类型", "发现的诈骗信号",
              "未发现明显诈骗信号（仍请保持警惕）", "应对建议",
              "给爸妈的话",
              "读不到剪贴板：请允许浏览器读取，或手动粘贴（Ctrl+V）后再点立即检测",
              "剪贴板是空的，先复制可疑消息再点这个按钮",
              "先粘贴要检测的内容", "操作失败", "检查软件更新", "有新版",
              "下载新版", "已是最新版", "正在更新…", "版本",
              "全部在本机判断，消息内容不上传", "检测中…",
              "暂时没看出明显诈骗信号，但别放松：涉及转账/验证码先核实。",
              "有点不对劲，先停下来，用你存好的号码核实再决定。",
              "很像诈骗！不要转账、不要点链接，先告诉家人。",
              "几乎可以确定是诈骗！立刻挂断，不要转账，不要给验证码，马上告诉家人或报警。",
              "防骗指南", "记住这五句，骗子就很难得手",
              "先停：催你马上转账、马上决定的，先挂断/不回复。",
              "验证码、密码谁都不给——银行、警察、家人都不会向你要。",
              "用你早就存好的号码回拨核实，不要用对方给的号码或链接。",
              "和家人约定一句只有家里人知道的暗号，视频/语音借钱先对暗号。",
              "拿不准就告诉家人或报警（中国：110 / 反诈专线 96110）。",
              "类诈骗信号", "离线也能用，检测在本机完成"],
    "en": ["AI Anti-Scam Assistant", "Paste a suspicious message · one-click risk check · plain-language advice",
           "Check", "Scam guide", "Preparing…", "Auto-detected",
           "Suspicious message / call transcript",
           "Paste what they said, e.g. Mom, I had an accident, wire money now…",
           "Paste from clipboard & check", "Check now", "Clear",
           "Try an example", "Fake family emergency", "Fake police / bank",
           "Guaranteed-profit investment", "Asks for a code",
           "Plain-language mode (for parents)",
           "Bigger text, blunter verdict — made for parents",
           "Risk score", "Likely scam type", "Scam signals found",
           "No obvious scam signals (stay alert)", "What to do",
           "For parents",
           "Couldn't read the clipboard: allow access, or paste manually (Ctrl+V) and tap Check now",
           "Clipboard is empty — copy the suspicious message first",
           "Paste something to check first", "Failed", "Check for updates",
           "New version", "Download update", "Already up to date",
           "Updating…", "Version",
           "Judged on this computer; message text is never uploaded",
           "Checking…",
           "No clear scam signals for now, but stay careful: verify before any transfer or code.",
           "Something feels off — pause and verify on a number you already trust.",
           "This looks like a scam! Don't transfer or click links; tell family first.",
           "Almost certainly a scam! Hang up now, don't transfer, don't share codes, tell family or call police.",
           "Scam guide", "Five lines that stop most scams",
           "Pause first: anyone rushing you to transfer or decide — hang up / stop replying.",
           "Never share codes or passwords — banks, police and family never ask for them.",
           "Call back on a number you already had saved, not one they gave you.",
           "Agree a family safe-word only you know; ask it on video/voice money requests.",
           "Unsure? Tell family or call the police.",
           "scam signal types", "Works offline; checking happens on this computer"],
    "ja": ["AI詐欺対策アシスタント", "怪しいメッセージを貼る · ワンクリック判定 · わかりやすい助言",
           "判定", "詐欺ガイド", "準備中…", "自動検出済み",
           "怪しいメッセージ／通話内容",
           "相手の言葉を貼ってください 例：お母さん、事故に遭った、今すぐ送金して…",
           "クリップボードから貼って判定", "今すぐ判定", "クリア",
           "例を試す", "家族を装う緊急送金", "警察／銀行を装う",
           "必ず儲かる投資", "認証コード要求",
           "わかりやすいモード（親向け）", "文字が大きく、結論がはっきり",
           "リスクスコア", "疑われる詐欺の種類", "検出された詐欺サイン",
           "明らかな詐欺サインなし（警戒を続けて）", "対処法", "親御さんへ",
           "クリップボードを読めません：許可するか、手動で貼って（Ctrl+V）判定してください",
           "クリップボードが空です — 先に怪しいメッセージをコピー",
           "まず判定する内容を貼ってください", "失敗しました",
           "ソフトウェア更新を確認", "新バージョン", "新版をダウンロード",
           "最新版です", "更新中…", "バージョン",
           "判定はこのPCで実行、内容はアップロードされません", "判定中…",
           "今のところ明らかな詐欺サインはありませんが、送金・コードの前に確認を。",
           "少し怪しいです — 止まって、知っている番号で確認してください。",
           "詐欺の可能性が高い！送金・リンクはせず、まず家族に相談を。",
           "ほぼ確実に詐欺です！今すぐ切り、送金もコードも渡さず、家族か警察へ。",
           "詐欺ガイド", "この5つで大半の詐欺を止められます",
           "まず止まる：今すぐ送金・決断を急かす相手は切る／返信しない。",
           "コード・パスワードは誰にも渡さない。銀行・警察・家族も必要としません。",
           "相手の番号ではなく、以前から知っている番号にかけ直して確認。",
           "家族だけの合言葉を決め、ビデオ／音声でお金の話なら合言葉を確認。",
           "不安なら家族に相談するか警察へ通報。",
           "種類の詐欺サイン", "オフラインでも使えます。判定はこのPCで実行"],
    "ko": ["AI 사기 방지 도우미", "의심 메시지 붙여넣기 · 원클릭 위험 판단 · 쉬운 말 조언",
           "판단", "사기 가이드", "준비 중…", "자동 감지됨",
           "의심 메시지/통화 내용",
           "상대 말을 붙여넣으세요 예: 엄마, 사고 났어, 지금 송금해…",
           "클립보드에서 붙여넣고 판단", "지금 판단", "지우기",
           "예시 눌러보기", "가족 사칭 긴급 송금", "경찰/은행 사칭",
           "보장 수익 투자", "인증번호 요구",
           "쉬운 말 모드(부모님용)", "글자 크게, 결론은 단호하게",
           "위험 점수", "의심되는 사기 유형", "발견된 사기 신호",
           "뚜렷한 사기 신호 없음(계속 주의)", "대처 방법", "부모님께",
           "클립보드를 읽을 수 없습니다: 허용하거나 직접 붙여넣고(Ctrl+V) 판단하세요",
           "클립보드가 비었습니다 — 의심 메시지를 먼저 복사하세요",
           "먼저 판단할 내용을 붙여넣으세요", "실패", "소프트웨어 업데이트 확인",
           "새 버전", "새 버전 다운로드", "최신 버전입니다", "업데이트 중…",
           "버전", "판단은 이 PC에서, 내용은 업로드되지 않음", "판단 중…",
           "지금은 뚜렷한 사기 신호가 없지만 송금·인증번호 전에는 확인하세요.",
           "뭔가 이상합니다 — 멈추고 아는 번호로 확인하세요.",
           "사기일 가능성이 높습니다! 송금·링크 금지, 먼저 가족에게 알리세요.",
           "거의 확실한 사기입니다! 즉시 끊고 송금·인증번호 금지, 가족이나 경찰에게 알리세요.",
           "사기 가이드", "이 다섯 문장이면 대부분 막을 수 있습니다",
           "먼저 멈추기: 지금 송금·결정을 재촉하면 끊고 답장하지 않기.",
           "인증번호·비밀번호는 누구에게도 주지 않기. 은행·경찰·가족도 요구하지 않습니다.",
           "상대가 준 번호가 아닌 원래 아는 번호로 다시 걸어 확인하기.",
           "가족만 아는 암호를 정하고 영상/음성 돈 요청 시 암호 확인하기.",
           "확실하지 않으면 가족에게 알리거나 경찰에 신고하기.",
           "가지 사기 신호", "오프라인에서도 사용 가능, 판단은 이 PC에서"],
    "es": ["Asistente antifraude IA", "Pega un mensaje sospechoso · riesgo en un clic · consejos claros",
           "Revisar", "Guía antiestafas", "Preparando…", "Detectado",
           "Mensaje sospechoso / transcripción",
           "Pega lo que dijeron, ej. Mamá, tuve un accidente, transfiere ahora…",
           "Pegar del portapapeles y revisar", "Revisar ahora", "Borrar",
           "Probar un ejemplo", "Falsa emergencia familiar", "Falsa policía / banco",
           "Inversión con ganancia garantizada", "Pide un código",
           "Modo lenguaje claro (para padres)",
           "Texto más grande, veredicto más directo",
           "Puntuación de riesgo", "Tipo probable de estafa", "Señales de estafa",
           "Sin señales claras (mantén la alerta)", "Qué hacer", "Para padres",
           "No se pudo leer el portapapeles: permite el acceso o pega manualmente (Ctrl+V) y revisa",
           "El portapapeles está vacío — copia primero el mensaje sospechoso",
           "Pega primero algo para revisar", "Falló", "Buscar actualizaciones",
           "Nueva versión", "Descargar actualización", "Ya está actualizado",
           "Actualizando…", "Versión",
           "Se juzga en este equipo; el texto nunca se sube", "Revisando…",
           "Sin señales claras por ahora, pero verifica antes de transferir o dar códigos.",
           "Algo huele mal — pausa y verifica en un número que ya conocías.",
           "¡Parece una estafa! No transfieras ni hagas clic; avisa a tu familia.",
           "¡Casi seguro es una estafa! Cuelga ya, no transfieras, no des códigos, avisa a familia o policía.",
           "Guía antiestafas", "Cinco frases que frenan la mayoría de estafas",
           "Pausa primero: si te apuran a transferir o decidir, cuelga / no respondas.",
           "Nunca compartas códigos ni contraseñas: banco, policía y familia no los piden.",
           "Llama tú a un número que ya tenías guardado, no al que te dieron.",
           "Acuerda una palabra secreta familiar y pídela en video/voz cuando pidan dinero.",
           "¿Dudas? Cuéntalo a tu familia o llama a la policía.",
           "tipos de señales", "Funciona sin conexión; la revisión es en este equipo"],
    "fr": ["Assistant anti-arnaque IA", "Collez un message suspect · risque en un clic · conseils clairs",
           "Vérifier", "Guide anti-arnaque", "Préparation…", "Détecté",
           "Message suspect / transcription d'appel",
           "Collez leurs mots, ex. Maman, j'ai eu un accident, vire l'argent maintenant…",
           "Coller du presse-papiers et vérifier", "Vérifier maintenant",
           "Effacer", "Essayer un exemple", "Fausse urgence familiale",
           "Fausse police / banque", "Investissement à gain garanti",
           "Demande un code", "Mode langage simple (pour les parents)",
           "Texte plus grand, verdict plus direct",
           "Score de risque", "Type d'arnaque probable", "Signaux d'arnaque",
           "Aucun signal clair (restez vigilant)", "Que faire", "Pour les parents",
           "Presse-papiers illisible : autorisez l'accès ou collez manuellement (Ctrl+V) puis vérifiez",
           "Presse-papiers vide — copiez d'abord le message suspect",
           "Collez d'abord quelque chose à vérifier", "Échec",
           "Rechercher des mises à jour", "Nouvelle version",
           "Télécharger la mise à jour", "Déjà à jour", "Mise à jour…",
           "Version", "Jugé sur cet ordinateur ; le texte n'est jamais envoyé",
           "Vérification…",
           "Aucun signal clair pour l'instant, mais vérifiez avant tout virement ou code.",
           "Quelque chose cloche — pause, vérifiez sur un numéro déjà connu.",
           "Cela ressemble à une arnaque ! Ne virez rien, ne cliquez pas ; prévenez la famille.",
           "Arnaque quasi certaine ! Raccrochez, ne virez rien, ne donnez aucun code, prévenez famille ou police.",
           "Guide anti-arnaque", "Cinq phrases qui arrêtent la plupart des arnaques",
           "Pause d'abord : on vous presse de virer ou décider ? Raccrochez / ne répondez plus.",
           "Ne partagez jamais codes ni mots de passe : banque, police et famille n'en demandent pas.",
           "Rappelez un numéro déjà enregistré, pas celui qu'on vous a donné.",
           "Convenez d'un mot secret familial ; demandez-le en vidéo/voix quand on parle d'argent.",
           "Un doute ? Parlez-en à la famille ou appelez la police.",
           "types de signaux", "Fonctionne hors ligne ; vérification sur cet ordinateur"],
    "de": ["KI-Betrugsassistent", "Verdächtige Nachricht einfügen · Risiko per Klick · klare Ratschläge",
           "Prüfen", "Betrugs-Guide", "Vorbereitung…", "Erkannt",
           "Verdächtige Nachricht / Anruftext",
           "Füge ein, was gesagt wurde, z. B. Mama, ich hatte einen Unfall, überweise jetzt…",
           "Aus Zwischenablage einfügen & prüfen", "Jetzt prüfen", "Leeren",
           "Beispiel testen", "Falscher Familien-Notfall", "Falsche Polizei / Bank",
           "Investition mit Garantiegewinn", "Fragt nach einem Code",
           "Einfache Sprache (für Eltern)", "Größere Schrift, klareres Urteil",
           "Risiko-Score", "Wahrscheinliche Betrugsart", "Betrugssignale",
           "Keine klaren Signale (wachsam bleiben)", "Was tun", "Für Eltern",
           "Zwischenablage nicht lesbar: Zugriff erlauben oder manuell einfügen (Strg+V) und prüfen",
           "Zwischenablage leer — kopiere zuerst die verdächtige Nachricht",
           "Füge zuerst etwas zum Prüfen ein", "Fehlgeschlagen",
           "Nach Updates suchen", "Neue Version", "Update herunterladen",
           "Bereits aktuell", "Aktualisiert…", "Version",
           "Beurteilung auf diesem Rechner; Text wird nie hochgeladen",
           "Prüfe…",
           "Keine klaren Signale, aber vor Überweisung oder Code immer verifizieren.",
           "Etwas stimmt nicht — Pause, über eine bekannte Nummer verifizieren.",
           "Sieht nach Betrug aus! Nicht überweisen, keine Links klicken; Familie informieren.",
           "Fast sicher Betrug! Sofort auflegen, nichts überweisen, keine Codes, Familie oder Polizei informieren.",
           "Betrugs-Guide", "Fünf Sätze, die die meisten Betrügereien stoppen",
           "Erst Pause: Wer zur Überweisung oder Entscheidung drängt — auflegen / nicht antworten.",
           "Codes und Passwörter nie teilen — Bank, Polizei und Familie fragen nie danach.",
           "Rufe eine bereits gespeicherte Nummer zurück, nicht die gegebene.",
           "Vereinbart ein Familien-Geheimwort; fragt es bei Video-/Sprachnachrichten um Geld ab.",
           "Unsicher? Familie informieren oder Polizei rufen.",
           "Signaltypen", "Funktioniert offline; Prüfung auf diesem Rechner"],
    "pt": ["Assistente antigolpe IA", "Cole uma mensagem suspeita · risco em um clique · conselhos claros",
           "Verificar", "Guia anti-golpe", "Preparando…", "Detectado",
           "Mensagem suspeita / transcrição",
           "Cole o que disseram, ex. Mãe, sofri um acidente, transfira agora…",
           "Colar da área de transferência e verificar", "Verificar agora",
           "Limpar", "Testar um exemplo", "Falsa emergência familiar",
           "Falsa polícia / banco", "Investimento com lucro garantido",
           "Pede um código", "Modo linguagem simples (para pais)",
           "Texto maior, veredito mais direto",
           "Pontuação de risco", "Tipo provável de golpe", "Sinais de golpe",
           "Sem sinais claros (mantenha o alerta)", "O que fazer", "Para os pais",
           "Não deu para ler a área de transferência: permita o acesso ou cole manualmente (Ctrl+V) e verifique",
           "Área de transferência vazia — copie primeiro a mensagem suspeita",
           "Cole primeiro algo para verificar", "Falhou",
           "Verificar atualizações", "Nova versão", "Baixar atualização",
           "Já está atualizado", "Atualizando…", "Versão",
           "Julgado neste computador; o texto nunca é enviado", "Verificando…",
           "Sem sinais claros por ora, mas verifique antes de transferir ou passar códigos.",
           "Algo está estranho — pause e verifique num número que você já conhecia.",
           "Parece golpe! Não transfira nem clique; avise a família primeiro.",
           "Quase certamente golpe! Desligue já, não transfira, não passe códigos, avise família ou polícia.",
           "Guia anti-golpe", "Cinco frases que param a maioria dos golpes",
           "Pause primeiro: pressionou para transferir ou decidir? Desligue / não responda.",
           "Nunca compartilhe códigos ou senhas — banco, polícia e família não pedem isso.",
           "Ligue de volta para um número já salvo, não para o que deram.",
           "Combine uma palavra secreta da família; peça em vídeo/voz quando falarem de dinheiro.",
           "Na dúvida? Conte à família ou ligue para a polícia.",
           "tipos de sinais", "Funciona offline; verificação neste computador"],
    "ru": ["ИИ-помощник против мошенников", "Вставьте подозрительное сообщение · риск в один клик · понятные советы",
           "Проверить", "Гид против мошенников", "Подготовка…", "Определено",
           "Подозрительное сообщение / запись звонка",
           "Вставьте их слова, напр. Мама, я попал в аварию, переведи деньги сейчас…",
           "Вставить из буфера и проверить", "Проверить сейчас", "Очистить",
           "Попробовать пример", "Ложная семейная беда", "Ложная полиция / банк",
           "Инвестиции с гарантированной прибылью", "Просит код",
           "Простой язык (для родителей)", "Крупнее текст, прямее вывод",
           "Оценка риска", "Вероятный тип мошенничества", "Сигналы мошенничества",
           "Явных сигналов нет (оставайтесь настороже)", "Что делать",
           "Для родителей",
           "Не удалось прочитать буфер обмена: разрешите доступ или вставьте вручную (Ctrl+V) и проверьте",
           "Буфер обмена пуст — сначала скопируйте подозрительное сообщение",
           "Сначала вставьте текст для проверки", "Ошибка",
           "Проверить обновления", "Новая версия", "Скачать обновление",
           "Уже последняя версия", "Обновление…", "Версия",
           "Оценка на этом компьютере; текст никуда не отправляется",
           "Проверяю…",
           "Явных сигналов пока нет, но перед переводом или кодом обязательно проверяйте.",
           "Что-то не так — пауза, проверьте по давно известному номеру.",
           "Похоже на мошенничество! Не переводите и не нажимайте ссылки; сначала скажите семье.",
           "Почти наверняка мошенничество! Сразу кладите трубку, не переводите, не давайте коды, скажите семье или в полицию.",
           "Гид против мошенников", "Пять фраз, останавливающих большинство схем",
           "Сначала пауза: торопят перевести или решить — кладите трубку / не отвечайте.",
           "Никогда не сообщайте коды и пароли — банк, полиция и семья их не спрашивают.",
           "Перезванивайте по давно сохранённому номеру, а не по данному вам.",
           "Договоритесь о семейном секретном слове; спрашивайте его при видео/голосовых просьбах о деньгах.",
           "Сомневаетесь? Скажите семье или позвоните в полицию.",
           "типов сигналов", "Работает офлайн; проверка на этом компьютере"],
    "ar": ["مساعد مكافحة الاحتيال", "الصق رسالة مشبوهة · فحص خطر بنقرة · نصيحة بلغة بسيطة",
           "فحص", "دليل ضد الاحتيال", "جارٍ التحضير…", "تم الكشف",
           "رسالة مشبوهة / نص مكالمة",
           "الصق ما قالوه، مثال: أمي، تعرضت لحادث، حوّلي المال الآن…",
           "لصق من الحافظة والفحص", "افحص الآن", "مسح",
           "جرّب مثالًا", "طوارئ عائلية مزيفة", "شرطة / بنك مزيف",
           "استثمار بربح مضمون", "يطلب رمزًا",
           "وضع اللغة البسيطة (للوالدين)", "نص أكبر وحكم أوضح",
           "درجة الخطر", "نوع الاحتيال المحتمل", "إشارات الاحتيال",
           "لا إشارات واضحة (ابقَ يقظًا)", "ماذا تفعل", "للوالدين",
           "تعذّرت قراءة الحافظة: اسمح بالوصول أو الصق يدويًا (Ctrl+V) ثم افحص",
           "الحافظة فارغة — انسخ الرسالة المشبوهة أولًا",
           "الصق شيئًا للفحص أولًا", "فشل", "التحقق من التحديثات",
           "إصدار جديد", "تنزيل التحديث", "أنت على أحدث إصدار",
           "جارٍ التحديث…", "الإصدار",
           "التقييم على هذا الحاسوب؛ النص لا يُرفع أبدًا", "جارٍ الفحص…",
           "لا إشارات واضحة الآن، لكن تحقق قبل أي تحويل أو رمز.",
           "شيء مريب — توقف وتحقق برقم تعرفه من قبل.",
           "يبدو احتيالًا! لا تحوّل ولا تنقر الروابط؛ أخبر العائلة أولًا.",
           "احتيال شبه مؤكد! أغلق فورًا، لا تحوّل، لا تعطِ رموزًا، أخبر العائلة أو الشرطة.",
           "دليل ضد الاحتيال", "خمس عبارات توقف معظم عمليات الاحتيال",
           "توقف أولًا: من يستعجلك للتحويل أو القرار — أغلق / لا ترد.",
           "لا تشارك الرموز أو كلمات المرور أبدًا — البنك والشرطة والعائلة لا يطلبونها.",
           "اتصل برقم محفوظ لديك من قبل، لا بالرقم الذي أعطوك إياه.",
           "اتفقوا على كلمة سر عائلية؛ اطلبها في مكالمات الفيديو/الصوت عن المال.",
           "غير متأكد؟ أخبر العائلة أو اتصل بالشرطة.",
           "نوع إشارة", "يعمل دون اتصال؛ الفحص على هذا الحاسوب"],
}
UI = {lang: dict(zip(_KEYS, row)) for lang, row in _ROWS.items()}
assert all(len(row) == len(_KEYS) for row in _ROWS.values())

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI防骗助手</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--sub:#86868b;--line:#e8e8ed;
--blue:#0071e3;--link:#0066cc;--pill:#f0f0f5;--hover:#ececf1;--sel:#e3e3ea;
--search:#e8e8ed;--card:#fbfbfd;--green:#248a3d;--amber:#b25000;--red:#d70015}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;
--sub:#98989f;--line:#38383a;--link:#2997ff;--pill:#3a3a3c;--hover:#323234;
--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);
color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
#app{display:flex;height:100vh;overflow:hidden}
#side{width:248px;flex:0 0 248px;background:var(--side);border-right:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
.brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
.brand .bicon svg{width:100%;height:100%;display:block}
.brand b{font-size:15px;letter-spacing:-.01em;display:block}
.brand span{font-size:11px;color:var(--sub);line-height:1.4;display:block;margin-top:2px}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:left;padding:6px 10px;
border-radius:7px;font-size:14px}
.nav:hover{background:var(--hover)} .nav.on{background:var(--sel);font-weight:600}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
.hw{padding:4px 10px;font-size:12px;color:var(--sub);line-height:1.7}
.hw b{color:var(--text);font-weight:600}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
.sidebtn{display:block;width:100%;text-align:left;padding:6px 10px;border-radius:7px;
font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)} .sidebtn:disabled{color:var(--sub)}
#main{flex:1;overflow-y:auto;display:flex;flex-direction:column}
.page{max-width:920px;width:100%;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
.page.parents{font-size:17px}
.page.parents .lede{font-size:17px}
.page.parents textarea{font-size:17px}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px;line-height:1.5}
.banner{display:none;background:var(--pill);border-radius:12px;padding:12px 16px;
margin-top:20px;font-size:13px;align-items:center;gap:12px}
.banner.show{display:flex} .banner b{flex:1}
.err{display:none;background:var(--pill);border:1px solid var(--red);color:var(--red);
border-radius:12px;padding:12px 16px;margin-top:20px;font-size:13px;line-height:1.5}
.err.show{display:block}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;
padding:22px;margin-top:26px}
.card h2{font-size:19px;margin-bottom:6px}
.field label{display:block;font-size:12px;font-weight:600;color:var(--sub);margin-bottom:6px}
.field textarea{width:100%;border:1px solid var(--line);outline:0;background:var(--bg);
border-radius:9px;padding:12px;font-size:15px;color:var(--text);min-height:130px;
line-height:1.6;resize:vertical;font-family:inherit}
.field textarea:focus{border-color:var(--blue)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.chip{padding:6px 14px;border-radius:999px;background:var(--pill);font-size:13px;font-weight:500}
.chip:hover{background:var(--hover)}
.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
border-radius:999px;padding:6px 20px;min-width:78px}
.get:hover{background:var(--hover)} .get:disabled{color:var(--sub);cursor:default}
.get.big{background:var(--blue);color:#fff;padding:10px 32px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:9px 20px;font-size:13px;font-weight:500}
.ghost:hover{background:var(--hover)}
.actions{display:flex;gap:10px;margin-top:18px;flex-wrap:wrap;align-items:center}
.rmeta{font-size:12px;color:var(--sub);margin-top:12px;line-height:1.6}
.toggle{display:flex;align-items:center;gap:10px;margin-top:18px;cursor:pointer}
.toggle .track{width:46px;height:27px;border-radius:999px;background:var(--pill);
position:relative;flex:0 0 46px;transition:.15s}
.toggle .track i{position:absolute;top:2px;inset-inline-start:2px;width:23px;height:23px;
border-radius:50%;background:var(--bg);box-shadow:0 1px 4px rgba(0,0,0,.25);transition:.15s}
.toggle.on .track{background:var(--green)}
.toggle.on .track i{transform:translateX(19px)}
[dir="rtl"] .toggle.on .track i{transform:translateX(-19px)}
.toggle b{font-size:14px} .toggle span{font-size:12px;color:var(--sub);display:block}
.lvl{display:inline-block;padding:6px 18px;border-radius:999px;font-weight:700;font-size:15px;
background:var(--pill)}
.lvl-low{color:var(--green)} .lvl-medium{color:var(--amber)}
.lvl-high,.lvl-critical{color:var(--red)}
.verdict{font-size:18px;font-weight:700;line-height:1.55;margin-top:16px}
.parents .verdict{font-size:23px}
.scorebar{height:8px;background:var(--pill);border-radius:99px;overflow:hidden;margin-top:14px}
.scorebar i{display:block;height:100%;border-radius:99px;background:var(--green)}
.scorebar i.medium{background:var(--amber)}
.scorebar i.high,.scorebar i.critical{background:var(--red)}
section{margin-top:30px}
.sec-head{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px}
.sec-head h2{font-size:20px;font-weight:700;letter-spacing:-.01em}
.row{padding:13px 2px;border-bottom:1px solid var(--line)}
.row b{font-size:14px} .row p{font-size:13px;color:var(--sub);line-height:1.6;margin-top:3px}
ol.advice{margin:6px 0 0 20px;line-height:1.9;font-size:14px}
.parents ol.advice{font-size:17px}
.note{color:var(--sub);font-size:13px;padding:20px 2px;line-height:1.6}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);
background:rgba(29,29,31,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;
opacity:0;pointer-events:none;transition:.22s;max-width:82vw;text-align:center;z-index:30}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.page{padding:24px 20px 48px}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="nav"></div>
    <div class="sidehead" id="hwhead"></div>
    <div class="hw" id="hw"></div>
    <button class="sidebtn" id="updsw"></button>
    <div class="spacer"></div>
    <select id="lang" aria-label="language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"></main>
</div>
<div id="toast"></div>
<script>
const UI = __UI_JSON__;
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어",
"es":"Español","fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
let lang = localStorage.getItem("ai-anti-scam-lang") || "__DEFAULT_LANG__";
if (!UI[lang]) lang = "zh-CN";
let state = null, view = "check", result = null, textVal = "";
let parents = false, busy = false, errMsg = "";
const $ = s => document.querySelector(s);
const ui = () => UI[lang];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3600); }
async function api(path, body){
  const r = await fetch(path, body ? {method:"POST",
    headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {});
  const data = await r.json().catch(()=>({}));
  if (!r.ok) throw new Error(data.error || r.status);
  return data;
}
let updateInfo = null, autoChecked = false;
async function load(){
  if (!state) $("#main").innerHTML =
    `<div class="page"><div class="note">${esc(ui().detecting)}</div></div>`;
  state = await api("/api/state?lang="+encodeURIComponent(lang));
  renderSide(); render();
  if (!autoChecked){ autoChecked = true; autoUpdate(); }
}
async function autoUpdate(){
  try{ updateInfo = await api("/api/check-update", {});
    if (updateInfo.update) render();
  }catch(e){}
}
function fail(e){ errMsg = ui().failed + ": " + String(e.message || e);
  toast(errMsg); render(); }
function renderSide(){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title;
  $("#btitle").textContent = u.title; $("#bsub").textContent = u.sub;
  $("#nav").innerHTML = [["check","◎"],["guide","☰"]]
    .map(([k,ic])=>`<button class="nav ${view===k?"on":""}" data-nav="${k}">
      <span>${ic}</span>${esc(u["nav_"+k])}</button>`).join("");
  document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>{
    view=b.dataset.nav; errMsg=""; renderSide(); render(); });
  $("#hwhead").textContent = u.detected;
  if (state){
    $("#hw").innerHTML =
      `<b>14</b> ${esc(u.signals_count)}<br>${esc(u.offline_note)}<br>` +
      `${esc(u.version_label)} ${esc(state.version || "")}`;
  }
  const us = $("#updsw"); us.textContent = "↓ " + u.check_update;
  us.onclick = async ()=>{ us.disabled = true; us.textContent = u.updating;
    try{ updateInfo = await api("/api/check-update", {});
      if (updateInfo.update){ render(); toast(u.new_version + " " + updateInfo.latest); }
      else toast(updateInfo.error || u.up_to_date);
    }catch(e){ toast(String(e.message||e)); }
    us.disabled = false; renderSide(); };
  const sel = $("#lang");
  sel.innerHTML = Object.keys(UI).map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]}</option>`).join("");
  sel.onchange = ()=>{ lang=sel.value;
    localStorage.setItem("ai-anti-scam-lang",lang);
    result = null; load().catch(fail); };
  $("#sidefoot").textContent = u.privacy;
}
function bannerHTML(){
  const u = ui();
  const upd = updateInfo && updateInfo.update
    ? `<div class="banner show"><b>${esc(u.new_version)} ${esc(updateInfo.latest)}</b>
       <button class="get" id="dlupd">${esc(u.download_update)}</button></div>` : "";
  const err = errMsg ? `<div class="err show">${esc(errMsg)}</div>` : "";
  return upd + err;
}
function bindBanner(){
  const dl = $("#dlupd"), u = ui();
  if (dl) dl.onclick = async ()=>{ dl.disabled = true; dl.textContent = u.updating;
    try{ const r = await api("/api/download-update", {});
      toast(r.path || u.up_to_date);
    }catch(e){ fail(e); }
    dl.disabled = false; dl.textContent = u.download_update; };
}
function render(){
  const u = ui(), main = $("#main");
  if (!state){ main.innerHTML = `<div class="page"><div class="note">…</div></div>`; return; }
  if (view === "guide") return renderGuide(main);
  let resultHTML = "";
  if (result){
    const r = result;
    const showParents = parents || r.level === "high" || r.level === "critical";
    resultHTML = `<div class="card">
      <span class="lvl lvl-${esc(r.level)}">${esc(r.level_label)} · ${r.score}/100</span>
      <div class="verdict">${esc(u["verdict_"+r.level] || "")}</div>
      <div class="scorebar"><i class="${esc(r.level)}" style="width:${r.score}%"></i></div>
      <div class="rmeta">${esc(u.score)} ${r.score}/100 ·
        ${esc(u.type_label)}: ${esc(r.scam_type_label)}</div>
      <section><div class="sec-head"><h2>${esc(u.signals)}</h2></div>
      ${r.signals.length ? r.signals.map(s=>`<div class="row">
          <b>${esc(s.label)} (+${s.weight})</b>
          <p>${s.matches.map(m=>`「${esc(m)}」`).join(" ")}</p></div>`).join("")
        : `<div class="note">${esc(u.no_signals)}</div>`}</section>
      <section><div class="sec-head"><h2>${esc(u.advice)}</h2></div>
      <ol class="advice">${r.advice.map(a=>`<li>${esc(a)}</li>`).join("")}</ol></section>
      ${showParents ? `<section><div class="sec-head"><h2>${esc(u.parents_tip_label)}</h2></div>
        <div class="verdict">${esc(r.parents_tip)}</div></section>` : ""}
      <div class="rmeta">${esc(r.disclaimer)}</div></div>`;
  }
  main.innerHTML = `<div class="page ${parents?"parents":""}">
    <h1>${esc(u.title)}</h1>${bannerHTML()}
    <div class="lede">${esc(u.sub)}</div>
    <div class="card">
      <div class="field"><label>${esc(u.input_label)}</label>
        <textarea id="text" placeholder="${esc(u.input_ph)}">${esc(textVal)}</textarea></div>
      <div class="actions">
        <button class="get big" id="paste" ${busy?"disabled":""}>${esc(u.paste_btn)}</button>
        <button class="ghost" id="checkbtn" ${busy?"disabled":""}>
          ${esc(busy ? u.working : u.check_btn)}</button>
        <button class="ghost" id="clear">${esc(u.clear_btn)}</button>
      </div>
      <div class="rmeta">${esc(u.examples)}</div>
      <div class="chips">${state.examples.map(ex=>
        `<button class="chip" data-ex="${esc(ex.id)}">${esc(u["ex_"+ex.id] || ex.id)}</button>`).join("")}</div>
      <div class="toggle ${parents?"on":""}" id="parentsToggle" role="switch"
        aria-checked="${parents}" tabindex="0">
        <div class="track"><i></i></div>
        <div><b>${esc(u.parents_mode)}</b><span>${esc(u.parents_hint)}</span></div>
      </div>
    </div>${resultHTML}</div>`;
  bindBanner();
  $("#text").oninput = e => textVal = e.target.value;
  $("#checkbtn").onclick = () => doAnalyze();
  $("#clear").onclick = ()=>{ textVal = ""; result = null; errMsg = ""; render(); };
  $("#paste").onclick = async ()=>{
    errMsg = "";
    try{
      if (!navigator.clipboard || !navigator.clipboard.readText)
        throw new Error("unsupported");
      const clip = await navigator.clipboard.readText();
      if (!clip || !clip.trim()){ errMsg = u.clipboard_empty; render(); return; }
      textVal = clip;
      await doAnalyze();
    }catch(e){
      errMsg = u.clipboard_failed; render();
      const ta = $("#text"); if (ta) ta.focus();
    }
  };
  main.querySelectorAll("[data-ex]").forEach(b=>b.onclick=()=>{
    const ex = state.examples.find(x=>x.id===b.dataset.ex);
    if (ex){ textVal = ex.text; doAnalyze(); } });
  const tg = $("#parentsToggle");
  const flip = ()=>{ parents = !parents; render(); };
  tg.onclick = flip;
  tg.onkeydown = e=>{ if (e.key===" "||e.key==="Enter"){ e.preventDefault(); flip(); } };
}
async function doAnalyze(){
  const u = ui();
  if (!textVal.trim()){ toast(u.need_text); return; }
  busy = true; errMsg = ""; render();
  try{ result = await api("/api/analyze",
      {text: textVal, lang, parents});
  }catch(e){ busy = false; fail(e); return; }
  busy = false; render();
}
function renderGuide(main){
  const u = ui();
  main.innerHTML = `<div class="page ${parents?"parents":""}">
    <h1>${esc(u.guide_title)}</h1>${bannerHTML()}
    <div class="lede">${esc(u.guide_sub)}</div>
    <div class="card"><ol class="advice">
      ${[1,2,3,4,5].map(i=>`<li>${esc(u["guide"+i])}</li>`).join("")}
    </ol></div></div>`;
  bindBanner();
}
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);
load().catch(e=>{ $("#main").innerHTML =
  `<div class="page"><div class="err show">${esc(String(e))}</div></div>`; });
</script>
</body>
</html>
"""
