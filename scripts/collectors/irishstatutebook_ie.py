#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
爱尔兰法令书 · 需代理
1922 年以来的爱尔兰立法
入口: https://www.irishstatutebook.ie
分组: 02 欧洲 / 英国与爱尔兰

用法:
    python scripts/collectors/irishstatutebook_ie.py
    python scripts/collectors/irishstatutebook_ie.py --kw 关键词 --limit 20
    python scripts/collectors/irishstatutebook_ie.py --url <自己拼好的检索页>
    python scripts/collectors/irishstatutebook_ie.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("irishstatutebook-ie"))
