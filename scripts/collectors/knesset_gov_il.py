#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
以色列议会 · 需代理
基本法与立法信息
入口: https://www.knesset.gov.il
分组: 01 亚洲 / 以色列与中东

用法:
    python scripts/collectors/knesset_gov_il.py
    python scripts/collectors/knesset_gov_il.py --kw 关键词 --limit 20
    python scripts/collectors/knesset_gov_il.py --url <自己拼好的检索页>
    python scripts/collectors/knesset_gov_il.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("knesset-gov-il"))
