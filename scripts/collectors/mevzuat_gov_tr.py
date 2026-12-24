#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
土耳其 Mevzuat · 可用
土耳其立法信息系统
入口: https://www.mevzuat.gov.tr
分组: 01 亚洲 / 以色列与中东

用法:
    python scripts/collectors/mevzuat_gov_tr.py
    python scripts/collectors/mevzuat_gov_tr.py --kw 关键词 --limit 20
    python scripts/collectors/mevzuat_gov_tr.py --url <自己拼好的检索页>
    python scripts/collectors/mevzuat_gov_tr.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("mevzuat-gov-tr"))
