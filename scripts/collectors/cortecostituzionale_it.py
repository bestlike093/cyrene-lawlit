#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
宪法法院 · 反爬
官方判决全文，比 giurcost 更权威
入口: https://www.cortecostituzionale.it
分组: 02 欧洲 / 意大利

用法:
    python scripts/collectors/cortecostituzionale_it.py
    python scripts/collectors/cortecostituzionale_it.py --kw 关键词 --limit 20
    python scripts/collectors/cortecostituzionale_it.py --url <自己拼好的检索页>
    python scripts/collectors/cortecostituzionale_it.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("cortecostituzionale-it"))
