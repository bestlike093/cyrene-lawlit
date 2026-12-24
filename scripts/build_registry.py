# -*- coding: utf-8 -*-
"""从 cyrenelove.cn/sources/ 的静态 HTML 解析出 200 个入口 → lawlit/registry_data.json。"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "lawlit" / "registry_data.json"
DEFAULT_SRC = Path(r"E:\cyrenelove.cn-站点-20261202\sources\index.html")

STATUS_MAP = {"ok": "ok", "warn": "warn", "bad": "bad", "move": "move", "check": "check"}
STATUS_LABEL = {"ok": "可用", "warn": "反爬", "bad": "需代理", "move": "已迁移", "check": "待核"}

GROUP_RE = re.compile(r'<section class="group" id="(g\d+)">(.*?)</section>', re.S)
H2_RE = re.compile(r"<h2>(.*?)</h2>", re.S)
H2EN_RE = re.compile(r'<div class="group-en">(.*?)</div>', re.S)
H3_RE = re.compile(r'<h3 class="region">(.*?)\s*<span>(\d+)</span></h3>', re.S)
ROW_RE = re.compile(r'<div class="link-row">(.*?)</div>', re.S)
NAME_RE = re.compile(r'<a class="link-name" href="([^"]+)"[^>]*>(.*?)</a>', re.S)
NOTE_RE = re.compile(r'<span class="link-note">(.*?)</span>', re.S)
ST_RE = re.compile(r'<span class="st (\w+)" data-tip="([^"]*)">(.*?)</span>', re.S)


def clean(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def slug_for(url: str) -> str:
    m = re.match(r"https?://([^/]+)", url)
    host = (m.group(1) if m else url).lower()
    if host.startswith("www."):
        host = host[4:]
    parts = host.split(".")
    if len(parts) > 2:
        # 用后两段做主域名，前面的子域作为前缀
        sub = "-".join(parts[:-2])
        host = f"{sub}-{'.'.join(parts[-2:])}"
    return re.sub(r"[^a-z0-9]+", "-", host).strip("-")


def parse(src: Path = DEFAULT_SRC) -> list[dict]:
    text = src.read_text(encoding="utf-8")
    rows: list[dict] = []
    seen: dict[str, int] = {}

    for gm in GROUP_RE.finditer(text):
        gid = gm.group(1)[1:]  # 00..06
        body = gm.group(2)
        h2 = H2_RE.search(body)
        h2en = H2EN_RE.search(body)
        gname = clean(h2.group(1) if h2 else "")
        gen = clean(h2en.group(1) if h2en else "")
        # 按 region 切块
        chunks = re.split(r'(<h3 class="region">.*?</h3>)', body)
        region = None
        for piece in chunks:
            hm = H3_RE.search(piece)
            if hm:
                region = clean(hm.group(1))
                continue
            for rm in ROW_RE.finditer(piece):
                row = rm.group(1)
                nm = NAME_RE.search(row)
                if not nm:
                    continue
                url = html.unescape(nm.group(1).strip())
                name = clean(nm.group(2))
                nt = NOTE_RE.search(row)
                note = clean(nt.group(1) if nt else "")
                sm = ST_RE.search(row)
                status = STATUS_MAP.get(sm.group(1), "check") if sm else "ok"
                tip = html.unescape(sm.group(2)) if sm else ""
                base = slug_for(url)
                seen[base] = seen.get(base, 0) + 1
                sid = base if seen[base] == 1 else f"{base}-{seen[base]}"
                rows.append(
                    {
                        "id": sid,
                        "name": name,
                        "url": url,
                        "note": note,
                        "status": status,
                        "status_label": STATUS_LABEL.get(status, ""),
                        "tip": tip,
                        "group": gid,
                        "group_name": gname,
                        "group_en": gen,
                        "region": region,
                    }
                )
    return rows


def main() -> int:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SRC
    rows = parse(src)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    from collections import Counter
    print("total:", len(rows))
    print("by status:", dict(Counter(r["status"] for r in rows)))
    print("by group:", dict(Counter(r["group"] for r in rows)))
    ids = [r["id"] for r in rows]
    print("unique ids:", len(set(ids)))
    print("sample:", json.dumps(rows[0], ensure_ascii=False))
    print("written", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
