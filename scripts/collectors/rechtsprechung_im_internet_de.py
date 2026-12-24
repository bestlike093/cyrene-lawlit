#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
各联邦法院判例平台 · 可用
BGH/BVerwG/BAG/BSG/BFG 统一发布
入口: https://www.rechtsprechung-im-internet.de
分组: 02 欧洲 / 德国

用法:
    python scripts/collectors/rechtsprechung_im_internet_de.py
    python scripts/collectors/rechtsprechung_im_internet_de.py --kw 关键词 --limit 20
    python scripts/collectors/rechtsprechung_im_internet_de.py --url <自己拼好的检索页>
    python scripts/collectors/rechtsprechung_im_internet_de.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("rechtsprechung-im-internet-de"))
