#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
纽约法院 · 需代理
统一法院系统已迁到 ww2 子域
入口: https://ww2.nycourts.gov/
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/ww2_nycourts_gov.py
    python scripts/collectors/ww2_nycourts_gov.py --kw 关键词 --limit 20
    python scripts/collectors/ww2_nycourts_gov.py --url <自己拼好的检索页>
    python scripts/collectors/ww2_nycourts_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ww2-nycourts-gov"))
