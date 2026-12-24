#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
挪威 Lovdata · 可用
法律免费，部分判例与注释需订阅
入口: https://www.lovdata.no
分组: 02 欧洲 / 北欧

用法:
    python scripts/collectors/lovdata_no.py
    python scripts/collectors/lovdata_no.py --kw 关键词 --limit 20
    python scripts/collectors/lovdata_no.py --url <自己拼好的检索页>
    python scripts/collectors/lovdata_no.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("lovdata-no"))
