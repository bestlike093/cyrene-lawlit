#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
加州立法 · 反爬
含在办追踪功能
入口: https://leginfo.legislature.ca.gov
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/leginfo_legislature_ca_gov.py
    python scripts/collectors/leginfo_legislature_ca_gov.py --kw 关键词 --limit 20
    python scripts/collectors/leginfo_legislature_ca_gov.py --url <自己拼好的检索页>
    python scripts/collectors/leginfo_legislature_ca_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("leginfo-legislature-ca-gov"))
