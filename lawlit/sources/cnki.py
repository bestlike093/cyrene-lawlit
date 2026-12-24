"""中国知网 CNKI（期刊 + 学位论文，校园网 / 机构授权）。"""

from .base import Source

SOURCE = Source(
    id="cnki",
    name="中国知网 CNKI",
    homepage="https://kns.cnki.net/kns8s/",
    login="校园网 / 机构 IP（页面出现机构名即视为已授权）",
    engine="browser",
    notes="学术期刊 + 学位论文；来源类别可选 北大核心 / CSSCI / CSCD / SCI / EI。",
    search_template="https://kns.cnki.net/kns8s/defaultresult/index?korder=SU&kw={kw}",
    filters=("北大核心", "CSSCI", "CSCD", "SCI", "EI"),
)
