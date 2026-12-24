#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
瑞士联邦行政法院 · 需代理
官方域名缩写是 bvger
入口: https://www.bvger.ch
分组: 02 欧洲 / 奥地利与瑞士

用法:
    python scripts/collectors/bvger_ch.py
    python scripts/collectors/bvger_ch.py --kw 关键词 --limit 20
    python scripts/collectors/bvger_ch.py --url <自己拼好的检索页>
    python scripts/collectors/bvger_ch.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("bvger-ch"))
