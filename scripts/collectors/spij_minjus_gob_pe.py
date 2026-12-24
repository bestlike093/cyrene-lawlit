#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
秘鲁 SPIJ · 需代理
司法部法律信息系统
入口: https://spij.minjus.gob.pe
分组: 04 南美洲 / 哥伦比亚与秘鲁

用法:
    python scripts/collectors/spij_minjus_gob_pe.py
    python scripts/collectors/spij_minjus_gob_pe.py --kw 关键词 --limit 20
    python scripts/collectors/spij_minjus_gob_pe.py --url <自己拼好的检索页>
    python scripts/collectors/spij_minjus_gob_pe.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("spij-minjus-gob-pe"))
