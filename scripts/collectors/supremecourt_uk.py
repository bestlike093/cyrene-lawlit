#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
英国最高法院 · 可用
判决、排期、庭审直播
入口: https://www.supremecourt.uk
分组: 02 欧洲 / 英国与爱尔兰

用法:
    python scripts/collectors/supremecourt_uk.py
    python scripts/collectors/supremecourt_uk.py --kw 关键词 --limit 20
    python scripts/collectors/supremecourt_uk.py --url <自己拼好的检索页>
    python scripts/collectors/supremecourt_uk.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("supremecourt-uk"))
