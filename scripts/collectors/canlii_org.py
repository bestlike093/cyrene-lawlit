#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
CanLII · 反爬
联邦与各省判例、立法，免费
入口: https://www.canlii.org
分组: 03 北美洲 / 加拿大

用法:
    python scripts/collectors/canlii_org.py
    python scripts/collectors/canlii_org.py --kw 关键词 --limit 20
    python scripts/collectors/canlii_org.py --url <自己拼好的检索页>
    python scripts/collectors/canlii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("canlii-org"))
