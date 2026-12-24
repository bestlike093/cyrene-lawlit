# -*- coding: utf-8 -*-
"""给 200 个比较法入口各生成一个采集脚本 → scripts/collectors/<name>.py。"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lawlit import registry  # noqa: E402

OUT_DIR = ROOT / "scripts" / "collectors"

TEMPLATE = '''#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""{name} · {status_label}
{note}
入口: {url}
分组: {group} {group_name}{region_part}

用法:
    python scripts/collectors/{filename}
    python scripts/collectors/{filename} --kw 关键词 --limit 20
    python scripts/collectors/{filename} --url <自己拼好的检索页>
    python scripts/collectors/{filename} --json --no-save
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lawlit.collect import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli("{sid}"))
'''


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # 清掉旧的自动生成脚本（只删带 AUTOGEN 标记头部的文件）
    for old in OUT_DIR.glob("*.py"):
        if "AUTOGEN by scripts/gen_collectors.py" in old.read_text(encoding="utf-8", errors="ignore"):
            old.unlink()

    rows = registry.all_sources()
    names: dict[str, int] = {}
    lines = [
        "# 比较法入口采集脚本（200 个）",
        "",
        "每个入口一个薄脚本，全部调用同一个引擎 `lawlit.collect.run_cli()`。",
        "由 `scripts/gen_collectors.py` 生成，别手改；改引擎去 `lawlit/collect.py` / `lawlit/fetcher.py`。",
        "",
        "| 脚本 | 名称 | 状态 | 入口 |",
        "| --- | --- | --- | --- |",
    ]

    for row in rows:
        sid = row["id"]
        fname = sid.replace("-", "_") + ".py"
        names[fname] = names.get(fname, 0) + 1
        body = TEMPLATE.format(
            name=row["name"],
            status_label=row.get("status_label", ""),
            note=row.get("note", ""),
            url=row["url"],
            group=row["group"],
            group_name=row.get("group_name", ""),
            region_part=f" / {row['region']}" if row.get("region") else "",
            filename=fname,
            sid=sid,
        )
        body = body.replace('"""', '"""', 1)
        # 在 docstring 第一行后加 AUTOGEN 标记
        body = body.replace(
            '"""' + row["name"],
            '"""AUTOGEN by scripts/gen_collectors.py\n' + row["name"],
            1,
        )
        (OUT_DIR / fname).write_text(body, encoding="utf-8")
        lines.append(
            f"| `{fname}` | {row['name']} | {row.get('status_label', '')} | {row['url']} |"
        )

    dup = {k: v for k, v in names.items() if v > 1}
    (OUT_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("generated:", len(rows), "files in", OUT_DIR)
    if dup:
        print("WARNING duplicate filenames:", dup)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
