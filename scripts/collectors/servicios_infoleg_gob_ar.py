#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
InfoLEG · 反爬
国家立法与公报
入口: https://servicios.infoleg.gob.ar
分组: 04 南美洲 / 阿根廷

用法:
    python scripts/collectors/servicios_infoleg_gob_ar.py
    python scripts/collectors/servicios_infoleg_gob_ar.py --kw 关键词 --limit 20
    python scripts/collectors/servicios_infoleg_gob_ar.py --url <自己拼好的检索页>
    python scripts/collectors/servicios_infoleg_gob_ar.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("servicios-infoleg-gob-ar"))
