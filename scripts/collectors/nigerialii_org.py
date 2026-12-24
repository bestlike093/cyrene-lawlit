#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
尼日利亚 NigeriaLII · 可用
判例与立法聚合
入口: https://nigerialii.org
分组: 06 非洲 / 东非与西非

用法:
    python scripts/collectors/nigerialii_org.py
    python scripts/collectors/nigerialii_org.py --kw 关键词 --limit 20
    python scripts/collectors/nigerialii_org.py --url <自己拼好的检索页>
    python scripts/collectors/nigerialii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("nigerialii-org"))
