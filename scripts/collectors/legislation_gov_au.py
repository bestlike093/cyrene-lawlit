#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
联邦法 legislation.gov.au · 可用
OPC 维护的官方 Register
入口: https://www.legislation.gov.au
分组: 05 大洋洲 / 澳大利亚

用法:
    python scripts/collectors/legislation_gov_au.py
    python scripts/collectors/legislation_gov_au.py --kw 关键词 --limit 20
    python scripts/collectors/legislation_gov_au.py --url <自己拼好的检索页>
    python scripts/collectors/legislation_gov_au.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("legislation-gov-au"))
