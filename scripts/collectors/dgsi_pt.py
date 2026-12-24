#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
葡萄牙 DGSI · 需代理
最高法院与上诉法院判决全文
入口: https://www.dgsi.pt
分组: 02 欧洲 / 西班牙与葡萄牙

用法:
    python scripts/collectors/dgsi_pt.py
    python scripts/collectors/dgsi_pt.py --kw 关键词 --limit 20
    python scripts/collectors/dgsi_pt.py --url <自己拼好的检索页>
    python scripts/collectors/dgsi_pt.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("dgsi-pt"))
