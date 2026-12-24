#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
不列颠哥伦比亚法 · 可用
BC 省法规
入口: https://www.bclaws.gov.bc.ca
分组: 03 北美洲 / 加拿大

用法:
    python scripts/collectors/bclaws_gov_bc_ca.py
    python scripts/collectors/bclaws_gov_bc_ca.py --kw 关键词 --limit 20
    python scripts/collectors/bclaws_gov_bc_ca.py --url <自己拼好的检索页>
    python scripts/collectors/bclaws_gov_bc_ca.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("bclaws-gov-bc-ca"))
