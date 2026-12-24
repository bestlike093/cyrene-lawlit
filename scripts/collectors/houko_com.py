#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
法库 houko.com · 需代理
个人站，更新滞后，不可作权威引用
入口: https://www.houko.com
分组: 01 亚洲 / 日本

用法:
    python scripts/collectors/houko_com.py
    python scripts/collectors/houko_com.py --kw 关键词 --limit 20
    python scripts/collectors/houko_com.py --url <自己拼好的检索页>
    python scripts/collectors/houko_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("houko-com"))
