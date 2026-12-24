#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
西班牙 BOE · 可用
官方公报与合并立法，BOE-A 编号可永久引用
入口: https://www.boe.es
分组: 02 欧洲 / 西班牙与葡萄牙

用法:
    python scripts/collectors/boe_es.py
    python scripts/collectors/boe_es.py --kw 关键词 --limit 20
    python scripts/collectors/boe_es.py --url <自己拼好的检索页>
    python scripts/collectors/boe_es.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("boe-es"))
