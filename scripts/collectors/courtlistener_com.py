#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
CourtListener · 可用
美国联邦与州判例，免费 REST API
入口: https://www.courtlistener.com
分组: 00 跨国与比较法

用法:
    python scripts/collectors/courtlistener_com.py
    python scripts/collectors/courtlistener_com.py --kw 关键词 --limit 20
    python scripts/collectors/courtlistener_com.py --url <自己拼好的检索页>
    python scripts/collectors/courtlistener_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("courtlistener-com"))
