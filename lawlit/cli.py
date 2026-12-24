"""lawlit 命令行入口。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .config import Settings
from .ledger import Ledger
from .models import Record
from .sanitize import cookie_names, redact
from .service import build_overview
from .sources import ALL as SOURCES


def _print(data) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_sources(args: argparse.Namespace) -> int:
    rows = [s.to_dict() for s in SOURCES.values()]
    if args.json:
        _print(rows)
    else:
        for s in SOURCES.values():
            tag = "开放" if s.open_access else "需登录"
            print(f"{s.id:<12} {s.name:<22} [{s.engine}/{tag}] 登录：{s.login}")
            print(f"{'':<12} {s.notes}")
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    settings = Settings.load(args.home)
    ledger = Ledger(settings.data_dir)
    seen = ledger.seen()
    out = []
    for kw in args.kw:
        for sid in (args.source or list(SOURCES)):
            if sid not in SOURCES:
                print(f"未知来源：{sid}", file=sys.stderr)
                return 2
            src = SOURCES[sid]
            plan = src.plan(kw)
            plan["known_titles"] = 0
            plan["seen_keys"] = len(seen)
            out.append(plan)
    _print(out)
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    settings = Settings.load(args.home)
    _print(Ledger(settings.data_dir).stats())
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    settings = Settings.load(args.home).ensure()
    rec = Record(
        source=args.source,
        title=args.title,
        url=args.url or "",
        doi=args.doi or "",
        year=args.year or "",
        venue=args.venue or "",
        file=args.file or "",
        status=args.status,
    )
    added = Ledger(settings.data_dir).append(rec)
    _print({"added": added, "key": rec.key, "title": rec.title})
    return 0


def cmd_sanitize(args: argparse.Namespace) -> int:
    if args.file:
        text = open(args.file, encoding="utf-8", errors="replace").read()
    else:
        text = sys.stdin.read()
    if args.cookie_names_only:
        _print(cookie_names(text))
    else:
        print(redact(text))
    return 0


def cmd_overview(args: argparse.Namespace) -> int:
    _print(build_overview(args.home))
    return 0


def cmd_version(_args: argparse.Namespace) -> int:
    print(__version__)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    from . import registry

    rows = registry.search(kw=args.kw, status=args.status, group=args.group, region=args.region)
    if args.json:
        _print(rows)
    else:
        for r in rows:
            print(f"{r['id']:<30} {r.get('status_label', ''):<4} {r['name']} — {r.get('note', '')[:52]}")
        print(f"共 {len(rows)} 条")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    from . import registry

    _print(registry.get(args.id))
    return 0


def cmd_collect(args: argparse.Namespace) -> int:
    from .collect import harvest

    res = harvest(
        args.id,
        kw=args.kw,
        url=args.url,
        limit=args.limit,
        allow_browser=not args.no_browser,
        timeout=args.timeout,
        save=not args.no_save,
        force=args.force,
        same_domain=not args.all_domains,
        only_kw=args.only_kw,
        home=args.home,
    )
    if args.json:
        _print(res)
    else:
        print(f"[{res['source']}] {res['name']} · {res.get('site_status_label', '')}")
        if not res.get("ok"):
            print(f"  没抓到: {res.get('error', '')}（引擎 {res.get('engine', '')}）")
        else:
            print(f"  引擎 {res.get('engine')} · HTTP {res.get('http_status')} · {res.get('elapsed_ms')} ms")
            if res.get("title"):
                print(f"  标题: {res['title']}")
            print(f"  链接: {res.get('link_count', 0)} 条")
            for i, lk in enumerate(res.get("links", [])[: args.limit], 1):
                print(f"   {i:>2}. {lk['text'][:60]} — {lk['url']}")
            if res.get("snapshot"):
                print(f"  快照: {res['snapshot']}")
    return 0 if res.get("ok") else 1


def cmd_probe(args: argparse.Namespace) -> int:
    from . import registry
    from .collect import probe, record_probe

    ids = args.id or [r["id"] for r in registry.search(status=args.status or "", group=args.group or "")]
    if args.limit:
        ids = ids[: args.limit]
    results = []
    for sid in ids:
        r = probe(sid, allow_browser=not args.no_browser, timeout=args.timeout, force=args.force)
        results.append(r)
        mark = "OK " if r.get("ok") else "-- "
        print(f"{mark}{sid:<30} http={r.get('http_status', 0):<4} {r.get('engine', ''):<7} {r.get('error', '')}")
    if not args.dry:
        fp = record_probe(results, args.home)
        print(f"已记录到 {fp}")
    return 0


def cmd_markdown(args: argparse.Namespace) -> int:
    from . import registry

    text = registry.to_markdown()
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"written {args.out}")
    else:
        print(text)
    return 0


def cmd_registry_stats(args: argparse.Namespace) -> int:
    from . import registry

    _print(registry.stats())
    return 0


def cmd_sites(args: argparse.Namespace) -> int:
    from . import sites as site_mod

    rows = site_mod.list_sites()
    if args.json:
        _print(rows)
    else:
        for r in rows:
            print(f"{r['id']:<34} {r['name']} — {r['note']}")
        print(f"共 {len(rows)} 个站点有专用检索解析")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    from . import sites as site_mod

    try:
        rows = site_mod.search(args.id, args.kw, args.limit)
    except Exception as exc:  # noqa: BLE001
        print(f"抓取失败：{type(exc).__name__}: {exc}")
        return 1
    if args.json:
        _print(rows)
    else:
        print(f"[{args.id}] {args.kw} → {len(rows)} 条")
        for i, r in enumerate(rows, 1):
            print(f"{i:>2}. {(r.get('title') or '')[:90]}")
            print(f"    {r.get('url') or ''}")
            bits = [x for x in [r.get("date"), r.get("snippet")] if x]
            if bits:
                print("    " + " · ".join(str(b)[:60] for b in bits))
    return 0


def cmd_corpus(args: argparse.Namespace) -> int:
    from . import corpus

    action = args.corpus_action or "list"
    if action == "list":
        if args.json:
            _print(
                {
                    "caselaw": corpus.CASELAW_PRESETS,
                    "statutes": corpus.STATUTE_PRESETS,
                }
            )
            return 0
        print(f"判例预设（{len(corpus.CASELAW_PRESETS)}）")
        for p in corpus.CASELAW_PRESETS:
            print(f"  {p['id']:<32} {p['title']}")
        print(f"\n法条预设（{len(corpus.STATUTE_PRESETS)}）")
        for p in corpus.STATUTE_PRESETS:
            print(f"  {p['id']:<28} {p['title']}")
        return 0

    if action == "case":
        key = args.key
        preset = corpus.find_caselaw_preset(key) if key else None
        if preset:
            reporter, volume, page, doc_id = (
                preset["reporter"], preset["volume"], preset["page"], preset["id"]
            )
        elif "/" in key:
            parts = key.split("/")
            if len(parts) != 3:
                print("格式：<reporter>/<volume>/<page>，例如 us/101/99")
                return 2
            reporter, volume, page = parts[0], int(parts[1]), int(parts[2])
            doc_id = f"{reporter}_{volume}_{page}"
        else:
            print(f"找不到判例预设：{key}（lawlit corpus 看清单）")
            return 2
        res = corpus.fetch_caselaw(reporter, volume, page)
        if not res.get("ok"):
            print(f"抓取失败：{res.get('error')}")
            return 1
        path = corpus.save_doc("cases", doc_id, res["text"], home=args.home)
        print(f"OK  {res.get('name')} | {res.get('date')} | {len(res['text'])} 字符")
        print(f"    {path}")
        print(f"    {res.get('url')}")
        return 0

    if action == "statute":
        key = args.key
        preset = corpus.find_statute_preset(key) if not key.startswith("http") else None
        if preset:
            url, cut, title, doc_id = preset["url"], preset.get("cut") or [], preset["title"], preset["id"]
            fallbacks = corpus.STATUTE_FALLBACKS.get(doc_id, [])
        elif key.startswith("http"):
            url, cut, title, doc_id, fallbacks = key, [], key, "statute", []
        else:
            print(f"找不到法条预设：{key}（lawlit corpus 看清单）")
            return 2
        res = corpus.fetch_statute(url, cut=cut)
        if not res.get("ok"):
            for alt in fallbacks:
                res = corpus.fetch_statute(alt, cut=cut)
                if res.get("ok"):
                    url = alt
                    break
        if not res.get("ok"):
            print(f"抓取失败：{res.get('error')}")
            return 1
        text = corpus.wrap_statute(title, url, res["text"])
        path = corpus.save_doc("statutes", doc_id, text, home=args.home)
        print(f"OK  {title} | {len(res['text'])} 字符")
        print(f"    {path}")
        print(f"    {url}")
        return 0

    print(f"未知子命令：{action}")
    return 2


def cmd_corpus_presets(args: argparse.Namespace) -> int:
    from . import corpus

    _print({"caselaw": corpus.CASELAW_PRESETS, "statutes": corpus.STATUTE_PRESETS})
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="lawlit", description="法学文献采集工具箱")
    p.add_argument("--home", default=None, help="数据目录（默认 ~/.lawlit 或 $LAWLIT_HOME）")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("sources", help="列出支持的文献来源")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_sources)

    pp = sub.add_parser("plan", help="生成检索计划（URL 列表，不联网）")
    pp.add_argument("--source", action="append", default=None, help="可重复；缺省为全部来源")
    pp.add_argument("--kw", action="append", required=True, help="关键词，可重复")
    pp.set_defaults(func=cmd_plan)

    st = sub.add_parser("stats", help="查看台账统计")
    st.set_defaults(func=cmd_stats)

    ad = sub.add_parser("add", help="向台账追加一条记录")
    ad.add_argument("--source", required=True)
    ad.add_argument("--title", required=True)
    ad.add_argument("--url", default="")
    ad.add_argument("--doi", default="")
    ad.add_argument("--year", default="")
    ad.add_argument("--venue", default="")
    ad.add_argument("--file", default="")
    ad.add_argument("--status", default="downloaded",
                    choices=["downloaded", "failed", "paid", "planned"])
    ad.set_defaults(func=cmd_add)

    sn = sub.add_parser("sanitize", help="脱敏：Cookie / token / 路径 / 机构名")
    sn.add_argument("file", nargs="?")
    sn.add_argument("--cookie-names-only", action="store_true")
    sn.set_defaults(func=cmd_sanitize)

    ov = sub.add_parser("overview", help="输出给插件 UI 的总览 JSON")
    ov.set_defaults(func=cmd_overview)

    vr = sub.add_parser("version", help="版本号")
    vr.set_defaults(func=cmd_version)

    # ---- 200 个比较法入口（cyrenelove.cn/sources/）
    ls = sub.add_parser("list", help="列出比较法入口（200 个）")
    ls.add_argument("--kw", default="", help="关键词（名称/说明/地区/URL）")
    ls.add_argument("--status", default="", choices=["ok", "warn", "bad", "move", "check", ""])
    ls.add_argument("--group", default="", help="大洲编号 00-06")
    ls.add_argument("--region", default="", help="地区关键词，如 香港")
    ls.add_argument("--json", action="store_true")
    ls.set_defaults(func=cmd_list)

    sh = sub.add_parser("show", help="看某个入口的完整信息")
    sh.add_argument("id")
    sh.set_defaults(func=cmd_show)

    co = sub.add_parser("collect", help="采集一个入口：抓页面 → 存快照 → 抽链接 → 写台账")
    co.add_argument("id")
    co.add_argument("--kw", default="", help="按关键词给链接打分/筛选")
    co.add_argument("--url", default="", help="改抓指定 URL（自己拼好的检索页）")
    co.add_argument("--limit", type=int, default=30)
    co.add_argument("--timeout", type=float, default=20.0)
    co.add_argument("--json", action="store_true")
    co.add_argument("--no-browser", action="store_true")
    co.add_argument("--no-save", action="store_true")
    co.add_argument("--all-domains", action="store_true")
    co.add_argument("--only-kw", action="store_true")
    co.add_argument("--force", action="store_true")
    co.set_defaults(func=cmd_collect)

    pr = sub.add_parser("probe", help="可达性探测（可批量），结果写 data/probe.json")
    pr.add_argument("id", nargs="*", help="不传则按 --status/--group 批量")
    pr.add_argument("--status", default="")
    pr.add_argument("--group", default="")
    pr.add_argument("--limit", type=int, default=0)
    pr.add_argument("--timeout", type=float, default=15.0)
    pr.add_argument("--no-browser", action="store_true")
    pr.add_argument("--force", action="store_true")
    pr.add_argument("--dry", action="store_true", help="只打印，不写 probe.json")
    pr.set_defaults(func=cmd_probe)

    md = sub.add_parser("markdown", help="导出 200 入口的 Markdown 清单")
    md.add_argument("--out", default="", help="写到文件；缺省打到 stdout")
    md.set_defaults(func=cmd_markdown)

    rs = sub.add_parser("registry-stats", help="入口注册表统计")
    rs.set_defaults(func=cmd_registry_stats)

    st = sub.add_parser("sites", help="列出带专用检索解析的站点")
    st.add_argument("--json", action="store_true")
    st.set_defaults(func=cmd_sites)

    se = sub.add_parser("search", help="在某个站点上检索（结构化结果）")
    se.add_argument("id")
    se.add_argument("kw")
    se.add_argument("--limit", type=int, default=10)
    se.add_argument("--json", action="store_true")
    se.set_defaults(func=cmd_search)

    # ---- 判例 / 法条 全文（旧 fetch_caselaw / fetch_statutes 整合）
    cp = sub.add_parser("corpus", help="判例/法条全文抓取（11 判例 + 17 法条预设）")
    cp.add_argument("--json", action="store_true")
    cp.set_defaults(func=cmd_corpus, corpus_action="list")
    cp_sub = cp.add_subparsers(dest="corpus_action")

    cp_list = cp_sub.add_parser("list", help="列出预设清单")
    cp_list.add_argument("--json", action="store_true")
    cp_list.set_defaults(func=cmd_corpus)

    cp_case = cp_sub.add_parser("case", help="抓一个判例全文（预设 id 或 reporter/vol/page）")
    cp_case.add_argument("key")
    cp_case.set_defaults(func=cmd_corpus)

    cp_st = cp_sub.add_parser("statute", help="抓一条法条全文（预设 id 或 URL）")
    cp_st.add_argument("key")
    cp_st.set_defaults(func=cmd_corpus)

    return p


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "home"):
        args.home = None
    return int(args.func(args) or 0)


if __name__ == "__main__":
    raise SystemExit(main())
