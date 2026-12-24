# -*- coding: utf-8 -*-
"""比较法入口注册表：200 个站点（来自 cyrenelove.cn/sources/ 2026-12-01 版）。

数据在 lawlit/registry_data.json，由 scripts/build_registry.py 从站点 HTML 生成。
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

DATA_FILE = Path(__file__).with_name("registry_data.json")

STATUS_LABELS = {
    "ok": "可用",
    "warn": "反爬",
    "bad": "需代理",
    "move": "已迁移",
    "check": "待核",
}
STATUS_ORDER = ["ok", "warn", "bad", "move", "check"]


@lru_cache(maxsize=1)
def _all() -> tuple[dict, ...]:
    if not DATA_FILE.is_file():
        return ()
    rows = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return tuple(rows)


def all_sources() -> list[dict]:
    return list(_all())


def get(sid: str) -> dict:
    for row in _all():
        if row["id"] == sid:
            return row
    near = [r["id"] for r in _all() if sid.lower() in r["id"].lower()][:5]
    hint = f"；相近：{', '.join(near)}" if near else ""
    raise KeyError(f"未知入口：{sid}{hint}")


def search(*, kw: str = "", status: str = "", group: str = "", region: str = "") -> list[dict]:
    """按关键词 / 状态 / 大洲 / 地区过滤。"""
    q = kw.strip().lower()
    out = []
    for row in _all():
        if status and row["status"] != status:
            continue
        if group and row["group"] != group:
            continue
        if region and region.lower() not in (row.get("region") or "").lower():
            continue
        if q:
            hay = " ".join(
                str(row.get(k, ""))
                for k in ("name", "note", "region", "group_name", "group_en", "url", "id")
            ).lower()
            if q not in hay:
                continue
        out.append(row)
    return out


def stats() -> dict:
    rows = _all()
    by_status: dict[str, int] = {}
    by_group: dict[str, int] = {}
    for row in rows:
        by_status[row["status"]] = by_status.get(row["status"], 0) + 1
        by_group[row["group"]] = by_group.get(row["group"], 0) + 1
    return {
        "total": len(rows),
        "by_status": by_status,
        "by_group": by_group,
        "file": str(DATA_FILE),
    }


def to_markdown() -> str:
    """把 200 条渲染成一份可直接贴的 Markdown 清单。"""
    lines = ["# 比较法研究入口（200）", "", f"共 {len(_all())} 个入口。", ""]
    gname = ""
    region = ""
    for row in _all():
        if row["group"] != gname:
            gname = row["group"]
            region = ""
            lines.append(f"## {gname} {row['group_name']}（{row.get('group_en', '')}）")
            lines.append("")
        if row.get("region") != region and row.get("region"):
            region = row["region"]
            lines.append(f"### {region}")
            lines.append("")
        lines.append(
            f"- [{row['name']}]({row['url']}) — {row.get('note', '')} `{row.get('status_label', '')}`"
        )
    return "\n".join(lines) + "\n"
