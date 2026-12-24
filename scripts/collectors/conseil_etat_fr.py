#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
最高行政法院 · 可用
判例检索与咨询意见
入口: https://www.conseil-etat.fr
分组: 02 欧洲 / 法国

用法:
    python scripts/collectors/conseil_etat_fr.py
    python scripts/collectors/conseil_etat_fr.py --kw 关键词 --limit 20
    python scripts/collectors/conseil_etat_fr.py --url <自己拼好的检索页>
    python scripts/collectors/conseil_etat_fr.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("conseil-etat-fr"))
