#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
法令英文版 · 可用
提供 PDF / DOCX 下载
入口: https://www.law.go.kr/LSW/eng/engMain.do
分组: 01 亚洲 / 韩国

用法:
    python scripts/collectors/law_go_kr_2.py
    python scripts/collectors/law_go_kr_2.py --kw 关键词 --limit 20
    python scripts/collectors/law_go_kr_2.py --url <自己拼好的检索页>
    python scripts/collectors/law_go_kr_2.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("law-go-kr-2"))
