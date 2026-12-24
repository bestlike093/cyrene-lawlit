#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Justia 判例 · 反爬
50 州与联邦按法院层级组织
入口: https://law.justia.com/cases/
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/law_justia_com.py
    python scripts/collectors/law_justia_com.py --kw 关键词 --limit 20
    python scripts/collectors/law_justia_com.py --url <自己拼好的检索页>
    python scripts/collectors/law_justia_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("law-justia-com"))
