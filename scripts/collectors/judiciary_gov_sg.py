#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
司法机构 · 可用
判词检索在 /judgments
入口: https://www.judiciary.gov.sg
分组: 01 亚洲 / 新加坡

用法:
    python scripts/collectors/judiciary_gov_sg.py
    python scripts/collectors/judiciary_gov_sg.py --kw 关键词 --limit 20
    python scripts/collectors/judiciary_gov_sg.py --url <自己拼好的检索页>
    python scripts/collectors/judiciary_gov_sg.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("judiciary-gov-sg"))
