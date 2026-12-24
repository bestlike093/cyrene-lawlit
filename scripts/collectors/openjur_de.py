#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
openjur.de · 可用
免费判例库，robots 屏蔽 AI 抓取
入口: https://www.openjur.de
分组: 02 欧洲 / 德国

用法:
    python scripts/collectors/openjur_de.py
    python scripts/collectors/openjur_de.py --kw 关键词 --limit 20
    python scripts/collectors/openjur_de.py --url <自己拼好的检索页>
    python scripts/collectors/openjur_de.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("openjur-de"))
