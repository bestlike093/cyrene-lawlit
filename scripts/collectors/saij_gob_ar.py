#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
SAIJ 法律信息系统 · 需代理
司法部官方法律数据库
入口: https://www.saij.gob.ar
分组: 04 南美洲 / 阿根廷

用法:
    python scripts/collectors/saij_gob_ar.py
    python scripts/collectors/saij_gob_ar.py --kw 关键词 --limit 20
    python scripts/collectors/saij_gob_ar.py --url <自己拼好的检索页>
    python scripts/collectors/saij_gob_ar.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("saij-gob-ar"))
