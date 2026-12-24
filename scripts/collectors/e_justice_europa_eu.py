#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
欧洲司法门户 e-Justice · 反爬
成员国法律数据库入口
入口: https://www.e-justice.europa.eu
分组: 02 欧洲 / 欧盟

用法:
    python scripts/collectors/e_justice_europa_eu.py
    python scripts/collectors/e_justice_europa_eu.py --kw 关键词 --limit 20
    python scripts/collectors/e_justice_europa_eu.py --url <自己拼好的检索页>
    python scripts/collectors/e_justice_europa_eu.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("e-justice-europa-eu"))
