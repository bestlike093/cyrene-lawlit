#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
FindLaw Caselaw · 反爬
州与联邦判例库
入口: https://caselaw.findlaw.com
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/caselaw_findlaw_com.py
    python scripts/collectors/caselaw_findlaw_com.py --kw 关键词 --limit 20
    python scripts/collectors/caselaw_findlaw_com.py --url <自己拼好的检索页>
    python scripts/collectors/caselaw_findlaw_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("caselaw-findlaw-com"))
