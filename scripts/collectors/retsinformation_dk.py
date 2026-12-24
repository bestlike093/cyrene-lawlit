#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
丹麦法律公报 · 反爬
现行法与公报
入口: https://www.retsinformation.dk
分组: 02 欧洲 / 北欧

用法:
    python scripts/collectors/retsinformation_dk.py
    python scripts/collectors/retsinformation_dk.py --kw 关键词 --limit 20
    python scripts/collectors/retsinformation_dk.py --url <自己拼好的检索页>
    python scripts/collectors/retsinformation_dk.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("retsinformation-dk"))
