#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
肯尼亚 Kenya Law · 可用
国家法律报告与判例
入口: https://kenyalaw.org
分组: 06 非洲 / 东非与西非

用法:
    python scripts/collectors/kenyalaw_org.py
    python scripts/collectors/kenyalaw_org.py --kw 关键词 --limit 20
    python scripts/collectors/kenyalaw_org.py --url <自己拼好的检索页>
    python scripts/collectors/kenyalaw_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("kenyalaw-org"))
