#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
瑞典最高法院 · 可用
少一个 a 就打不开
入口: https://www.hogstadomstolen.se
分组: 02 欧洲 / 北欧

用法:
    python scripts/collectors/hogstadomstolen_se.py
    python scripts/collectors/hogstadomstolen_se.py --kw 关键词 --limit 20
    python scripts/collectors/hogstadomstolen_se.py --url <自己拼好的检索页>
    python scripts/collectors/hogstadomstolen_se.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("hogstadomstolen-se"))
