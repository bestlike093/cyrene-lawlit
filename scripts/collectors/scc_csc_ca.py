#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
最高法院 · 可用
法院门户
入口: https://www.scc-csc.ca
分组: 03 北美洲 / 加拿大

用法:
    python scripts/collectors/scc_csc_ca.py
    python scripts/collectors/scc_csc_ca.py --kw 关键词 --limit 20
    python scripts/collectors/scc_csc_ca.py --url <自己拼好的检索页>
    python scripts/collectors/scc_csc_ca.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("scc-csc-ca"))
