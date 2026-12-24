#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
IALS LibGuides · 反爬
伦敦大学高等法律研究院的研究指南
入口: https://www.ials.sas.ac.uk
分组: 00 跨国与比较法

用法:
    python scripts/collectors/ials_sas_ac_uk.py
    python scripts/collectors/ials_sas_ac_uk.py --kw 关键词 --limit 20
    python scripts/collectors/ials_sas_ac_uk.py --url <自己拼好的检索页>
    python scripts/collectors/ials_sas_ac_uk.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("ials-sas-ac-uk"))
