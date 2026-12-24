#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
国会议案情报 · 需代理
法案、立法理由、审查报告
入口: https://likms.assembly.go.kr
分组: 01 亚洲 / 韩国

用法:
    python scripts/collectors/likms_assembly_go_kr.py
    python scripts/collectors/likms_assembly_go_kr.py --kw 关键词 --limit 20
    python scripts/collectors/likms_assembly_go_kr.py --url <自己拼好的检索页>
    python scripts/collectors/likms_assembly_go_kr.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("likms-assembly-go-kr"))
