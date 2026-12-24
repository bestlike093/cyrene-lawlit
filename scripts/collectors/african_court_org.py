#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
非洲人权法院 · 可用
人权判例与咨询意见
入口: https://www.african-court.org
分组: 06 非洲 / 非洲联盟

用法:
    python scripts/collectors/african_court_org.py
    python scripts/collectors/african_court_org.py --kw 关键词 --limit 20
    python scripts/collectors/african_court_org.py --url <自己拼好的检索页>
    python scripts/collectors/african_court_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("african-court-org"))
