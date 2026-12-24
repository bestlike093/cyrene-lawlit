#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
LOC · Guide to Law Online · 反爬
美国国会图书馆按国别整理的官方法律入口清单
入口: https://www.loc.gov/law/help/guide/
分组: 00 跨国与比较法

用法:
    python scripts/collectors/loc_gov.py
    python scripts/collectors/loc_gov.py --kw 关键词 --limit 20
    python scripts/collectors/loc_gov.py --url <自己拼好的检索页>
    python scripts/collectors/loc_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("loc-gov"))
