#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
政府出版局 · 可用
法典、公法、判例的原始 PDF 发行源
入口: https://www.govinfo.gov
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/govinfo_gov.py
    python scripts/collectors/govinfo_gov.py --kw 关键词 --limit 20
    python scripts/collectors/govinfo_gov.py --url <自己拼好的检索页>
    python scripts/collectors/govinfo_gov.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("govinfo-gov"))
