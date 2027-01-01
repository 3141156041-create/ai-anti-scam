# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f861e5d2-5b696be2
"""Clean minimal desktop window: paste, check, plain-language verdict.

Zero dependencies. Serves the single-file page on 127.0.0.1 and opens
it like a native app (pywebview if installed, else Edge/Chrome
``--app`` window, else default browser). Detection is the existing
local rule engine — message text never leaves this computer. The
clipboard is only read when the user clicks the paste button (the
browser asks permission). The page pings the local server; when the
window closes the pings stop and this process exits.
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import __version__, updates
from .app_html import HTML, UI
from .detector import analyze

TITLE = "AI Anti-Scam"
_LANGS = ("zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar")
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#F27070"/>'
    '<stop offset="1" stop-color="#D92D20"/></linearGradient>'
    '<clipPath id="c"><rect width="1024" height="1024" rx="232"/>'
    '</clipPath></defs><g clip-path="url(#c)">'
    '<rect width="1024" height="1024" fill="url(#g)"/>'
    '<ellipse cx="512" cy="-145" rx="772" ry="475" fill="#fff" '
    'opacity="0.16"/><ellipse cx="512" cy="1210" rx="772" ry="450" '
    'fill="#000" opacity="0.10"/></g>'
    '<g stroke="#fff" stroke-width="54" stroke-linecap="round" '
    'stroke-linejoin="round">'
    '<path d="M512 238 L712 300 C712 540 640 700 512 786 '
    'C384 700 312 540 312 300 Z" fill="none"/>'
    '<path d="M512 408 V566" stroke-width="60"/>'
    '<circle cx="512" cy="652" r="34" fill="#fff" stroke="none"/>'
    '</g></svg>'
)

EXAMPLES = {
    "zh-CN": [
        {"id": "family",
         "text": "妈，我是儿子，我出车祸住院了，马上转账5万元到这个账户，"
                 "不要告诉爸爸，视频通话别挂断，我换了新号码。"},
        {"id": "official",
         "text": "我是公安局的，你的银行卡涉嫌洗钱，账户将被冻结，"
                 "立刻把钱转到安全账户配合调查，不要告诉任何人。"},
        {"id": "investment",
         "text": "内部渠道稳赚不赔，日收益5%，名额有限马上入金，"
                 "跟着老师操作保证翻倍。"},
        {"id": "code",
         "text": "我是银行客服，您的账户异常，请把刚收到的短信验证码"
                 "告诉我，并点击链接完成验证。"},
    ],
    "en": [
        {"id": "family",
         "text": "Mom, it's your son, I had a car accident and I'm in "
                 "hospital, wire $5,000 to this account right now, "
                 "don't tell dad, don't hang up the video call, "
                 "I changed my number."},
        {"id": "official",
         "text": "This is the police. Your bank account is linked to "
                 "money laundering and will be frozen. Transfer your "
                 "money to a safe account immediately and tell no one."},
        {"id": "investment",
         "text": "Guaranteed profit, 5% daily returns, limited spots — "
                 "deposit now and follow the mentor to double your money."},
        {"id": "code",
         "text": "This is bank support, your account is abnormal. "
                 "Tell me the verification code you just received and "
                 "click the link to verify."},
    ],
}


def normalize_ui_lang(value):
    tag = str(value or "").strip().lower().replace("_", "-")
    if tag.startswith("zh"):
        return "zh-CN"
    base = tag.split("-")[0].split(".")[0]
    return base if base in _LANGS else "en"


def detect_lang(env=None):
    environ = os.environ if env is None else env
    for var in ("AI_ANTI_SCAM_LANG", "LC_ALL", "LANG", "LANGUAGE"):
        if environ.get(var):
            return normalize_ui_lang(environ[var].split(":")[0])
    return "zh-CN"


def detector_lang(lang):
    """Window uses zh-CN; the rule engine's strings use zh."""
    lang = normalize_ui_lang(lang)
    return "zh" if lang == "zh-CN" else lang


def render_html(lang="zh-CN"):
    ui = json.dumps(UI, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__UI_JSON__", ui)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__DEFAULT_LANG__", normalize_ui_lang(lang)))


def examples_for(lang):
    lang = normalize_ui_lang(lang)
    return EXAMPLES.get(lang, EXAMPLES["en"])


def state_payload(lang="zh-CN"):
    lang = normalize_ui_lang(lang)
    return {"lang": lang, "version": __version__,
            "examples": examples_for(lang), "signal_types": 14}


