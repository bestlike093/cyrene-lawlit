#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Google Scholar 判例 · 需代理
中国大陆不可直连
入口: https://scholar.google.com/scholar?as_sdt=4
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/scholar_google_com.py
    python scripts/collectors/scholar_google_com.py --kw 关键词 --limit 20
    python scripts/collectors/scholar_google_com.py --url <自己拼好的检索页>
    python scripts/collectors/scholar_google_com.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("scholar-google-com"))
