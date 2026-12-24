#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
奥地利法律信息系统 RIS · 需代理
奥地利联邦法与判例官方库
入口: https://www.ris.bka.gv.at
分组: 02 欧洲 / 奥地利与瑞士

用法:
    python scripts/collectors/ris_bka_gv_at.py
    python scripts/collectors/ris_bka_gv_at.py --kw 关键词 --limit 20
    python scripts/collectors/ris_bka_gv_at.py --url <自己拼好的检索页>
    python scripts/collectors/ris_bka_gv_at.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ris-bka-gv-at"))
