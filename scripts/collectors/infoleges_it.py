#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
InfoLeges · 可用
商业法律库，免费部分有限
入口: https://www.infoleges.it
分组: 02 欧洲 / 意大利

用法:
    python scripts/collectors/infoleges_it.py
    python scripts/collectors/infoleges_it.py --kw 关键词 --limit 20
    python scripts/collectors/infoleges_it.py --url <自己拼好的检索页>
    python scripts/collectors/infoleges_it.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("infoleges-it"))
