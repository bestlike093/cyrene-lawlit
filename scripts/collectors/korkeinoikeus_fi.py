#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
芬兰最高法院 · 可用
官方域名没有连字符
入口: https://korkeinoikeus.fi
分组: 02 欧洲 / 北欧

用法:
    python scripts/collectors/korkeinoikeus_fi.py
    python scripts/collectors/korkeinoikeus_fi.py --kw 关键词 --limit 20
    python scripts/collectors/korkeinoikeus_fi.py --url <自己拼好的检索页>
    python scripts/collectors/korkeinoikeus_fi.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("korkeinoikeus-fi"))
