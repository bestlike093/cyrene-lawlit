#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
CommonLII · 反爬
英联邦与普通法系约 60 个司法辖区
入口: https://www.commonlii.org
分组: 00 跨国与比较法

用法:
    python scripts/collectors/commonlii_org.py
    python scripts/collectors/commonlii_org.py --kw 关键词 --limit 20
    python scripts/collectors/commonlii_org.py --url <自己拼好的检索页>
    python scripts/collectors/commonlii_org.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("commonlii-org"))
