#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
EUR-Lex · 可用
条约、立法、判例、合并文本总库
入口: https://eur-lex.europa.eu
分组: 02 欧洲 / 欧盟

用法:
    python scripts/collectors/eur_lex_europa_eu.py
    python scripts/collectors/eur_lex_europa_eu.py --kw 关键词 --limit 20
    python scripts/collectors/eur_lex_europa_eu.py --url <自己拼好的检索页>
    python scripts/collectors/eur_lex_europa_eu.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("eur-lex-europa-eu"))
