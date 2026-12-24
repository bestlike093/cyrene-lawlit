#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
WorldLII · 反爬
全球法律信息研究所联盟，跨几十个法域检索判例与法条
入口: https://www.worldlii.org
分组: 00 跨国与比较法

用法:
    python scripts/collectors/worldlii_org.py
    python scripts/collectors/worldlii_org.py --kw 关键词 --limit 20
    python scripts/collectors/worldlii_org.py --url <自己拼好的检索页>
    python scripts/collectors/worldlii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("worldlii-org"))
