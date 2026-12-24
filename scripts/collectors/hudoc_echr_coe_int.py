#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
ECHR HUDOC · 可用
欧洲人权法院判例全文，带过滤器
入口: https://hudoc.echr.coe.int
分组: 00 跨国与比较法

用法:
    python scripts/collectors/hudoc_echr_coe_int.py
    python scripts/collectors/hudoc_echr_coe_int.py --kw 关键词 --limit 20
    python scripts/collectors/hudoc_echr_coe_int.py --url <自己拼好的检索页>
    python scripts/collectors/hudoc_echr_coe_int.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("hudoc-echr-coe-int"))
