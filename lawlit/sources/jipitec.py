"""JIPITEC（开放式期刊，无需登录）。"""

from .base import Source

SOURCE = Source(
    id="jipitec",
    name="JIPITEC",
    homepage="https://www.jipitec.eu/",
    login="无需登录（开放获取）",
    engine="http",
    notes="卷期页 → 文章页 → galley → PDF；可完全公开访问。",
    open_access=True,
)
