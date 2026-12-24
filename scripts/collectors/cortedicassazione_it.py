#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
最高法院 · 需代理
含 Ricerca sentenze，比 Italgiure 稳
入口: https://www.cortedicassazione.it
分组: 02 欧洲 / 意大利

用法:
    python scripts/collectors/cortedicassazione_it.py
    python scripts/collectors/cortedicassazione_it.py --kw 关键词 --limit 20
    python scripts/collectors/cortedicassazione_it.py --url <自己拼好的检索页>
    python scripts/collectors/cortedicassazione_it.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("cortedicassazione-it"))
