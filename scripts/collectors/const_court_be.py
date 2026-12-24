#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
比利时宪法法院 · 需代理
官方域名是 const-court
入口: https://www.const-court.be
分组: 02 欧洲 / 荷兰与比利时

用法:
    python scripts/collectors/const_court_be.py
    python scripts/collectors/const_court_be.py --kw 关键词 --limit 20
    python scripts/collectors/const_court_be.py --url <自己拼好的检索页>
    python scripts/collectors/const_court_be.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("const-court-be"))
