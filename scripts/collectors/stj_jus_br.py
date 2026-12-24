#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
高等法院 STJ · 反爬
联邦高等法院判例
入口: https://www.stj.jus.br
分组: 04 南美洲 / 巴西

用法:
    python scripts/collectors/stj_jus_br.py
    python scripts/collectors/stj_jus_br.py --kw 关键词 --limit 20
    python scripts/collectors/stj_jus_br.py --url <自己拼好的检索页>
    python scripts/collectors/stj_jus_br.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("stj-jus-br"))
