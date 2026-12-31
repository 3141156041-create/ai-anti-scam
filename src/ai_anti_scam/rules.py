# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f861e5d2-5b696be2
"""Multilingual rule patterns. Detection works regardless of UI language."""
from __future__ import annotations
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Rule:
    category: str
    weight: int
    patterns: tuple[str, ...]

# Each pattern is a regex (case-insensitive). Keywords cover zh/en/ja/ko/es/fr/de/pt/ru/ar.
RULES: tuple[Rule, ...] = (
 Rule("urgency", 12, (
   r"马上|立刻|立即|赶紧|限时|最后机会|过期|来不及|urgent|immediately|right now|act now|limited time|expires|hurry",
   r"今すぐ|急いで|すぐに|期限|지금|즉시|급해|빨리|urgente|ahora mismo|inmediatamente|urgence|immédiatement|tout de suite",
   r"sofort|dringend|jetzt gleich|agora mesmo|imediatamente|urgente|срочно|немедленно|сейчас же|فورًا|الآن|عاجل",
   r"within (?:\d+|one|two|24) (?:minutes?|hours?)|\d+\s*(?:分钟|小时|分|시간)内|in \d+ (?:Minuten|Stunden|minutos|heures)",
 )),
 Rule("transfer", 20, (
   r"转账|汇款|打款|转给我|转到.{0,8}(?:账户|卡)|付款|支付|wire transfer|transfer (?:money|funds|\$)|send (?:me )?(?:money|\$|€|£)|pay (?:now|me|this)",
   r"送金|振込|振り込|송금|이체|입금해|transfiere|transferencia|envía dinero|virement|transfér|envoyez de l'argent",
   r"überweis|geld senden|transfira|transferência|envie dinheiro|перевод|переведите|отправьте деньги|حوّل|تحويل|أرسل المال",
   r"(?:¥|￥|\$|€|£)\s*\d|[\d,]+\s*(?:元|块|美元|円|원|euros?|dollars?|руб)",
 )),
 Rule("verification_code", 30, (
   r"验证码|校验码|一次性密码|动态码|verification code|one[- ]time (?:code|password)|otp\b|security code|confirmation code",
   r"認証コード|確認コード|인증번호|인증 코드|일회용|código de verificación|código|codigo de verificacion|code de vérification|code de confirmation",
   r"Bestätigungscode|Verifizierungscode|código de verificação|код подтверждения|код из смс|رمز التحقق|رمز التأكيد",
   r"(?:tell|give|share|send|告诉|发给|报).{0,12}(?:code|验证码|コード|인증번호|código|رمز)",
 )),
 Rule("impersonation", 15, (
   r"我是(?:你|您)?(?:儿子|女儿|妈|爸|妈妈|爸爸|老公|老婆|领导|老板|经理)|我是(?:警察|公安|银行|客服|法院|检察院|快递|社保|医保)",
   r"\bI(?:'m| am) (?:your )?(?:son|daughter|mom|dad|mother|father|boss|manager|husband|wife)\b|this is (?:the )?(?:police|bank|irs|fbi|court|support|security department)",
   r"息子です|娘です|母です|父です|警察です|銀行です|아들|딸|엄마|아빠|경찰|은행 직원|soy tu (?:hijo|hija|madre|padre|jefe)|soy (?:la policía|el banco)",
   r"je suis ton (?:fils|fille|mère|père|patron)|je suis (?:la police|la banque)|ich bin dein(?:e)? (?:Sohn|Tochter|Mutter|Vater|Chef)|hier ist die (?:Polizei|Bank)",
   r"sou seu (?:filho|filha|mãe|pai|chefe)|sou (?:a polícia|o banco)|я твой (?:сын|дочь|мать|отец|начальник)|это (?:полиция|банк)|أنا ابنك|أنا ابنتك|أنا الشرطة|أنا البنك",
   r"领导|老板|boss|manager|上司|상사|jefe|patron|Chef|chefe|начальник|مدير",
 )),
 Rule("secrecy", 14, (
   r"不要告诉|别告诉|保密|别跟(?:家里|家人|任何人)说|瞒着|don't tell|do not tell|keep (?:it |this )?secret|between us",
   r"誰にも言わない|秘密|아무에게도 말하지|비밀|no le digas|no digas a nadie|secreto|ne dis à personne|garde le secret|secret",
   r"niemandem sagen|geheim|não conte|segredo|никому не говори|секрет|لا تخبر|سرًا|سر",
 )),
 Rule("threat", 15, (
   r"逮捕|拘留|坐牢|通缉|起诉|曝光|arrest|jail|prison|prosecut|legal action|warrant|expose you",
   r"逮捕|刑務所|체포|감옥|arresto|cárcel|arrestation|prison|Verhaftung|Gefängnis|prisão|арест|тюрьм|اعتقال|سجن",
   r"不(?:配合|转账|处理).{0,10}(?:后果|责任|冻结|逮捕)|or else|否则后果",
 )),
 Rule("deepfake", 16, (
   r"视频通话|开视频|语音通话|是我本人|听我声音|看我脸|别挂断|不要挂断|video call|voice (?:call|message)|it's really me|don't hang up|do not hang up",
   r"ビデオ通話|音声|切らないで|영상통화|음성|끊지 마|videollamada|no cuelgues|appel vidéo|ne raccroche pas|Videoanruf|nicht auflegen",
   r"chamada de vídeo|não desligue|видеозвонок|не вешайте трубку|مكالمة فيديو|لا تغلق|صوتي",
   r"换了(?:新)?(?:号码|手机|微信)|new (?:number|phone)|新しい番号|새 번호|número nuevo|nouveau numéro|neue Nummer|novo número|новый номер|رقم جديد",
 )),
 Rule("investment", 16, (
   r"稳赚|保本|高收益|内部消息|带你赚钱|投资.{0,8}(?:翻倍|回报)|guaranteed (?:profit|return)|high return|double your money|insider|risk[- ]free profit",
   r"必ず儲かる|高利回り|보장 수익|고수익|ganancia garantizada|alta rentabilidad|gain garanti|rendement élevé|garantierte Rendite|hohe Rendite",
   r"lucro garantido|alto retorno|гарантированная прибыль|высокий доход|ربح مضمون|عائد عال",
   r"crypto.{0,20}(?:profit|guaranteed)|虚拟币.{0,8}赚钱|刷单|兼职.{0,6}返利",
 )),
 Rule("phishing", 15, (
   r"https?://|www\.\S+|点击链接|点开链接|扫码|二维码|click (?:the )?link|scan (?:the )?qr|open this link",
   r"リンクをクリック|QRコード|링크 클릭|QR|haz clic|enlace|cliquez|lien|klicken|Link|clique|link|нажмите|ссылк|انقر|رابط",
   r"bit\.ly|tinyurl|t\.co/|\.top\b|\.xyz\b|login[-.]verify|verify[-.]account",
 )),
 Rule("unusual_payment", 16, (
   r"礼品卡|购物卡|虚拟币|比特币|USDT|gift cards?|bitcoin|crypto(?:currency)?|wire to|western union|moneygram",
   r"ギフトカード|暗号資産|기프트카드|가상화폐|tarjetas? regalo|cripto|cartes cadeaux|crypto|Geschenkkarten|Krypto|vale-presente|cripto",
   r"подарочные карты|крипто|بطاقات هدايا|عملات رقمية",
   r"陌生(?:人)?(?:二维码|账户)|personal account|私人账户|安全账户|safe account|cuenta segura|compte sécurisé|sicheres Konto|conta segura|безопасный счёт|حساب آمن",
 )),
 Rule("emergency", 15, (
   r"出车祸|车祸|住院|手术费|被绑架|绑架|出事了|急需用钱|accident|hospital|surgery|kidnapped|emergency|in trouble",
   r"事故|入院|手術|誘拐|사고|입원|수술|납치|accidente|hospital|secuestro|accident|hôpital|enlèvement|Unfall|Krankenhaus|Entführung",
   r"acidente|hospital|sequestro|авария|больница|похищение|حادث|مستشفى|اختطاف",
 )),
 Rule("personal_info", 18, (
   r"银行卡号|身份证号|密码|PIN码|取款密码|bank account number|card number|password|pin\b|social security|passport number",
   r"パスワード|カード番号|비밀번호|카드 번호|contraseña|número de tarjeta|mot de passe|numéro de carte|Passwort|Kartennummer",
   r"senha|número do cartão|пароль|номер карты|كلمة المرور|رقم البطاقة",
 )),
 Rule("remote_control", 20, (
   r"屏幕共享|共享屏幕|远程控制|远程协助|anydesk|teamviewer|screen share|remote (?:access|control)|install (?:this|the) app|download (?:this|the) app",
   r"画面共有|遠隔操作|화면 공유|원격|compartir pantalla|control remoto|partage d'écran|contrôle à distance|Bildschirm teilen|Fernsteuerung",
   r"compartilhar tela|controle remoto|демонстрация экрана|удалённый доступ|مشاركة الشاشة|تحكم عن بعد|下载.{0,6}(?:App|应用|软件)|安装.{0,6}(?:App|应用)",
 )),
 Rule("account_freeze", 13, (
   r"账户.{0,3}冻结|账号异常|账户.{0,3}异常|涉嫌(?:洗钱|违法|犯罪)|account (?:frozen|locked|suspended)|suspicious activity|money laundering",
   r"口座凍結|계좌 동결|cuenta congelada|compte gelé|Konto eingefroren|conta congelada|счёт заморожен|تجميد الحساب|洗钱|マネーロンダリング|자금 세탁|blanqueo|blanchiment|Geldwäsche|lavagem|отмывание|غسيل أموال",
 )),
)

COMPILED = tuple((r, tuple(re.compile(p, re.IGNORECASE) for p in r.patterns)) for r in RULES)
CATEGORIES = [r.category for r in RULES]
