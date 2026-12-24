#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
台湾立法院法律系统 · 需代理
law.gov.tw 不存在，立法院系统在这个域
入口: https://lis.ly.gov.tw/lglawc/lglawc
分组: 01 亚洲 / 中华人民共和国台湾省

用法:
    python scripts/collectors/lis_ly_gov_tw.py
    python scripts/collectors/lis_ly_gov_tw.py --kw 关键词 --limit 20
    python scripts/collectors/lis_ly_gov_tw.py --url <自己拼好的检索页>
    python scripts/collectors/lis_ly_gov_tw.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lis-ly-gov-tw"))
