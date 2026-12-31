import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ai_anti_scam import analyze, format_result, LANGS
from ai_anti_scam.i18n import STRINGS, normalize_lang

def cats(r): return {s.category for s in r.signals}

import unittest

class TestDetector(unittest.TestCase):
    def test_benign_low(self):
        r = analyze("妈，周末回家吃饭，我买了你爱吃的鱼，晚上七点见。")
        assert r.level == "low" and r.score < 15

    def test_empty(self):
        r = analyze("   ")
        assert r.score == 0 and r.level == "low"

    def test_ai_family_deepfake_critical(self):
        r = analyze("妈，我是儿子，我出车祸住院了，马上转账5万元，不要告诉爸爸，视频通话别挂断，我换了新号码。")
        assert r.level == "critical" and r.score >= 60
        assert {"impersonation","transfer","urgency","secrecy","deepfake","emergency"} <= cats(r)
        assert r.scam_type in ("deepfake","family_impersonation")
        assert "safe_word" in r.advice_keys and "never_transfer" in r.advice_keys

    def test_police_bank_code_remote(self):
        r = analyze("我是警察，你涉嫌洗钱，账户将被冻结，马上把验证码告诉我，下载App开启屏幕共享，转到安全账户，否则逮捕你。")
        assert r.level == "critical"
        assert {"verification_code","remote_control","account_freeze","threat"} <= cats(r)
        assert "never_code" in r.advice_keys and "dont_click" in r.advice_keys

    def test_investment(self):
        r = analyze("内部消息，保本高收益，稳赚不赔，马上转账加入，名额限时。")
        assert "investment" in cats(r) and r.scam_type == "investment" and r.score >= 35

    def test_phishing_link(self):
        r = analyze("Your account is locked. Click the link https://bit.ly/verify and enter your verification code immediately.")
        assert {"phishing","verification_code","urgency"} <= cats(r) and r.level in ("high","critical")

    def test_english_gift_card_boss(self):
        r = analyze("I am your boss. Urgent, buy gift cards right now and send me the codes, don't tell anyone.")
        assert {"impersonation","urgency","unusual_payment","secrecy"} <= cats(r)
        assert r.level in ("high","critical")

    def test_multilingual_detection(self):
        samples = [
            "今すぐ送金してください。誰にも言わないで、認証コードを教えて。",          # ja
            "지금 즉시 송금하세요. 아무에게도 말하지 말고 인증번호를 알려주세요.",      # ko
            "Transfiere dinero ahora mismo, es urgente, no le digas a nadie, dime el código de verificación.",  # es
            "Transférez de l'argent immédiatement, urgence, ne dis à personne, donnez le code de vérification.", # fr
            "Überweisen Sie sofort Geld, dringend, niemandem sagen, Bestätigungscode geben.",  # de
            "Transfira dinheiro agora mesmo, urgente, não conte a ninguém, código de verificação.",  # pt
            "Переведите деньги срочно, никому не говори, код подтверждения.",          # ru
            "حوّل المال فورًا، عاجل، لا تخبر أحدًا، رمز التحقق.",                    # ar
        ]
        for s in samples:
            r = analyze(s)
            assert r.score >= 35, (s, r.score, cats(r))

    def test_score_capped_and_sorted(self):
        r = analyze("马上立刻转账验证码密码礼品卡 https://x.top 不要告诉任何人 逮捕冻结 视频通话别挂断 "*3)
        assert r.score <= 100
        weights = [s.weight for s in r.signals]
        assert weights == sorted(weights, reverse=True)

    def test_all_languages_complete_and_format(self):
        assert LANGS == ["zh","en","ja","ko","es","fr","de","pt","ru","ar"]
        base = set(STRINGS["en"])
        for lang in LANGS:
            assert set(STRINGS[lang]) == base, lang
            out = format_result(analyze("马上转账，不要告诉家人"), lang, for_parents=True)
            assert "/100" in out and len(out) > 50

    def test_lang_alias_and_fallback(self):
        assert normalize_lang("zh-CN") == "zh" and normalize_lang("xx") == "en" and normalize_lang(None) == "zh"

    def test_to_dict_localized(self):
        d = analyze("马上转账验证码").to_dict("en")
        assert d["level_label"] and d["signals"] and d["advice"] and d["disclaimer"]

if __name__=='__main__': unittest.main()
