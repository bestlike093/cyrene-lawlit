#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Find Case Law · 可用
2001 年后判决，旧子域已无法解析
入口: https://caselaw.nationalarchives.gov.uk
分组: 02 欧洲 / 英国与爱尔兰

用法:
    python scripts/collectors/caselaw_nationalarchives_gov_uk.py
    python scripts/collectors/caselaw_nationalarchives_gov_uk.py --kw 关键词 --limit 20
    python scripts/collectors/caselaw_nationalarchives_gov_uk.py --url <自己拼好的检索页>
    python scripts/collectors/caselaw_nationalarchives_gov_uk.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("caselaw-nationalarchives-gov-uk"))
