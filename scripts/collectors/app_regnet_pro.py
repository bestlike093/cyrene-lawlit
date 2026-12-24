#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
Regnet（原 Global-Regulation） · 可用
多国立法英译，原站已并入 Regnet
入口: https://app.regnet.pro
分组: 00 跨国与比较法

用法:
    python scripts/collectors/app_regnet_pro.py
    python scripts/collectors/app_regnet_pro.py --kw 关键词 --limit 20
    python scripts/collectors/app_regnet_pro.py --url <自己拼好的检索页>
    python scripts/collectors/app_regnet_pro.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("app-regnet-pro"))
