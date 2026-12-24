#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
法令英译 JLT · 可用
官方英译，优于第三方译本
入口: https://www.japaneselawtranslation.go.jp
分组: 01 亚洲 / 日本

用法:
    python scripts/collectors/japaneselawtranslation_go_jp.py
    python scripts/collectors/japaneselawtranslation_go_jp.py --kw 关键词 --limit 20
    python scripts/collectors/japaneselawtranslation_go_jp.py --url <自己拼好的检索页>
    python scripts/collectors/japaneselawtranslation_go_jp.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("japaneselawtranslation-go-jp"))
