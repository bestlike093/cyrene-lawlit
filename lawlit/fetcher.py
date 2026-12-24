# -*- coding: utf-8 -*-
"""通用抓取引擎：按站点状态（可用 / 反爬 / 需代理 / 已迁移）选择路线。

- ok        → 直接 HTTP
- warn 反爬 → 先 HTTP；被拦（403/429/503 或拦截页）且有 playwright 时换无头 Chrome
- bad 需代理 → 默认跳过（中国大陆直连不到），除非显式 force
- move 已迁移 → 照常 HTTP（新地址已写在 url 里）

不做验证码破解；被拦就如实返回 blocked=True。
"""
from __future__ import annotations

import gzip
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

BLOCK_MARKERS = (
    "captcha",
    "安全验证",
    "访问过于频繁",
    "请开启 javascript",
    "just a moment",
    "attention required",
    "403 forbidden",
    "验证码",
    "人机验证",
    "cf-chl",
    "challenge-platform",
    "access denied",
)


@dataclass
class FetchResult:
    ok: bool
    url: str
    final_url: str = ""
    http_status: int = 0
    engine: str = "http"
    title: str = ""
    html: str = ""
    error: str = ""
    blocked: bool = False
    elapsed_ms: int = 0
    size: int = 0

    def summary(self) -> dict:
        return {
            "ok": self.ok,
            "url": self.url,
            "final_url": self.final_url or self.url,
            "http_status": self.http_status,
            "engine": self.engine,
            "title": self.title,
            "blocked": self.blocked,
            "error": self.error,
            "elapsed_ms": self.elapsed_ms,
            "size": self.size,
        }


def decode_body(raw: bytes, content_type: str = "") -> str:
    m = re.search(r"charset=([\w-]+)", content_type or "", re.I)
    encodings = []
    if m:
        encodings.append(m.group(1))
    encodings += ["utf-8", "gb18030"]
    for enc in encodings:
        try:
            text = raw.decode(enc)
            if text.count("\ufffd") <= 2:
                return text
        except (LookupError, UnicodeDecodeError):
            continue
    return raw.decode("utf-8", errors="replace")


def html_title(html: str) -> str:
    m = re.search(r"<title[^>]*>(.*?)</title>", html[:20000], re.S | re.I)
    if not m:
        return ""
    return re.sub(r"\s+", " ", m.group(1)).strip()[:200]


def looks_blocked(http_status: int, html: str) -> bool:
    if http_status in (401, 403, 429, 503) and len(html) < 60000:
        return True
    low = (html or "")[:8000].lower()
    return any(marker in low for marker in BLOCK_MARKERS)


def http_get(url: str, *, timeout: float = 20, retries: int = 2) -> FetchResult:
    """urllib 直连。返回 FetchResult（不抛异常）。"""
    t0 = time.time()
    last_err = ""
    for attempt in range(max(0, retries) + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": UA,
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.6",
                    "Accept-Encoding": "gzip",
                },
            )
            ctx = ssl.create_default_context()
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                    try:
                        raw = gzip.decompress(raw)
                    except OSError:
                        pass
                html = decode_body(raw, resp.headers.get("Content-Type", ""))
                return FetchResult(
                    ok=True,
                    url=url,
                    final_url=resp.geturl(),
                    http_status=resp.status,
                    engine="http",
                    title=html_title(html),
                    html=html,
                    blocked=looks_blocked(resp.status, html),
                    elapsed_ms=int((time.time() - t0) * 1000),
                    size=len(raw),
                )
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read(4000).decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            last_err = f"HTTP {exc.code}"
            if exc.code in (401, 403, 429, 503):
                return FetchResult(
                    ok=True,
                    url=url,
                    final_url=url,
                    http_status=exc.code,
                    title=html_title(body),
                    html=body,
                    blocked=True,
                    error=last_err,
                    elapsed_ms=int((time.time() - t0) * 1000),
                    size=len(body),
                )
            if exc.code < 500:
                break
        except Exception as exc:  # noqa: BLE001
            last_err = f"{type(exc).__name__}: {exc}"
        if attempt < retries:
            time.sleep(1.0 + attempt)
    return FetchResult(
        ok=False,
        url=url,
        error=last_err or "unknown",
        elapsed_ms=int((time.time() - t0) * 1000),
    )


def browser_get(url: str, *, timeout: float = 30) -> FetchResult:
    """无头 Chrome 抓取（playwright，可选依赖）。"""
    t0 = time.time()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return FetchResult(
            ok=False, url=url, engine="browser", error="未安装 playwright（pip install playwright）"
        )
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                channel="chrome",
                headless=True,
                args=["--disable-blink-features=AutomationControlled"],
            )
            try:
                ctx = browser.new_context(
                    locale="zh-CN", user_agent=UA, viewport={"width": 1366, "height": 900}
                )
                page = ctx.new_page()
                resp = page.goto(url, wait_until="domcontentloaded", timeout=int(timeout * 1000))
                page.wait_for_timeout(1500)
                html = page.content()
                status = resp.status if resp else 0
                return FetchResult(
                    ok=True,
                    url=url,
                    final_url=page.url,
                    http_status=status,
                    engine="browser",
                    title=page.title()[:200],
                    html=html,
                    blocked=looks_blocked(status, html),
                    elapsed_ms=int((time.time() - t0) * 1000),
                    size=len(html),
                )
            finally:
                browser.close()
    except Exception as exc:  # noqa: BLE001
        return FetchResult(
            ok=False,
            url=url,
            engine="browser",
            error=f"{type(exc).__name__}: {exc}",
            elapsed_ms=int((time.time() - t0) * 1000),
        )


def fetch(
    url: str,
    *,
    timeout: float = 20,
    retries: int = 1,
    allow_browser: bool = True,
) -> FetchResult:
    """HTTP 优先；被拦且允许浏览器时换无头 Chrome。"""
    res = http_get(url, timeout=timeout, retries=retries)
    if res.ok and not res.blocked:
        return res
    if not allow_browser:
        return res
    # 连接层失败（超时 / 拒绝）也试一次浏览器，有些站只认浏览器 TLS
    if res.blocked or not res.ok:
        b = browser_get(url, timeout=max(timeout, 30))
        if b.ok and not b.blocked:
            return b
        if b.ok and not res.ok:
            return b
    return res


def fetch_source(
    source: dict,
    *,
    kw: str = "",
    url: str = "",
    timeout: float = 20,
    allow_browser: bool = True,
    force: bool = False,
) -> FetchResult:
    """按注册表条目抓取。bad（需代理）默认跳过。"""
    if source.get("status") == "bad" and not force:
        return FetchResult(
            ok=False,
            url=url or source.get("url", ""),
            engine="skipped",
            error="需代理：中国大陆不可直连（加 --force 强制尝试）",
        )
    target = url or source.get("url", "")
    tpl = source.get("search_url") or ""
    if kw and tpl:
        target = tpl.format(
            kwp=urllib.parse.quote_plus(kw), kw=urllib.parse.quote(kw, safe="")
        )
    return fetch(target, timeout=timeout, allow_browser=allow_browser)
