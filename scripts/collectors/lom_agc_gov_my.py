#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Laws of Malaysia · 可用
总检察署官方汇编
入口: https://lom.agc.gov.my
分组: 01 亚洲 / 马来西亚

用法:
    python scripts/collectors/lom_agc_gov_my.py
    python scripts/collectors/lom_agc_gov_my.py --kw 关键词 --limit 20
    python scripts/collectors/lom_agc_gov_my.py --url <自己拼好的检索页>
    python scripts/collectors/lom_agc_gov_my.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lom-agc-gov-my"))
