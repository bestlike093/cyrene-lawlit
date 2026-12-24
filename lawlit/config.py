"""lawlit 配置：所有路径都可以用环境变量覆盖，默认落在 ~/.lawlit。"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def default_home() -> Path:
    env = os.environ.get("LAWLIT_HOME", "").strip()
    if env:
        return Path(env).expanduser()
    return Path.home() / ".lawlit"


@dataclass(frozen=True)
class Settings:
    home: Path
    data_dir: Path
    out_dir: Path

    @classmethod
    def load(cls, home: str | os.PathLike | None = None) -> "Settings":
        base = Path(home).expanduser() if home else default_home()
        return cls(
            home=base,
            data_dir=base / "data",
            out_dir=base / "pdf",
        )

    def ensure(self) -> "Settings":
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        return self

    def to_dict(self) -> dict:
        return {
            "home": str(self.home),
            "data_dir": str(self.data_dir),
            "out_dir": str(self.out_dir),
        }
