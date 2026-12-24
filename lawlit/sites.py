# -*- coding: utf-8 -*-
"""13 个「可用」比较法入口的专用检索解析。

每个站有自己的 search(kw, limit) -> list[dict]，字段统一为：
    title   标题
    url     链接
    date    日期（可能为空）
    snippet 摘要（可能为空）
    meta    额外字段（案号 / ECLI / 州 / 类型 等）
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import Callable

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


class SiteError(RuntimeError):
    """站点抓取/解析失败。"""


def _request(
    url: str,
    *,
    data: dict | None = None,
    headers: dict | None = None,
    timeout: float = 40.0,
) -> str:
    h = {"User-Agent": UA, "Accept": "*/*", "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"}
    if headers:
        h.update(headers)
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode("utf-8")
        h.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=body, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
    except Exception as exc:  # noqa: BLE001
        raise SiteError(f"{type(exc).__name__}: {exc}") from exc
    return raw.decode("utf-8", errors="replace")


def _text(raw: str) -> str:
    """去标签 + 还原实体 + 压空白。"""
    import html as html_lib

    s = re.sub(r"<[^>]+>", " ", raw or "")
    s = html_lib.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def _q(s: str) -> str:
    return urllib.parse.quote_plus(s)


@dataclass
class Site:
    id: str
    name: str
    lang: str
    note: str
    search: Callable[[str, int], list[dict]]
    detail: Callable[[str], dict] | None = None
    browser: bool = False  # True = 要用本机 Chrome 渲染（lawlit.chrome）


SITES: dict[str, Site] = {}


def register(site_id: str, name: str, lang: str, note: str, *, browser: bool = False):
    def deco(fn):
        SITES[site_id] = Site(site_id, name, lang, note, fn, browser=browser)
        return fn

    return deco


# ---------------------------------------------------------------- 1 CourtListener
@register(
    "courtlistener-com",
    "CourtListener 判例",
    "en",
    "美国联邦/州判例；HTML 搜索结果",
)
def search_courtlistener(kw: str, limit: int = 10) -> list[dict]:
    url = f"https://www.courtlistener.com/?q={_q(kw)}&type=o&order_by=score+desc"
    html = _request(url)
    out: list[dict] = []
    for block in re.split(r"<article", html)[1:]:
        m = re.search(r'<a\s[^>]*href="(/opinion/[^"]+)"[^>]*>(.*?)</a>', block, re.S)
        if not m:
            continue
        href = m.group(1).split("?")[0]
        title = _text(m.group(2))
        dm = re.search(r'<time[^>]*datetime="([^"]+)"', block)
        out.append(
            {
                "title": title,
                "url": "https://www.courtlistener.com" + href,
                "date": dm.group(1) if dm else "",
                "snippet": "",
            }
        )
        if len(out) >= limit:
            break
    return out


# ------------------------------------------------- 2 Find Case Law (UK, Atom)
_ATOM = {"a": "http://www.w3.org/2005/Atom"}


@register(
    "caselaw-nationalarchives-gov-uk",
    "Find Case Law（英国判例）",
    "en",
    "英国国家档案馆判例库；Atom feed",
)
def search_findcaselaw(kw: str, limit: int = 10) -> list[dict]:
    url = (
        "https://caselaw.nationalarchives.gov.uk/atom.xml?"
        f"query={_q(kw)}&per_page={max(1, min(limit, 50))}"
    )
    xml = _request(url)
    root = ET.fromstring(xml.encode("utf-8"))
    out: list[dict] = []
    for e in root.findall("a:entry", _ATOM):
        title = (e.findtext("a:title", "", _ATOM) or "").strip()
        link_el = e.find("a:link", _ATOM)
        link = link_el.get("href", "") if link_el is not None else ""
        updated = (e.findtext("a:updated", "", _ATOM) or "")[:10]
        summary = _text(e.findtext("a:summary", "", _ATOM) or "")
        ident = ""
        for child in e:
            tag = child.tag.split("}")[-1]
            if tag == "identifier":
                ident = (child.text or "").strip()
        out.append(
            {
                "title": title,
                "url": link,
                "date": updated,
                "snippet": summary[:300],
                "meta": {"neutral": ident} if ident else {},
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 3 HUDOC (ECHR)
@register(
    "hudoc-echr-coe-int",
    "ECHR HUDOC（欧洲人权法院）",
    "en",
    "HUDOC JSON 查询接口",
)
def search_hudoc(kw: str, limit: int = 10) -> list[dict]:
    query = f'(contentsitename=ECHR) AND ("{kw}")'
    params = urllib.parse.urlencode(
        {
            "query": query,
            "select": "itemid,docname,appno,documentdate,doctype,conclusion,ecli,importance,originatingbody",
            "sort": "",
            "start": 0,
            "length": max(1, limit),
        }
    )
    url = f"https://hudoc.echr.coe.int/app/query/results?{params}"
    data = json.loads(_request(url))
    out: list[dict] = []
    for row in data.get("results", [])[:limit]:
        c = row.get("columns") or {}
        out.append(
            {
                "title": c.get("docname", ""),
                "url": f"https://hudoc.echr.coe.int/eng?i={c.get('itemid', '')}",
                "date": c.get("documentdate", ""),
                "snippet": (c.get("conclusion") or "")[:300],
                "meta": {
                    "appno": c.get("appno", ""),
                    "ecli": c.get("ecli", ""),
                    "doctype": c.get("doctype", ""),
                },
            }
        )
    return out


# ---------------------------------------------------------------- 4 EUR-Lex (SPARQL)
@register(
    "eur-lex-europa-eu",
    "EUR-Lex（欧盟法）",
    "en",
    "Cellar SPARQL；英文标题包含关键词的立法/判例文件",
)
def search_eurlex(kw: str, limit: int = 10) -> list[dict]:
    k = kw.lower().replace("\\", "\\\\").replace('"', '\\"')
    sparql = f"""PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
