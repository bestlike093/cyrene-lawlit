#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Casetext · 反爬
已被 Thomson Reuters 收购，独立站状态存疑
入口: https://casetext.com
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/casetext_com.py
    python scripts/collectors/casetext_com.py --kw 关键词 --limit 20
    python scripts/collectors/casetext_com.py --url <自己拼好的检索页>
    python scripts/collectors/casetext_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("casetext-com"))
