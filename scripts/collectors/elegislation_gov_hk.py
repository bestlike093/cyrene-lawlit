#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
香港电子法例 · 可用
具法律地位的核证文本，律政司维护
入口: https://www.elegislation.gov.hk
分组: 01 亚洲 / 中华人民共和国香港特别行政区

用法:
    python scripts/collectors/elegislation_gov_hk.py
    python scripts/collectors/elegislation_gov_hk.py --kw 关键词 --limit 20
    python scripts/collectors/elegislation_gov_hk.py --url <自己拼好的检索页>
    python scripts/collectors/elegislation_gov_hk.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("elegislation-gov-hk"))