SELECT DISTINCT ?work ?title ?celex WHERE {{
  ?expr cdm:expression_title ?title .
  ?expr cdm:expression_belongs_to_work ?work .
  OPTIONAL {{ ?work cdm:resource_legal_id_celex ?celex }}
  FILTER(LANG(?title) = "en")
  FILTER(CONTAINS(LCASE(STR(?title)), "{k}"))
}} LIMIT {max(1, limit)}"""
    url = (
        "https://publications.europa.eu/webapi/rdf/sparql?query="
        + urllib.parse.quote(sparql)
        + "&format=application%2Fsparql-results%2Bjson"
    )
    data = json.loads(_request(url, timeout=60))
    out: list[dict] = []
    for b in data.get("results", {}).get("bindings", []):
        title = (b.get("title", {}) or {}).get("value", "")
        title = title.split("#")[0].strip()
        celex = (b.get("celex", {}) or {}).get("value", "")
        work = (b.get("work", {}) or {}).get("value", "")
        link = (
            f"https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:{celex}"
            if celex
            else work
        )
        out.append(
            {
                "title": title[:300],
                "url": link,
                "date": "",
                "snippet": "",
                "meta": {"celex": celex} if celex else {},
            }
        )
    return out


# ---------------------------------------------------------------- 5 FedLex (SPARQL)
@register(
    "fedlex-admin-ch",
    "FedLex（瑞士联邦法）",
    "de",
    "FedLex SPARQL；jolux:title 关键词",
)
def search_fedlex(kw: str, limit: int = 10) -> list[dict]:
    k = kw.lower().replace("\\", "\\\\").replace('"', '\\"')
    sparql = f"""PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT DISTINCT ?s ?t WHERE {{
  ?s jolux:title ?t .
  FILTER(CONTAINS(LCASE(STR(?t)), "{k}"))
}} LIMIT {max(1, limit)}"""
    url = (
        "https://fedlex.data.admin.ch/sparqlendpoint?query="
        + urllib.parse.quote(sparql)
        + "&format=application%2Fsparql-results%2Bjson"
    )
    data = json.loads(_request(url, timeout=60))
    out: list[dict] = []
    for b in data.get("results", {}).get("bindings", []):
        s = (b.get("s", {}) or {}).get("value", "")
        t = (b.get("t", {}) or {}).get("value", "")
        out.append({"title": t[:300], "url": s, "date": "", "snippet": ""})
    return out


# ---------------------------------------------------------------- 6 e-Gov 法令 (XML API)
_ELAWS_CACHE: dict[str, str] = {}


@register(
    "elaws-e-gov-go-jp",
    "e-Gov 法令検索（日本）",
    "ja",
    "法令API v1 /lawlists/2（法律一览）本地按法令名筛",
)
def search_elaws(kw: str, limit: int = 10) -> list[dict]:
    xml = _ELAWS_CACHE.get("lawlists2")
    if xml is None:
        xml = _request("https://elaws.e-gov.go.jp/api/1/lawlists/2", timeout=60)
        _ELAWS_CACHE["lawlists2"] = xml
    out: list[dict] = []
    for m in re.finditer(r"<LawNameListInfo>(.*?)</LawNameListInfo>", xml, re.S):
        block = m.group(1)
        law_id = _tag(block, "LawId")
        name = _tag(block, "LawName")
        law_no = _tag(block, "LawNo")
        pdate = _tag(block, "PromulgationDate")
        if kw.lower() not in name.lower():
            continue
        out.append(
            {
                "title": name,
                "url": f"https://elaws.e-gov.go.jp/document?lawid={law_id}",
                "date": pdate,
                "snippet": law_no,
                "meta": {"law_id": law_id, "law_no": law_no},
            }
        )
        if len(out) >= limit:
            break
    return out


def _tag(block: str, name: str) -> str:
    m = re.search(rf"<{name}>(.*?)</{name}>", block, re.S)
    return _text(m.group(1)) if m else ""


# ---------------------------------------------------------------- 7 eCFR (JSON)
@register(
    "ecfr-gov",
    "eCFR（美国联邦法规）",
    "en",
    "eCFR search API /api/search/v1/results",
)
def search_ecfr(kw: str, limit: int = 10) -> list[dict]:
    url = (
        "https://www.ecfr.gov/api/search/v1/results?"
        f"query={_q(kw)}&per_page={max(1, min(limit, 50))}"
    )
    data = json.loads(_request(url))
    out: list[dict] = []
    for r in data.get("results", [])[:limit]:
        h = r.get("hierarchy") or {}
        hh = r.get("hierarchy_headings") or {}
        title_no = h.get("title") or ""
        section = h.get("section") or ""
        heading = _text((r.get("headings") or {}).get("section") or "")
        part = h.get("part") or ""
        label = " / ".join(x for x in [s for s in [hh.get("title"), hh.get("part"), hh.get("section")] if s])
        link = f"https://www.ecfr.gov/current/title-{title_no}"
        if section:
            link += f"/section-{section}"
        out.append(
            {
                "title": heading or label or title_no,
                "url": link,
                "date": r.get("starts_on", ""),
                "snippet": label[:300],
                "meta": {"title": title_no, "part": part, "section": section},
            }
        )
    return out


# ---------------------------------------------------------------- 8 law.go.kr
@register(
    "law-go-kr",
    "国家法令信息中心（韩国）",
    "ko",
    "law.go.kr HTML 搜索（lsSc.do）",
)
def search_lawgokr(kw: str, limit: int = 10) -> list[dict]:
    url = (
        "https://www.law.go.kr/LSW/lsSc.do?menuId=1&subMenuId=15&tabMenuId=81"
        f"&query={urllib.parse.quote(kw)}"
    )
    html = _request(url, timeout=60)
    out: list[dict] = []
    seen: set[str] = set()
    # 每条结果是一行 <tr>：<a onclick="lawInfoPop('291259',...)" >…법</a> … <td class="1">日期</td>
    for m in re.finditer(r"lawInfoPop\('(\d+)'[^)]*\)[^>]*>(.*?)</a>(.*?)</tr>", html, re.S):
        seq, title_html, rest = m.group(1), m.group(2), m.group(3)
        title = _text(title_html)
        if not title or seq in seen:
            continue
        seen.add(seq)
        dm = re.search(r'<td class="1">(.*?)</td>', rest, re.S)
        tm = re.search(r'<td class="2"><p>(.*?)</p>', rest, re.S)
        typ = _text(tm.group(1)) if tm else ""
        out.append(
            {
                "title": title,
                "url": f"https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq={seq}",
                "date": _text(dm.group(1)) if dm else "",
                "snippet": typ,
                "meta": {"lsi_seq": seq, "type": typ},
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 9 gesetze-im-internet
@register(
    "gesetze-im-internet-de",
    "gesetze-im-internet（德国联邦法）",
    "de",
    "htsearch POST（config=Titel_bmjhome2005）",
)
def search_gesetze(kw: str, limit: int = 10) -> list[dict]:
    html = _request(
        "https://www.gesetze-im-internet.de/cgi-bin/htsearch",
        data={"config": "Titel_bmjhome2005", "words": kw, "suche": "Suchen"},
        headers={"Referer": "https://www.gesetze-im-internet.de/titelsuche.html"},
        timeout=60,
    )
    out: list[dict] = []
    seen: set[str] = set()
    for dt in re.findall(r"<dt>(.*?)</dt>", html, re.S):
        m = re.search(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', dt, re.S)
        if not m:
            continue
        href = m.group(1)
        title = _text(m.group(2))
        if not title or href in seen or "htsearch" in href:
            continue
        seen.add(href)
        out.append(
            {
                "title": title[:200],
                "url": urllib.parse.urljoin("https://www.gesetze-im-internet.de/", href),
                "date": "",
                "snippet": "",
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 10 conseil constitutionnel
@register(
    "conseil-constitutionnel-fr",
    "Conseil constitutionnel（法国宪法委员会）",
    "fr",
    "conseil-constitutionnel.fr HTML 搜索",
)
def search_conseil(kw: str, limit: int = 10) -> list[dict]:
    url = f"https://www.conseil-constitutionnel.fr/recherche?search={_q(kw)}"
    html = _request(url, timeout=60)
    out: list[dict] = []
    seen: set[str] = set()
    for m in re.finditer(
        r'<a[^>]+href="(/les-decisions/decision-n-[^"]+)"[^>]*>(.*?)</a>', html, re.S
    ):
        href = m.group(1)
        title = _text(m.group(2))
        if not title or href in seen:
            continue
        seen.add(href)
        out.append(
            {
                "title": title[:200],
                "url": "https://www.conseil-constitutionnel.fr" + href,
                "date": "",
                "snippet": "",
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 11 HKLII（Chrome）
@register(
    "hklii-hk",
    "港大 HKLII",
    "en",
    "香港法例与判例；搜索页 JS 渲染（走本机 Chrome）",
    browser=True,
)
def search_hklii(kw: str, limit: int = 10) -> list[dict]:
    from . import chrome

    html = chrome.render(
        f"https://www.hklii.hk/search?q={_q(kw)}", wait_ms=5000, timeout_ms=60000
    )
    out: list[dict] = []
    for block in re.split(r'<tr[^>]*class="resultrow[^"]*"', html)[1:]:
        block = block.split("</tr>")[0]
        hm = re.search(r'href="(/en/(?:cases|legis|other)/[^"]+)"', block)
        if not hm:
            continue
        href = hm.group(1).split("?")[0]
        kind_m = re.search(r'class="resulttype[^"]*">([^<]+)<', block)
        court_m = re.search(
            r'<p[^>]*class="resultcontent"[^>]*>([^<]*)</p>', block
        )
        title_m = re.search(
            r'<p[^>]*class="resultcontent resulttitle"[^>]*>(.*?)</p>', block, re.S
        )
        cite_m = re.search(
            r'<p[^>]*class="resultcontent darkgrey--text"[^>]*>(.*?)</p>', block, re.S
        )
        date_m = re.search(
            r'<td[^>]*class="pr-1 py-1"[^>]*>.*?<p[^>]*>(.*?)</p>', block, re.S
        )
        title = _text(title_m.group(1)) if title_m else _text(court_m.group(1) if court_m else "")
        if not title:
            continue
        out.append(
            {
                "title": title[:300],
                "url": "https://www.hklii.hk" + href,
                "date": _text(date_m.group(1)) if date_m else "",
                "snippet": _text(cite_m.group(1)) if cite_m else "",
                "meta": {
                    "type": _text(kind_m.group(1)) if kind_m else "",
                    "court": _text(court_m.group(1)) if court_m else "",
                },
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 12 CURIA（Chrome 有头）
@register(
    "curia-europa-eu",
    "CURIA / InfoCuria（欧盟法院）",
    "en",
    "InfoCuria 案件检索；SPA 需本机 Chrome 有头渲染 + 接受 cookie",
    browser=True,
)
def search_curia(kw: str, limit: int = 10) -> list[dict]:
    from . import chrome

    url = (
        "https://infocuria.curia.europa.eu/tabs/affair?"
        f"lang=EN&sort=AFF_NUM-DESC&searchTerm={_q(kw)}"
    )
    html = chrome.render(
        url,
        wait_ms=6000,
        headless=False,
        timeout_ms=90000,
        click=("#accept",),
        wait_selector=".case-item-title",
    )
    out: list[dict] = []
    for block in re.split(r'class="case-card"', html)[1:]:
        m = re.search(
            r'class="case-item case-item-title"[^>]*>(.*?)</h2>', block, re.S
        )
        if not m:
            continue
        title = _text(m.group(1))
        if not title:
            continue
        dm = re.search(r'class="case-item case-item-date"[^>]*>\s*([^<]+)', block)
        lm = re.search(r'href="(https://eur-lex\.europa\.eu/[^"]+)"', block)
        rm = re.search(r"Ranking\s*:\s*([\d.]+%)", block)
        out.append(
            {
                "title": title[:200],
                "url": lm.group(1).replace("&amp;", "&") if lm else url,
                "date": (dm.group(1).strip() if dm else ""),
                "snippet": f"Ranking {rm.group(1)}" if rm else "",
                "meta": {"case": title.split(" - ")[0]},
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 13 SSO（Chrome 有头 + WAF 热身）
@register(
    "sso-agc-gov-sg",
    "Singapore Statutes Online（新加坡法规在线）",
    "en",
    "新加坡法规；/Search/Content 接口，需本机 Chrome 有头并先过 AWS WAF 挑战",
    browser=True,
)
def search_sso(kw: str, limit: int = 10) -> list[dict]:
    from . import chrome

    phrase = kw.replace("<", "lt;").replace(">", "gt;")
    url = (
        "https://sso.agc.gov.sg/Search/Content?"
        f"Phrase={_q(phrase)}&PhraseType=AllTheseWords&In=InForce_Act_SL&Within=title"
    )
    html = chrome.render(
        url,
        warm_url="https://sso.agc.gov.sg/",
        wait_ms=5000,
        headless=False,
        timeout_ms=90000,
        wait_selector="#searchTable",
    )
    out: list[dict] = []
    for block in re.split(r'<tr[^>]*data-id="', html)[1:]:
        block = block.split("</tr>")[0]
        am = re.search(
            r'<a\b([^>]*)\bclass="[^"]*\btitle\b[^"]*"([^>]*)>(.*?)</a>', block, re.S
        )
        if not am:
            continue
        attrs = am.group(1) + am.group(2)
        hm = re.search(r'href="([^"]+)"', attrs)
        title = _text(am.group(3))
        if not hm or not title:
            continue
        href = hm.group(1).replace("sso.agc.gov.sg//", "sso.agc.gov.sg/")
        dm = re.search(r'<div class="row">(.*?)</div>', block, re.S)
        kind = "Act" if "/Act/" in href else ("SL" if "/SL/" in href else "")
        out.append(
            {
                "title": title[:200],
                "url": href,
                "date": "",
                "snippet": _text(dm.group(1)) if dm else "",
                "meta": {"type": kind},
            }
        )
        if len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------- 检索入口
def get_site(site_id: str) -> Site:
    if site_id not in SITES:
        raise KeyError(f"未注册的站点：{site_id}（可用：{', '.join(SITES)}）")
    return SITES[site_id]


def search(site_id: str, kw: str, limit: int = 10) -> list[dict]:
    site = get_site(site_id)
    return site.search(kw, limit)


def list_sites() -> list[dict]:
    return [
        {"id": s.id, "name": s.name, "lang": s.lang, "note": s.note, "browser": s.browser}
        for s in SITES.values()
    ]
