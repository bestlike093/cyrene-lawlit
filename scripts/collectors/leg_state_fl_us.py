#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
佛罗里达州立法 · 需代理
另有 flsenate.gov / myfloridahouse.gov
入口: https://www.leg.state.fl.us
分组: 03 北美洲 / 美国

用法:
    python scripts/collectors/leg_state_fl_us.py
    python scripts/collectors/leg_state_fl_us.py --kw 关键词 --limit 20
    python scripts/collectors/leg_state_fl_us.py --url <自己拼好的检索页>
    python scripts/collectors/leg_state_fl_us.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("leg-state-fl-us"))
