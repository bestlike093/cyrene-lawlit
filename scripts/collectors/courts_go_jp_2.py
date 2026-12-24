#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
裁判所 判例检索（详细） · 可用
多条件组合检索
入口: https://www.courts.go.jp/app/hanrei_jp/search2
分组: 01 亚洲 / 日本

用法:
    python scripts/collectors/courts_go_jp_2.py
    python scripts/collectors/courts_go_jp_2.py --kw 关键词 --limit 20
    python scripts/collectors/courts_go_jp_2.py --url <自己拼好的检索页>
    python scripts/collectors/courts_go_jp_2.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("courts-go-jp-2"))
