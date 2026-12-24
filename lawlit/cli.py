"""lawlit 命令行入口。"""

from __future__ import annotations

import argparse
import json
import sys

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
