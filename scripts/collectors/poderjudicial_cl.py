#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
司法机构 · 需代理
判决检索
入口: https://www.poderjudicial.cl
分组: 04 南美洲 / 智利

用法:
    python scripts/collectors/poderjudicial_cl.py
    python scripts/collectors/poderjudicial_cl.py --kw 关键词 --limit 20
    python scripts/collectors/poderjudicial_cl.py --url <自己拼好的检索页>
    python scripts/collectors/poderjudicial_cl.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("poderjudicial-cl"))
