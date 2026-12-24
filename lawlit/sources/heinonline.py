"""HeinOnline（外文法学期刊库，机构授权）。"""

from .base import Source

SOURCE = Source(
    id="heinonline",
    name="HeinOnline",
    homepage="https://heinonline.org/HOL/Welcome",
    login="机构 IP / 学校订阅（access.heinonline.com）",
    engine="browser",
    notes="外文法学期刊全文；检索走 LuceneSearch，PDF 走 PrintRequest / PDFsearchable。",
    search_template=(
        "https://heinonline.org/HOL/LuceneSearch?terms={kwp}"
        "&collection=all&searchtype=advanced&typea=text&submit=Go&all=true"
    ),
)
