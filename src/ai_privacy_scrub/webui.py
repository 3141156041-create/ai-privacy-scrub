# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-fe227731-205cfa72
"""Clean minimal desktop window: one-click privacy scrubbing.

Zero dependencies. Serves the single-file page on 127.0.0.1 and opens it
like a native app (pywebview if installed, else Edge/Chrome ``--app``
window, else default browser). Detection and scrubbing run entirely on
this computer; the only network use is the optional update check. The
page pings the local server; when the window closes the pings stop and
this process exits, so a windowed exe never lingers invisibly.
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
from .cli import DEMO
from .core import CATEGORIES, MODES, RISK, detect, restore, scrub
from .i18n import detect_lang, t

TITLE = "Privacy Scrub"
PROFILE_DIR = "ai-privacy-scrub"
MAX_TEXT = 200000
# Flat version of assets/icon.svg (same glyph, solid colour for the window).
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="232" fill="#0e9488"/>'
    '<g stroke="#fff" stroke-width="54" stroke-linecap="round" '
    'stroke-linejoin="round"><path d="M386 486 V394 A126 126 0 0 1 638 394 '
    'V486" fill="none"/><rect x="316" y="470" width="392" height="318" '
    'rx="56" fill="none"/><circle cx="512" cy="590" r="40" fill="#fff" '
    'stroke="none"/><path d="M512 614 V686" stroke-width="44"/></g></svg>'
)


def window_lang(lang):
    """Window language code (zh-CN/en/...) with a safe fallback."""
    if lang in UI:
        return lang
    if str(lang or "").lower().startswith("zh"):
        return "zh-CN"
    base = str(lang or "").split("-")[0].lower()
    return base if base in UI else "zh-CN"


def core_lang(lang):
    lang = window_lang(lang)
    return "zh" if lang == "zh-CN" else lang


def detect_window_lang():
    return window_lang(detect_lang())


def render_html(lang="zh-CN"):
    ui = json.dumps(UI, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__UI_JSON__", ui)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__LS_KEY__", "privacy-scrub-lang")
                .replace("__DEFAULT_LANG__", window_lang(lang)))


def _counts_payload(findings, lang):
    counts = {}
    for f in findings:
        counts[f.category] = counts.get(f.category, 0) + 1
    return [{"category": cat, "label": t(lang, "cat_" + cat),
             "count": counts[cat], "risk": RISK.get(cat, "medium")}
            for cat in CATEGORIES if cat in counts]


def state_payload(lang="zh-CN"):
    lang = window_lang(lang)
    cl = core_lang(lang)
    return {
        "lang": lang, "version": __version__, "ready": True,
        "modes": list(MODES), "sample": DEMO,
        "categories": [{"key": cat, "label": t(cl, "cat_" + cat),
                        "risk": RISK.get(cat, "medium")}
                       for cat in CATEGORIES],
    }


def _clean_text(text):
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    if len(text) > MAX_TEXT:
        raise ValueError("text too long")
    return text


def detect_payload(text, lang="zh-CN"):
    text = _clean_text(text)
    cl = core_lang(lang)
    findings = detect(text)
    return {"total": len(findings),
            "has_high": any(f.risk == "high" for f in findings),
            "counts": _counts_payload(findings, cl)}


def scrub_payload(text, mode="placeholder", lang="zh-CN"):
    text = _clean_text(text)
    if mode not in MODES:
        raise ValueError("bad mode")
    cl = core_lang(lang)
    result = scrub(text, mode=mode, lang=cl)
    return {"text": result.text, "mode": mode,
            "total": len(result.findings), "has_high": result.has_high,
            "counts": _counts_payload(result.findings, cl),
            "mapping": result.mapping}


def restore_payload(text, mapping):
    text = _clean_text(text)
    if not isinstance(mapping, dict) or len(mapping) > 2000:
        raise ValueError("bad mapping")
    clean = {str(k): str(v) for k, v in mapping.items()}
    restored_text, count = restore(text, clean)
    return {"text": restored_text, "restored": count}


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
                return self._send(state_payload(
                    (qs.get("lang") or ["zh-CN"])[0]))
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
                if parsed.path == "/api/detect":
                    return self._send(detect_payload(
                        data.get("text", ""), data.get("lang", "zh-CN")))
                if parsed.path == "/api/scrub":
                    return self._send(scrub_payload(
                        data.get("text", ""), data.get("mode", "placeholder"),
                        data.get("lang", "zh-CN")))
                if parsed.path == "/api/restore":
                    return self._send(restore_payload(
                        data.get("text", ""), data.get("mapping")))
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


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""),
                 os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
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
        profile = Path.home() / ".cache" / PROFILE_DIR / "browser-profile"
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
    lang = detect_window_lang()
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
    for token in ("nav_scrub", "paste_clip", "/api/detect", "/api/scrub",
                  "/api/restore", "/api/check-update", "prefers-color-scheme",
                  "#f5f5f7", "navigator.clipboard"):
        assert token in html, token
    srv = make_server()
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        with urllib.request.urlopen(base + "/", timeout=10) as resp:
            assert resp.status == 200
            assert "Privacy Scrub" in resp.read().decode("utf-8")
        with urllib.request.urlopen(base + "/api/state?lang=en",
                                    timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        assert data["ready"] and len(data["categories"]) == 14
        body = json.dumps({"text": DEMO, "mode": "placeholder",
                           "lang": "zh-CN"}).encode("utf-8")
        req = urllib.request.Request(
            base + "/api/scrub", data=body,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            out = json.loads(resp.read().decode("utf-8"))
        assert out["total"] >= 5 and "13812345678" not in out["text"]
    finally:
        srv.shutdown()
        srv.server_close()
    print("self-test ok: scrub window page + APIs served")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