def do_analyze(text, lang="zh-CN", parents=False):
    text = str(text or "").strip()
    if not text:
        raise ValueError("text required")
    if len(text) > 20000:
        raise ValueError("text too long")
    result = analyze(text)
    payload = result.to_dict(detector_lang(lang))
    payload["parents"] = bool(parents)
    return payload


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def make_server(port=0, lang="zh-CN"):
    html = render_html(lang).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body, ctype="application/json", status=200):
            if isinstance(body, (dict, list)):
                body = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            self.server.last_ping = time.time()
            if parsed.path == "/__ping":
                return self._send(b"ok", "text/plain")
            if parsed.path in ("/", "/index.html"):
                return self._send(html, "text/html; charset=utf-8")
            if parsed.path == "/api/state":
                lang_q = (qs.get("lang") or ["zh-CN"])[0]
                return self._send(state_payload(lang_q))
            return self._send({"error": "not found"}, status=404)

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            self.server.last_ping = time.time()
            try:
                length = int(self.headers.get("Content-Length") or 0)
                data = json.loads(self.rfile.read(length) or b"{}")
            except Exception:
                return self._send({"error": "bad json"}, status=400)
            try:
                if parsed.path == "/api/analyze":
                    return self._send(do_analyze(
                        data.get("text"), data.get("lang", "zh-CN"),
                        parents=bool(data.get("parents"))))
                if parsed.path == "/api/check-update":
                    return self._send(updates.check_software_update())
                if parsed.path == "/api/download-update":
                    info = updates.check_software_update()
                    if not info["asset"]:
                        return self._send({"error": "no asset"}, status=400)
                    path = updates.download_update(info["asset"])
                    updates.open_path(os.path.dirname(path))
                    return self._send({"ok": True, "path": path,
                                       "latest": info["latest"]})
            except ValueError as exc:
                return self._send({"error": str(exc)}, status=400)
            except Exception as exc:
                return self._send({"error": str(exc)}, status=500)
            return self._send({"error": "not found"}, status=404)

        def log_message(self, *args):
            pass

    srv = _Server(("127.0.0.1", port), Handler)
    srv.last_ping = time.time()
    return srv


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""),
                 os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(
                    root, r"Microsoft\Edge\Application\msedge.exe"),
                    os.path.join(
                        root, r"Google\Chrome\Application\chrome.exe")]
        names += ["msedge", "chrome"]
    elif sys.platform == "darwin":
        names += ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "microsoft-edge", "google-chrome"]
    else:
        names += ["microsoft-edge", "google-chrome", "google-chrome-stable",
                  "chromium", "chromium-browser", "brave-browser"]
    found = []
    for n in names:
        path = n if os.path.isfile(n) else shutil.which(n)
        if path and path not in found:
            found.append(path)
    return found


def _open_app_window(url):
    for exe in _browser_candidates():
        profile = Path.home() / ".cache" / "ai-anti-scam" / "browser-profile"
        try:
            profile.mkdir(parents=True, exist_ok=True)
            kwargs = {"stdout": subprocess.DEVNULL,
                      "stderr": subprocess.DEVNULL,
                      "stdin": subprocess.DEVNULL}
            if os.name == "nt":
                # windowed exe 无控制台句柄, 子进程继承会失败/闪黑框
                kwargs["creationflags"] = getattr(
                    subprocess, "CREATE_NO_WINDOW", 0)
            return subprocess.Popen(
                [exe, f"--app={url}", "--window-size=1180,800",
                 f"--user-data-dir={profile}", "--no-first-run",
                 "--disable-extensions"], **kwargs)
        except Exception:
            continue
    return None


def main(argv=None):
    lang = detect_lang()
    srv = make_server(lang=lang)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        try:
            import webview  # optional: true native window when available
            webview.create_window(TITLE, url, width=1180, height=800,
                                  min_size=(860, 560))
            webview.start()
            return 0
        except ImportError:
            pass
        proc = _open_app_window(url)
        if proc is None:
            # 没有 Edge/Chrome 时不要跳默认浏览器页签: 抛错让入口
            # 打开 Tk 原生窗口兜底 (pack_entry 已处理)。
            raise RuntimeError("no Edge/Chrome app-window browser found")
        # 等窗口心跳: 冷启动/杀毒扫描时浏览器可能 >20s 才打开页面,
        # 首个心跳前给 120s; Edge/Chrome 把 --app 转发给已运行的
        # 同 profile 进程时启动器会立刻退出, 不能据此关服务器,
        # 否则刚打开的窗口就断连。心跳停 20s 才判定窗口已关。
        started = time.time()
        first_ping = srv.last_ping
        proc_exited_at = None
        while True:
            time.sleep(1)
            now = time.time()
            seen_ping = srv.last_ping > first_ping
            if proc.poll() is not None and proc_exited_at is None:
                proc_exited_at = now
            if seen_ping and now - srv.last_ping > 20:
                break
            if not seen_ping and proc_exited_at is not None \
                    and now - proc_exited_at > 15:
                break
            if not seen_ping and now - started > 120:
                break
        return 0
    finally:
        srv.shutdown()
        srv.server_close()


def self_test():
    """Headless smoke test: page renders, APIs answer; no GUI."""
    html = render_html()
    for token in ("nav_check", "paste_btn", "parents_mode", "/api/analyze",
                  "/api/check-update", "clipboard", "prefers-color-scheme",
                  "#f5f5f7"):
        assert token in html, token
    result = do_analyze(EXAMPLES["zh-CN"][0]["text"], "zh-CN",
                        parents=True)
    assert result["level"] in ("high", "critical"), result
    assert result["signals"] and result["advice"]
    srv = make_server()
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        with urllib.request.urlopen(base + "/", timeout=10) as resp:
            assert resp.status == 200
            assert "AI Anti-Scam" in resp.read().decode("utf-8")
        with urllib.request.urlopen(base + "/api/state?lang=en",
                                    timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        assert data["lang"] == "en" and len(data["examples"]) == 4
    finally:
        srv.shutdown()
        srv.server_close()
    print("self-test ok: anti-scam window page + APIs served")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
