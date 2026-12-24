#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
NZ Law Reports · 可用
判例报道与检索入口
入口: https://www.lawreports.nz
分组: 05 大洋洲 / 新西兰

用法:
    python scripts/collectors/lawreports_nz.py
    python scripts/collectors/lawreports_nz.py --kw 关键词 --limit 20
    python scripts/collectors/lawreports_nz.py --url <自己拼好的检索页>
    python scripts/collectors/lawreports_nz.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lawreports-nz"))
