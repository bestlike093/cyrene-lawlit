#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
葡萄牙共和国公报 · 反爬
现行公报与电子立法
入口: https://diariodarepublica.pt
分组: 02 欧洲 / 西班牙与葡萄牙

用法:
    python scripts/collectors/diariodarepublica_pt.py
    python scripts/collectors/diariodarepublica_pt.py --kw 关键词 --limit 20
    python scripts/collectors/diariodarepublica_pt.py --url <自己拼好的检索页>
    python scripts/collectors/diariodarepublica_pt.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("diariodarepublica-pt"))
