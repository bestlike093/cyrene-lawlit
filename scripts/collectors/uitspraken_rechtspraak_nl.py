#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""AUTOGEN by scripts/gen_collectors.py
荷兰判决检索 · 可用
判决全文，ECLI 标识
入口: https://uitspraken.rechtspraak.nl
分组: 02 欧洲 / 荷兰与比利时

用法:
    python scripts/collectors/uitspraken_rechtspraak_nl.py
    python scripts/collectors/uitspraken_rechtspraak_nl.py --kw 关键词 --limit 20
    python scripts/collectors/uitspraken_rechtspraak_nl.py --url <自己拼好的检索页>
    python scripts/collectors/uitspraken_rechtspraak_nl.py --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("uitspraken-rechtspraak-nl"))
