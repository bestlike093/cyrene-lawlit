#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
RECAP Archive · 可用
PACER 案卷的免费公共镜像
入口: https://www.courtlistener.com/recap/
分组: 00 跨国与比较法

用法:
    python scripts/collectors/courtlistener_com_2.py
    python scripts/collectors/courtlistener_com_2.py --kw 关键词 --limit 20
    python scripts/collectors/courtlistener_com_2.py --url <自己拼好的检索页>
    python scripts/collectors/courtlistener_com_2.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("courtlistener-com-2"))
