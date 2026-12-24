"""文献记录模型与稳定的去重键。"""
from __future__ import annotations

import hashlib
import re
import time
from dataclasses import asdict, dataclass, field


def normalize_title(title: str) -> str:
    """标题归一化：去空白、大小写、标点，只留字母数字与汉字。"""
    text = (title or "").strip().lower()
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"[^\w\u4e00-\u9fff]+", "", text)


def record_key(title: str, source: str = "") -> str:
    raw = f"{source}:{normalize_title(title)}".encode("utf-8")
    return hashlib.sha1(raw).hexdigest()[:16]


@dataclass
class Record:
    source: str
    title: str
    url: str = ""
    doi: str = ""
    year: str = ""
    venue: str = ""
    authors: list[str] = field(default_factory=list)
    file: str = ""
    status: str = "downloaded"
    key: str = ""
    added: float = 0.0

    def __post_init__(self) -> None:
        if not self.key:
            self.key = record_key(self.title, self.source)
        if not self.added:
            self.added = time.time()

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Record":
        return cls(**{k: data.get(k, v) for k, v in _DEFAULTS.items()})


_DEFAULTS = {
    "source": "",
    "title": "",
    "url": "",
    "doi": "",
    "year": "",
    "venue": "",
    "authors": [],
    "file": "",
    "status": "downloaded",
    "key": "",
    "added": 0.0,
}
