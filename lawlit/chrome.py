# -*- coding: utf-8 -*-
"""用本机 Chrome（playwright channel="chrome"）抓 JS 渲染的页面。

用于：
- 只在浏览器里跑得出来的站（HKLII 等 SPA）
- 需要真实浏览器指纹才放行的站（CloudFront 对 headless 有拦截时，可传 headless=False）

找不到 playwright / 本机 Chrome 时抛 ChromeError，由调用方决定怎么退。
"""
from __future__ import annotations

import time


class ChromeError(RuntimeError):
    """本机 Chrome 不可用或渲染失败。"""


def chrome_available() -> bool:
    """playwright 装了 + 本机有 Chrome。"""
    try:
        import playwright  # noqa: F401
    except ImportError:
        return False
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            try:
                b = pw.chromium.launch(channel="chrome", headless=True)
                b.close()
                return True
            except Exception:  # noqa: BLE001
                return False
    except Exception:  # noqa: BLE001
        return False


def render(
    url: str,
    *,
    wait_ms: int = 4000,
    headless: bool = True,
    timeout_ms: int = 60000,
    locale: str = "zh-CN",
    click: tuple[str, ...] = (),
    wait_selector: str = "",
    warm_url: str = "",
) -> str:
    """在 Chrome 里打开 url、等 JS 跑完，返回渲染后的 HTML。

    click: 打开后要顺手点掉的元素选择器（比如 cookie 同意按钮 #accept）。
    wait_selector: 点完之后等这个元素出现（最多 timeout_ms）再取 HTML —— 给
        结果出来得慢的 SPA 用。
    warm_url: 先打开这个页面「暖一下」（过 WAF 挑战、拿 cookie）再跳去 url。
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:  # noqa: F841
        raise ChromeError("没装 playwright（pip install playwright）") from None

    t0 = time.time()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel="chrome", headless=headless)
            try:
                ctx = browser.new_context(
                    locale=locale, viewport={"width": 1440, "height": 900}
                )
                page = ctx.new_page()
                if warm_url:
                    page.goto(warm_url, wait_until="domcontentloaded", timeout=timeout_ms)
                    page.wait_for_timeout(wait_ms)
                page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
                page.wait_for_timeout(wait_ms)
                for sel in click:
                    try:
                        page.click(sel, timeout=2500)
                        page.wait_for_timeout(max(2500, wait_ms))
                    except Exception:  # noqa: BLE001
                        pass
                if wait_selector:
                    try:
                        page.wait_for_selector(wait_selector, timeout=timeout_ms)
                        page.wait_for_timeout(1500)
                    except Exception:  # noqa: BLE001
                        pass
                html = page.content()
                return html
            finally:
                browser.close()
    except ChromeError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise ChromeError(f"Chrome 渲染失败（{time.time() - t0:.0f}s）：{type(exc).__name__}: {exc}") from exc


def render_text(
    url: str,
    *,
    wait_ms: int = 4000,
    headless: bool = True,
    timeout_ms: int = 60000,
    locale: str = "zh-CN",
) -> str:
    """同上，但返回 document.body.innerText（纯文本）。"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise ChromeError("没装 playwright（pip install playwright）") from None

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel="chrome", headless=headless)
            try:
                ctx = browser.new_context(
                    locale=locale, viewport={"width": 1440, "height": 900}
                )
                page = ctx.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
                page.wait_for_timeout(wait_ms)
                return page.inner_text("body")
            finally:
                browser.close()
    except ChromeError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise ChromeError(f"Chrome 渲染失败：{type(exc).__name__}: {exc}") from exc
