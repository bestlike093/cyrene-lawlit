#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
giurcost.org · 可用
宪法法院判例外围库
入口: https://www.giurcost.org
分组: 02 欧洲 / 意大利

用法:
    python scripts/collectors/giurcost_org.py
    python scripts/collectors/giurcost_org.py --kw 关键词 --limit 20
    python scripts/collectors/giurcost_org.py --url <自己拼好的检索页>
    python scripts/collectors/giurcost_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("giurcost-org"))
