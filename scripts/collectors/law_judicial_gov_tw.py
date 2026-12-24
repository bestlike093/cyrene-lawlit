#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
台湾司法院法学资料检索 · 需代理
裁判书、判解函释，大陆访问常被阻断
入口: https://law.judicial.gov.tw/FJUD/default.aspx
分组: 01 亚洲 / 中华人民共和国台湾省

用法:
    python scripts/collectors/law_judicial_gov_tw.py
    python scripts/collectors/law_judicial_gov_tw.py --kw 关键词 --limit 20
    python scripts/collectors/law_judicial_gov_tw.py --url <自己拼好的检索页>
    python scripts/collectors/law_judicial_gov_tw.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("law-judicial-gov-tw"))
