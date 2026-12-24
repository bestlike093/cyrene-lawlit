#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
LexML · 需代理
巴西法律文献统一检索门户
入口: https://www.lexml.gov.br
分组: 04 南美洲 / 巴西

用法:
    python scripts/collectors/lexml_gov_br.py
    python scripts/collectors/lexml_gov_br.py --kw 关键词 --limit 20
    python scripts/collectors/lexml_gov_br.py --url <自己拼好的检索页>
    python scripts/collectors/lexml_gov_br.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lexml-gov-br"))
