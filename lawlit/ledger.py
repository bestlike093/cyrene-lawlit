"""JSONL 台账：done / failed / paid / planned，自带按 key 去重。"""
from __future__ import annotations

import json
import time
from pathlib import Path

from .models import Record

FILES = {
    "downloaded": "done.jsonl",
    "failed": "failed.jsonl",
    "paid": "paid.jsonl",
    "planned": "plan.jsonl",
}


class Ledger:
    def __init__(self, data_dir: str | Path) -> None:
        self.dir = Path(data_dir)
        self.dir.mkdir(parents=True, exist_ok=True)

    def path(self, status: str) -> Path:
        return self.dir / FILES.get(status, "done.jsonl")

    def _read(self, status: str) -> list[dict]:
        fp = self.path(status)
        if not fp.is_file():
            return []
        rows: list[dict] = []
        for line in fp.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        return rows

    def seen(self) -> set[str]:
        """所有状态里出现过的 key。"""
        keys: set[str] = set()
        for status in FILES:
            for row in self._read(status):
                if row.get("key"):
                    keys.add(row["key"])
        return keys

    def append(self, record: Record) -> bool:
        """写一条记录；key 已存在时跳过，返回是否写入。"""
        if record.key in self.seen():
            return False
        fp = self.path(record.status)
        with fp.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")
        return True

    def records(self) -> list[dict]:
        rows: list[dict] = []
        for status in FILES:
            rows.extend(self._read(status))
        rows.sort(key=lambda r: r.get("added") or 0, reverse=True)
        return rows

    def stats(self) -> dict:
        counts = {status: len(self._read(status)) for status in FILES}
        counts["total"] = sum(counts.values())
        by_source: dict[str, int] = {}
        for row in self.records():
            src = row.get("source") or "unknown"
            by_source[src] = by_source.get(src, 0) + 1
        return {
            "counts": counts,
            "by_source": by_source,
            "updated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "data_dir": str(self.dir),
        }
