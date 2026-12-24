#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
众议院 立法 · 需代理
联邦法典与立法信息
入口: https://www.diputados.gob.mx
分组: 03 北美洲 / 墨西哥

用法:
    python scripts/collectors/diputados_gob_mx.py
    python scripts/collectors/diputados_gob_mx.py --kw 关键词 --limit 20
    python scripts/collectors/diputados_gob_mx.py --url <自己拼好的检索页>
    python scripts/collectors/diputados_gob_mx.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("diputados-gob-mx"))
