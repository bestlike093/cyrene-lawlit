#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
澳门搜法易 · 反爬
法规与公报全文检索，最好用的澳门入口
入口: https://search.bo.dsaj.gov.mo
分组: 01 亚洲 / 中华人民共和国澳门特别行政区

用法:
    python scripts/collectors/search_bo_dsaj_gov_mo.py
    python scripts/collectors/search_bo_dsaj_gov_mo.py --kw 关键词 --limit 20
    python scripts/collectors/search_bo_dsaj_gov_mo.py --url <自己拼好的检索页>
    python scripts/collectors/search_bo_dsaj_gov_mo.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("search-bo-dsaj-gov-mo"))
