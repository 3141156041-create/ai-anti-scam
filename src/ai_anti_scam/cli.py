"""CLI: ai-anti-scam [--lang zh] [--text ...|--file f] [--json] [--for-parents] [--demo]"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from .detector import analyze, format_result
from .i18n import LANGS, normalize_lang

DEMO = "妈，我是儿子，我出车祸住院了，马上转账5万元到这个账户，不要告诉爸爸，视频通话别挂断，我换了新号码。"

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="ai-anti-scam", description="Detect AI face/voice & common scam scripts / 识别AI换脸语音与常见诈骗话术")
    p.add_argument("text", nargs="*", help="Suspicious message / call transcript")
    p.add_argument("--lang", default="zh", help=f"UI language: {' '.join(LANGS)} (default zh)")
    p.add_argument("--file", help="Read text from file")
    p.add_argument("--json", action="store_true", help="JSON output")
    p.add_argument("--for-parents", action="store_true", help="Extra plain-language tip for parents")
    p.add_argument("--demo", action="store_true", help="Run a built-in demo scam message")
    a = p.parse_args(argv)
    lang = normalize_lang(a.lang)
    if a.demo:
        text = DEMO
    elif a.file:
        text = Path(a.file).read_text(encoding="utf-8")
    elif a.text:
        text = " ".join(a.text)
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        p.print_help()
        return 0
    result = analyze(text)
    if a.json:
        print(json.dumps(result.to_dict(lang), ensure_ascii=False, indent=2))
    else:
        print(format_result(result, lang, for_parents=a.for_parents))
    return {"low": 0, "medium": 1, "high": 2, "critical": 3}[result.level]

if __name__ == "__main__":
    raise SystemExit(main())
