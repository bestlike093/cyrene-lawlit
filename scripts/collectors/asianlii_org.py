#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
AsianLII · 反爬
WorldLII 家族的亚洲法域子库
入口: https://www.asianlii.org
分组: 00 跨国与比较法

用法:
    python scripts/collectors/asianlii_org.py
    python scripts/collectors/asianlii_org.py --kw 关键词 --limit 20
    python scripts/collectors/asianlii_org.py --url <自己拼好的检索页>
    python scripts/collectors/asianlii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("asianlii-org"))
