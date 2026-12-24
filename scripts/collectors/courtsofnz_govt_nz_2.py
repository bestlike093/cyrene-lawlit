#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
最高法院 · 可用
疑已并入法院统一站
入口: https://www.courtsofnz.govt.nz/
分组: 05 大洋洲 / 新西兰

用法:
    python scripts/collectors/courtsofnz_govt_nz_2.py
    python scripts/collectors/courtsofnz_govt_nz_2.py --kw 关键词 --limit 20
    python scripts/collectors/courtsofnz_govt_nz_2.py --url <自己拼好的检索页>
    python scripts/collectors/courtsofnz_govt_nz_2.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("courtsofnz-govt-nz-2"))
