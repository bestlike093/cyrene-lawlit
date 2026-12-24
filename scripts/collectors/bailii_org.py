#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
BAILII · 可用
英国、爱尔兰、欧洲法院判例与法条
入口: https://www.bailii.org
分组: 02 欧洲 / 英国与爱尔兰

用法:
    python scripts/collectors/bailii_org.py
    python scripts/collectors/bailii_org.py --kw 关键词 --limit 20
    python scripts/collectors/bailii_org.py --url <自己拼好的检索页>
    python scripts/collectors/bailii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("bailii-org"))
