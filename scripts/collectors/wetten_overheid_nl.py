#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
荷兰 Wetten · 可用
现行立法合并文本，BWB 编号
入口: https://wetten.overheid.nl
分组: 02 欧洲 / 荷兰与比利时

用法:
    python scripts/collectors/wetten_overheid_nl.py
    python scripts/collectors/wetten_overheid_nl.py --kw 关键词 --limit 20
    python scripts/collectors/wetten_overheid_nl.py --url <自己拼好的检索页>
    python scripts/collectors/wetten_overheid_nl.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("wetten-overheid-nl"))
