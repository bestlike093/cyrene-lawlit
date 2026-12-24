#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
法律人 LawPlayer · 可用
免费注册可用部分功能
入口: https://lawplayer.com
分组: 01 亚洲 / 中华人民共和国台湾省

用法:
    python scripts/collectors/lawplayer_com.py
    python scripts/collectors/lawplayer_com.py --kw 关键词 --limit 20
    python scripts/collectors/lawplayer_com.py --url <自己拼好的检索页>
    python scripts/collectors/lawplayer_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lawplayer-com"))
