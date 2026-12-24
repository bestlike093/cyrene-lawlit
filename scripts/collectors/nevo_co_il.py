#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Nevo · 可用
希伯来语最全，商业库
入口: https://www.nevo.co.il
分组: 01 亚洲 / 以色列与中东

用法:
    python scripts/collectors/nevo_co_il.py
    python scripts/collectors/nevo_co_il.py --kw 关键词 --limit 20
    python scripts/collectors/nevo_co_il.py --url <自己拼好的检索页>
    python scripts/collectors/nevo_co_il.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("nevo-co-il"))
