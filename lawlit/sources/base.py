from __future__ import annotations

from dataclasses import asdict, dataclass
from urllib.parse import quote, quote_plus


@dataclass(frozen=True)
class Source:
    """一个文献来源的描述（不包含任何凭据）。"""

    id: str
    name: str
    homepage: str
    login: str
    engine: str  # browser（需要 JS / 登录）| http（公开接口）
    notes: str
    search_template: str = ""
    filters: tuple[str, ...] = ()
    open_access: bool = False

    def url(self, keyword: str) -> str:
        if not self.search_template:
            return ""
        return self.search_template.format(
            kw=quote(keyword, safe=""), kwp=quote_plus(keyword)
        )

    def plan(self, keyword: str) -> dict:
        return {
            "source": self.id,
            "name": self.name,
            "keyword": keyword,
            "search_url": self.url(keyword) or None,
            "login": self.login,
            "engine": self.engine,
            "notes": self.notes,
            "filters": list(self.filters),
        }

    def to_dict(self) -> dict:
        data = asdict(self)
        data["filters"] = list(self.filters)
        return data
