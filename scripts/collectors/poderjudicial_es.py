#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
西班牙 CENDOJ 判例检索 · 可用
判决全文检索
入口: https://www.poderjudicial.es/search/
分组: 02 欧洲 / 西班牙与葡萄牙

用法:
    python scripts/collectors/poderjudicial_es.py
    python scripts/collectors/poderjudicial_es.py --kw 关键词 --limit 20
    python scripts/collectors/poderjudicial_es.py --url <自己拼好的检索页>
    python scripts/collectors/poderjudicial_es.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("poderjudicial-es"))
