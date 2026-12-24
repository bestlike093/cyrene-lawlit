#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
比利时公报与立法 · 需代理
含 Justel 合并文本
入口: https://www.ejustice.just.fgov.be
分组: 02 欧洲 / 荷兰与比利时

用法:
    python scripts/collectors/ejustice_just_fgov_be.py
    python scripts/collectors/ejustice_just_fgov_be.py --kw 关键词 --limit 20
    python scripts/collectors/ejustice_just_fgov_be.py --url <自己拼好的检索页>
    python scripts/collectors/ejustice_just_fgov_be.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ejustice-just-fgov-be"))
