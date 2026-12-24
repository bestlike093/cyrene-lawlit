#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
挪威法院 · 需代理
判决发布与诉讼指南
入口: https://www.domstol.no
分组: 02 欧洲 / 北欧

用法:
    python scripts/collectors/domstol_no.py
    python scripts/collectors/domstol_no.py --kw 关键词 --limit 20
    python scripts/collectors/domstol_no.py --url <自己拼好的检索页>
    python scripts/collectors/domstol_no.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("domstol-no"))
