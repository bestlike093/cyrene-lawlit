#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
e-Judgment · 可用
上诉庭与高庭判词下载
入口: https://ejudgment.kehakiman.gov.my
分组: 01 亚洲 / 马来西亚

用法:
    python scripts/collectors/ejudgment_kehakiman_gov_my.py
    python scripts/collectors/ejudgment_kehakiman_gov_my.py --kw 关键词 --limit 20
    python scripts/collectors/ejudgment_kehakiman_gov_my.py --url <自己拼好的检索页>
    python scripts/collectors/ejudgment_kehakiman_gov_my.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ejudgment-kehakiman-gov-my"))
