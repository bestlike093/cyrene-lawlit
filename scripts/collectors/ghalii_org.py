#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
加纳 GhaLII · 可用
加纳法律信息研究所
入口: https://ghalii.org
分组: 06 非洲 / 东非与西非

用法:
    python scripts/collectors/ghalii_org.py
    python scripts/collectors/ghalii_org.py --kw 关键词 --limit 20
    python scripts/collectors/ghalii_org.py --url <自己拼好的检索页>
    python scripts/collectors/ghalii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ghalii-org"))
