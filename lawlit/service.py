"""对外统一的服务层：给 CLI 和 Cyrene 插件共用的 overview。"""

from __future__ import annotations

from . import __version__
from .config import Settings
from .ledger import Ledger
from .sources import ALL as SOURCES


def build_overview(home: str | None = None) -> dict:
    settings = Settings.load(home)
    ledger = Ledger(settings.data_dir)
    stats = ledger.stats()
    return {
        "app": "lawlit",
        "version": __version__,
        "sources": [s.to_dict() for s in SOURCES.values()],
        "stats": stats,
        "recent": ledger.records()[:30],
        "settings": settings.to_dict(),
    }
