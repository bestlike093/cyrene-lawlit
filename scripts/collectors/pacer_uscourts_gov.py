#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
PACER · 可用
$0.10/页，单文档上限 $3，季度 ≤$30 免收
入口: https://pacer.uscourts.gov
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/pacer_uscourts_gov.py
    python scripts/collectors/pacer_uscourts_gov.py --kw 关键词 --limit 20
    python scripts/collectors/pacer_uscourts_gov.py --url <自己拼好的检索页>
    python scripts/collectors/pacer_uscourts_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("pacer-uscourts-gov"))
