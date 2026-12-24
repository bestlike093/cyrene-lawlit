"""Springer Link（IIC 等期刊，机构授权）。"""

from .base import Source

SOURCE = Source(
    id="springer",
    name="Springer Link",
    homepage="https://link.springer.com/",
    login="机构 IP / 学校订阅",
    engine="browser",
    notes="IIC 等期刊；PDF 直链格式 https://link.springer.com/content/pdf/<DOI>.pdf，带 WAF 退避。",
    search_template="https://link.springer.com/search?query={kwp}",
)
