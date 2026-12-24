# -*- coding: utf-8 -*-
"""采集层：抓一个入口 → 存快照 → 抽链接 → 写台账。

给 200 个 collectors/*.py 和 `lawlit collect` 共用。
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
import re
import time
import urllib.parse
from pathlib import Path

from . import registry
from .config import Settings
from .fetcher import FetchResult, fetch_source
from .ledger import Ledger
from .models import Record

ANCHOR_RE = re.compile(
    r'<a[^>]+href\s*=\s*["\']([^"\']+)["\'][^>]*>(.*?)</a>', re.S | re.I
)
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def _text(raw: str) -> str:
    return WS_RE.sub(" ", html_lib.unescape(TAG_RE.sub(" ", raw))).strip()


def registrable(host: str) -> str:
    parts = [p for p in (host or "").lower().split(".") if p]
    if len(parts) >= 2:
        return ".".join(parts[-2:])
    return host.lower()


def extract_links(
    page_html: str,
    base_url: str,
    *,
    kw: str = "",
    limit: int = 30,
    same_domain: bool = True,
    only_kw: bool = False,
) -> list[dict]:
    """从 HTML 里抽 <a> 链接；可按关键词打分/过滤。"""
    base_host = urllib.parse.urlsplit(base_url).netloc
    base_root = registrable(base_host)
    kw_low = (kw or "").strip().lower()
    seen: set[str] = set()
    rows: list[dict] = []

    for m in ANCHOR_RE.finditer(page_html or ""):
        href = html_lib.unescape(m.group(1).strip())
        if not href or href.startswith(("#", "javascript:", "mailto:", "tel:")):
            continue
        url = urllib.parse.urljoin(base_url, href)
        if not url.lower().startswith(("http://", "https://")):
            continue
        if url in seen:
            continue
        host = urllib.parse.urlsplit(url).netloc
        if same_domain and registrable(host) != base_root:
            continue
        text = _text(m.group(2))[:200]
        score = 0
        if kw_low:
            if kw_low in text.lower():
                score += 2
            if kw_low in url.lower():
                score += 1
        if only_kw and kw_low and score == 0:
            continue
        seen.add(url)
        rows.append({"text": text or url, "url": url, "score": score})

    rows.sort(key=lambda r: (-r["score"], r["text"]))
    return rows[: max(1, limit)]


def _snapshot_path(settings: Settings, sid: str) -> Path:
    folder = settings.data_dir / "pages"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"{sid}-{time.strftime('%Y%m%d-%H%M%S')}.html"


def harvest(
    sid: str,
    *,
    kw: str = "",
    url: str = "",
    limit: int = 30,
    allow_browser: bool = True,
    timeout: float = 20,
    save: bool = True,
    force: bool = False,
    same_domain: bool = True,
    only_kw: bool = False,
    home: str | None = None,
) -> dict:
    """抓一个入口的首页（或指定 url），抽链接，写台账 + 快照。"""
    src = registry.get(sid)
    settings = Settings.load(home).ensure()
    fr: FetchResult = fetch_source(
        src, kw=kw, url=url, timeout=timeout, allow_browser=allow_browser, force=force
    )
    out: dict = {
        "source": sid,
        "name": src["name"],
        "site_status": src["status"],
        "site_status_label": src.get("status_label", ""),
        "ok": bool(fr.ok and not fr.blocked),
        **{k: v for k, v in fr.summary().items() if k != "ok"},
    }
    if not fr.ok:
        out["error"] = fr.error or "fetch failed"
        return out
    if fr.blocked:
        out["error"] = "页面被拦截（反爬/验证），未抽链接"
        return out

    links = extract_links(
        fr.html,
        fr.final_url or fr.url,
        kw=kw,
        limit=limit,
        same_domain=same_domain,
        only_kw=only_kw,
    )
    out["links"] = links
    out["link_count"] = len(links)

    if save:
        snap = _snapshot_path(settings, sid)
        try:
            snap.write_text(fr.html, encoding="utf-8")
            out["snapshot"] = str(snap)
            ledger = Ledger(settings.data_dir)
            ledger.append(
                Record(
                    source=sid,
                    title=fr.title or src["name"],
                    url=fr.final_url or fr.url,
                    file=str(snap),
                    status="downloaded",
                )
            )
        except OSError as exc:
            out["save_error"] = str(exc)
    return out


def record_probe(results: list[dict], home: str | None = None) -> Path:
    settings = Settings.load(home).ensure()
    fp = settings.data_dir / "probe.json"
    data: dict = {}
    if fp.is_file():
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
    for r in results:
        data[r["source"]] = r
    data["_updated"] = time.strftime("%Y-%m-%d %H:%M:%S")
    fp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return fp


def probe(
    sid: str,
    *,
    kw: str = "",
    url: str = "",
    allow_browser: bool = True,
    timeout: float = 15,
    force: bool = False,
) -> dict:
    """只做可达性探测（不存快照、不写台账）。"""
    src = registry.get(sid)
    fr = fetch_source(
        src, kw=kw, url=url, timeout=timeout, allow_browser=allow_browser, force=force
    )
    return {
        "source": sid,
        "name": src["name"],
        "listed_status": src["status"],
        "ok": bool(fr.ok and not fr.blocked),
        **{k: v for k, v in fr.summary().items() if k != "ok"},
    }


# ------------------------------------------------------------------ 脚本入口
def run_cli(sid: str, argv: list[str] | None = None) -> int:
    """200 个 collectors/<id>.py 的共用入口。"""
    src = registry.get(sid)
    ap = argparse.ArgumentParser(
        prog=f"collect_{sid}",
        description=f"{src['name']} — {src.get('note', '')}（站点状态：{src.get('status_label', '')}）",
    )
    ap.add_argument("--kw", default="", help="按关键词筛链接（链接文字/URL 命中优先）")
    ap.add_argument("--url", default="", help="改抓指定 URL（例如自己拼好的检索页）")
    ap.add_argument("--limit", type=int, default=30, help="最多输出多少条链接（默认 30）")
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--json", action="store_true", help="输出完整 JSON")
    ap.add_argument("--no-browser", action="store_true", help="只用 HTTP，不上无头浏览器")
    ap.add_argument("--no-save", action="store_true", help="不存快照、不写台账")
    ap.add_argument("--all-domains", action="store_true", help="链接不限同域")
    ap.add_argument("--only-kw", action="store_true", help="只留命中关键词的链接")
    ap.add_argument("--force", action="store_true", help="需代理站点也硬试")
    args = ap.parse_args(argv)

    res = harvest(
        sid,
        kw=args.kw,
        url=args.url,
        limit=args.limit,
        allow_browser=not args.no_browser,
        timeout=args.timeout,
        save=not args.no_save,
        force=args.force,
        same_domain=not args.all_domains,
        only_kw=args.only_kw,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0 if res.get("ok") else 1

    head = f"[{src['id']}] {src['name']} · {src.get('status_label', '')}"
    print(head)
    print(f"  入口: {res.get('final_url') or src['url']}")
    if not res.get("ok"):
        print(f"  没抓到: {res.get('error', '')}（引擎 {res.get('engine', '')}）")
        return 1
    print(f"  引擎: {res.get('engine')} · HTTP {res.get('http_status')} · {res.get('elapsed_ms')} ms")
    if res.get("title"):
        print(f"  标题: {res['title']}")
    print(f"  链接: {res.get('link_count', 0)} 条")
    for i, lk in enumerate(res.get("links", [])[: args.limit], 1):
        print(f"   {i:>2}. {lk['text'][:60]} — {lk['url']}")
    if res.get("snapshot"):
        print(f"  快照: {res['snapshot']}")
    return 0
