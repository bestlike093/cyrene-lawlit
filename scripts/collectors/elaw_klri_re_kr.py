#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
法制处英译法规 · 可用
Statutes of the Republic of Korea
入口: https://elaw.klri.re.kr/eng_service/main.do
分组: 01 亚洲 / 韩国

用法:
    python scripts/collectors/elaw_klri_re_kr.py
    python scripts/collectors/elaw_klri_re_kr.py --kw 关键词 --limit 20
    python scripts/collectors/elaw_klri_re_kr.py --url <自己拼好的检索页>
    python scripts/collectors/elaw_klri_re_kr.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("elaw-klri-re-kr"))
