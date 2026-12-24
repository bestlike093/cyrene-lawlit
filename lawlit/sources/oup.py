"""Oxford Academic（GRUR International / JIPLP / IJLIT，机构授权）。"""

from .base import Source

SOURCE = Source(
    id="oup",
    name="Oxford Academic (OUP)",
    homepage="https://academic.oup.com/",
    login="机构 IP / 学校订阅",
    engine="browser",
    notes="GRUR International / JIPLP / IJLIT；文章页的 PDF 链接带 silverchair token，需在同一会话内取。",
)
