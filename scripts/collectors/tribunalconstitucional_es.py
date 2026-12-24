#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
西班牙宪法法院 · 需代理
判决、裁定与合宪性审查
入口: https://www.tribunalconstitucional.es
分组: 02 欧洲 / 西班牙与葡萄牙

用法:
    python scripts/collectors/tribunalconstitucional_es.py
    python scripts/collectors/tribunalconstitucional_es.py --kw 关键词 --limit 20
    python scripts/collectors/tribunalconstitucional_es.py --url <自己拼好的检索页>
    python scripts/collectors/tribunalconstitucional_es.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("tribunalconstitucional-es"))
