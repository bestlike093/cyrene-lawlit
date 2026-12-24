"""文献来源注册表。"""

from __future__ import annotations

from . import cnki, heinonline, jipitec, lexis, open_access, oup, springer
from .base import Source

ALL: dict[str, Source] = {
    m.SOURCE.id: m.SOURCE
    for m in (cnki, heinonline, lexis, springer, oup, jipitec, open_access)
}


def get(source_id: str) -> Source:
    if source_id not in ALL:
        raise KeyError(f"未知来源：{source_id}；可选：{', '.join(ALL)}")
    return ALL[source_id]


def list_sources() -> list[dict]:
    return [s.to_dict() for s in ALL.values()]
