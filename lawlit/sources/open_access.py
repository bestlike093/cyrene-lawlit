"""开放获取源：判例、立法、免费 PDF。"""

from .base import Source

SOURCE = Source(
    id="open-access",
    name="开放获取源（判例 / 立法）",
    homepage="https://www.courtlistener.com/",
    login="无需登录",
    engine="http",
    notes="CourtListener（判例全文）、Harvard Caselaw Access Project（static.case.law）、"
    "legislation.gov.uk、EUR-Lex、WIPO/WTO 立法文本。",
    open_access=True,
)
