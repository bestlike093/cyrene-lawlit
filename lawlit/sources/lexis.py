"""Lexis+（Law Reviews and Journals，机构授权）。"""

from .base import Source

SOURCE = Source(
    id="lexis",
    name="Lexis+",
    homepage="https://plus.lexis.com/",
    login="机构账号（学校订阅）",
    engine="browser",
    notes="Law Reviews and Journals；支持自然语言检索，导出 TXT / PDF。",
    search_template=(
        "https://plus.lexis.com/search/?pdmfid=1530671"
        "&pdsearchterms={kwp}&pdtypeofsearch=searchboxclick"
        "&pdsrchsource=SearchForm&pdsrchtype=naturalLanguage"
    ),
)
