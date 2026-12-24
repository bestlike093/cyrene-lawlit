#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
SAFLII · 反爬
南部非洲法律信息研究所，判例与立法
入口: https://www.saflii.org
分组: 06 非洲 / 南非

用法:
    python scripts/collectors/saflii_org.py
    python scripts/collectors/saflii_org.py --kw 关键词 --limit 20
    python scripts/collectors/saflii_org.py --url <自己拼好的检索页>
    python scripts/collectors/saflii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("saflii-org"))
