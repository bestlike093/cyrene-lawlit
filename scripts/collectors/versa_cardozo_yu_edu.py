#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
VERSA 英译判决 · 可用
Cardozo 法学院维护的英译库
入口: https://versa.cardozo.yu.edu
分组: 01 亚洲 / 以色列与中东

用法:
    python scripts/collectors/versa_cardozo_yu_edu.py
    python scripts/collectors/versa_cardozo_yu_edu.py --kw 关键词 --limit 20
    python scripts/collectors/versa_cardozo_yu_edu.py --url <自己拼好的检索页>
    python scripts/collectors/versa_cardozo_yu_edu.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("versa-cardozo-yu-edu"))
