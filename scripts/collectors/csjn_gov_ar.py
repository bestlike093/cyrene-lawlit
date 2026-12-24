#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
最高法院 · 需代理
判决与案件信息
入口: https://www.csjn.gov.ar
分组: 04 南美洲 / 阿根廷

用法:
    python scripts/collectors/csjn_gov_ar.py
    python scripts/collectors/csjn_gov_ar.py --kw 关键词 --limit 20
    python scripts/collectors/csjn_gov_ar.py --url <自己拼好的检索页>
    python scripts/collectors/csjn_gov_ar.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("csjn-gov-ar"))
