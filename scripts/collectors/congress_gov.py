#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
国会立法 · 反爬
Akamai 拦截，程序化访问需 api.congress.gov
入口: https://www.congress.gov
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/congress_gov.py
    python scripts/collectors/congress_gov.py --kw 关键词 --limit 20
    python scripts/collectors/congress_gov.py --url <自己拼好的检索页>
    python scripts/collectors/congress_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("congress-gov"))
