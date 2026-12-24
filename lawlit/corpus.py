# -*- coding: utf-8 -*-
"""判例 / 法条「全文」抓取（整合自旧 fetch_caselaw / fetch_statutes 脚本）。

两条路线：
1. 判例全文 —— Harvard Caselaw Access Project 静态 JSON：
   https://static.case.law/{reporter}/{vol}/cases/{page:04d}-01.json
   取 casebody.head_matter + opinions，写带元数据头的纯文本。
2. 法条全文 —— 直接打开官方条文页（Cornell LII / EUR-Lex / gesetze-im-internet /
   legislation.gov.uk / WTO），去标签 + 按标记截断（去掉注释/导航尾巴）。

预设清单就是当时写死在脚本里的那批（11 个判例 + 17 条法条）。
"""
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

from .config import Settings

CASE_URL = "https://static.case.law/{reporter}/{vol}/cases/{page:04d}-01.json"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# ------------------------------------------------------------------ 判例预设
# (id, 案件名(引用), reporter, volume, first_page)
CASELAW_PRESETS: list[dict] = [
    {"id": "Nichols_v_Universal", "title": "Nichols v. Universal Pictures Corp., 45 F.2d 119 (2d Cir. 1930)", "reporter": "f2d", "volume": 45, "page": 119},
    {"id": "Warner_Bros_v_CBS", "title": "Warner Bros. Pictures v. Columbia Broadcasting System, 216 F.2d 945 (9th Cir. 1954)", "reporter": "f2d", "volume": 216, "page": 945},
    {"id": "DC_Comics_v_Towle", "title": "DC Comics v. Towle, 802 F.3d 1012 (9th Cir. 2015)", "reporter": "f3d", "volume": 802, "page": 1012},
    {"id": "Baker_v_Selden", "title": "Baker v. Selden, 101 U.S. 99 (1879)", "reporter": "us", "volume": 101, "page": 99},
    {"id": "Bleistein_v_Donaldson", "title": "Bleistein v. Donaldson Lithographing Co., 188 U.S. 239 (1903)", "reporter": "us", "volume": 188, "page": 239},
    {"id": "Feist_v_Rural_Telephone", "title": "Feist Publications v. Rural Telephone Service Co., 499 U.S. 340 (1991)", "reporter": "us", "volume": 499, "page": 340},
    {"id": "Walt_Disney_v_Air_Pirates", "title": "Walt Disney Productions v. Air Pirates, 581 F.2d 751 (9th Cir. 1978)", "reporter": "f2d", "volume": 581, "page": 751},
    {"id": "Krofft_v_McDonalds", "title": "Sid & Marty Krofft Television Productions v. McDonald's Corp., 562 F.2d 1157 (9th Cir. 1977)", "reporter": "f2d", "volume": 562, "page": 1157},
    {"id": "Computer_Associates_v_Altai", "title": "Computer Associates International v. Altai, Inc., 982 F.2d 693 (2d Cir. 1992)", "reporter": "f2d", "volume": 982, "page": 693},
    {"id": "Gaiman_v_McFarlane", "title": "Gaiman v. McFarlane, 360 F.3d 644 (7th Cir. 2004)", "reporter": "f3d", "volume": 360, "page": 644},
    {"id": "Halicki_Films_v_Sanderson", "title": "Halicki Films v. Sanderson Sales & Marketing, 547 F.3d 1213 (9th Cir. 2008)", "reporter": "f3d", "volume": 547, "page": 1213},
]

# ------------------------------------------------------------------ 法条预设
# (id, 标题, url, 截断标记)
_CORNELL_CUT = ["Historical and Revision Notes", "Editorial Notes"]

STATUTE_PRESETS: list[dict] = [
    # ---- 美国 17 U.S.C. ----
    {"id": "US_17USC_101", "title": "17 U.S.C. § 101 — Definitions", "url": "https://www.law.cornell.edu/uscode/text/17/101", "cut": _CORNELL_CUT},
    {"id": "US_17USC_102", "title": "17 U.S.C. § 102 — Subject matter of copyright", "url": "https://www.law.cornell.edu/uscode/text/17/102", "cut": _CORNELL_CUT},
    {"id": "US_17USC_106", "title": "17 U.S.C. § 106 — Exclusive rights", "url": "https://www.law.cornell.edu/uscode/text/17/106", "cut": _CORNELL_CUT},
    {"id": "US_17USC_106A", "title": "17 U.S.C. § 106A — Rights of certain authors (VARA)", "url": "https://www.law.cornell.edu/uscode/text/17/106A", "cut": _CORNELL_CUT},
    {"id": "US_17USC_512", "title": "17 U.S.C. § 512 — Limitations on liability (DMCA safe harbor)", "url": "https://www.law.cornell.edu/uscode/text/17/512", "cut": _CORNELL_CUT},
    {"id": "US_17USC_1201", "title": "17 U.S.C. § 1201 — Circumvention of copyright protection systems", "url": "https://www.law.cornell.edu/uscode/text/17/1201", "cut": _CORNELL_CUT},
    {"id": "US_17USC_1202", "title": "17 U.S.C. § 1202 — Integrity of copyright management information", "url": "https://www.law.cornell.edu/uscode/text/17/1202", "cut": _CORNELL_CUT},
    # ---- 欧盟 ----
    {"id": "EU_2001-29-EC_InfoSoc", "title": "Directive 2001/29/EC (InfoSoc Directive)", "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32001L0029", "cut": []},
    {"id": "EU_2009-24-EC_Software", "title": "Directive 2009/24/EC (Software Directive)", "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32009L0024&from=EN", "cut": []},
    {"id": "EU_2019-790_DSM", "title": "Directive (EU) 2019/790 (DSM Directive)", "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0790", "cut": []},
    {"id": "EU_2024-1689_AI_Act", "title": "Regulation (EU) 2024/1689 (AI Act)", "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689", "cut": []},
    # ---- 德国 ----
    {"id": "DE_UrhG_EN", "title": "UrhG — German Copyright Act (English translation)", "url": "https://www.gesetze-im-internet.de/englisch_urhg/englisch_urhg.html", "cut": []},
    # ---- 英国 CDPA 1988 ----
    {"id": "UK_CDPA_s1", "title": "CDPA 1988 s.1 — Copyright and copyright works", "url": "https://www.legislation.gov.uk/ukpga/1988/48/section/1", "cut": ["Back to top"]},
    {"id": "UK_CDPA_s3", "title": "CDPA 1988 s.3 — Literary, dramatic and musical works", "url": "https://www.legislation.gov.uk/ukpga/1988/48/section/3", "cut": ["Back to top"]},
    {"id": "UK_CDPA_s4", "title": "CDPA 1988 s.4 — Artistic works", "url": "https://www.legislation.gov.uk/ukpga/1988/48/section/4", "cut": ["Back to top"]},
    {"id": "UK_CDPA_s20", "title": "CDPA 1988 s.20 — Infringement by communication to the public", "url": "https://www.legislation.gov.uk/ukpga/1988/48/section/20", "cut": ["Back to top"]},
    # ---- 国际 ----
    {"id": "INT_TRIPS", "title": "TRIPS Agreement（与贸易有关的知识产权协定，2017 修订）", "url": "https://ipr.mofcom.gov.cn/zhuanti/law/conventions/wto/trips_right.html", "cut": ["Back to top"]},
]

# 旧脚本里写过"候选地址"，这里保留首选的备用地址
STATUTE_FALLBACKS: dict[str, list[str]] = {
    "EU_2001-29-EC_InfoSoc": ["https://eur-lex.europa.eu/eli/dir/2001/29/oj/eng"],
    "EU_2009-24-EC_Software": ["https://eur-lex.europa.eu/eli/dir/2009/24/oj/eng"],
    "UK_CDPA_s1": ["https://www.legislation.gov.uk/ukpga/1988/48/section/1/data.htm"],
    "UK_CDPA_s3": ["https://www.legislation.gov.uk/ukpga/1988/48/section/3/data.htm"],
    "UK_CDPA_s4": ["https://www.legislation.gov.uk/ukpga/1988/48/section/4/data.htm"],
    "INT_TRIPS": ["https://www.wto.org/english/tratop_e/trips_e/t_agm0_e.htm"],
}


# ------------------------------------------------------------------ 解析
def build_case_doc(data: dict, *, source: str | None = None) -> tuple[str, str, str]:
    """把 Caselaw Access Project 的 JSON 拼成「# 案件名 + 元数据 + 正文」。

    返回 (全文, case_name, decision_date)。
    """
    body = data.get("casebody") or {}
    parts: list[str] = []

    head = (body.get("head_matter") or "").strip()
    if head:
        parts.append(head)

    ops = body.get("opinions") or []
    for op in ops:
        if op.get("type") == "majority" or len(ops) == 1:
            parts.append((op.get("text") or "").strip())

    for op in ops:
        if op.get("type") != "majority":
            parts.append(f"[{op.get('type')} — {op.get('author') or ''}]\n{(op.get('text') or '').strip()}")

    text = "\n\n".join(p for p in parts if p)

    meta = [
        f"# {data.get('name')}",
        "",
        f"- 简称：{data.get('name_abbreviation')}",
        f"- 判决日期：{data.get('decision_date')}",
        f"- 法院：{(data.get('court') or {}).get('name')}",
        f"- 引证：{'; '.join(c.get('cite', '') for c in (data.get('citations') or []))}",
        f"- 卷页：{data.get('first_page')}-{data.get('last_page')}",
        f"- 来源：Harvard Caselaw Access Project（case.law）{('，' + source) if source else ''}",
        "",
        "---",
        "",
    ]
    return "\n".join(meta) + text, str(data.get("name_abbreviation") or ""), str(data.get("decision_date") or "")


def _fetch_raw(url: str, timeout: int = 90) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_caselaw(reporter: str, volume: int, page: int, *, timeout: int = 90) -> dict:
    """按 reporter/vol/page 从 static.case.law 抓一个判例全文。

    返回 {ok, text, name, date, url} 或 {ok: False, error, url}。
    """
    url = CASE_URL.format(reporter=reporter, vol=volume, page=int(page))
    try:
        raw = _fetch_raw(url, timeout=timeout)
        data = json.loads(raw.decode("utf-8"))
        text, name, date = build_case_doc(data)
        return {"ok": True, "text": text, "name": name, "date": date, "url": url}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}", "url": url}


# ------------------------------------------------------------------ 法条文本清洗
_ENTITIES = {
    "&nbsp;": " ", "&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"',
    "&#39;": "'", "&sect;": "§", "&mdash;": "—", "&ndash;": "–", "&rsquo;": "'",
}


def strip_html(html: str) -> str:
    """HTML → 纯文本（保留段落换行、压掉多余空行）。"""
    html = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
    html = re.sub(r"(?is)<br\s*/?>", "\n", html)
    html = re.sub(r"(?is)</(p|div|li|h[1-6]|tr|section|article)>", "\n", html)
    html = re.sub(r"(?is)<[^>]+>", " ", html)
    for k, v in _ENTITIES.items():
        html = html.replace(k, v)
    html = re.sub(r"&#(\d+);", lambda m: chr(int(m.group(1))), html)
    lines = [re.sub(r"[ \t\u00a0]+", " ", ln).strip() for ln in html.splitlines()]
    out: list[str] = []
    blank = 0
    for ln in lines:
        if not ln:
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        out.append(ln)
    return "\n".join(out).strip()


def cut_text(text: str, markers: list[str] | tuple[str, ...]) -> str:
    """截断到第一个 marker 之前（用来去掉注释、导航尾巴）。"""
    low = text.lower()
    for m in markers or []:
        i = low.find(m.lower())
        if i > 200:
            return text[:i].rstrip()
    return text


def _decode(raw: bytes) -> str:
    for enc in ("utf-8", "gb18030", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "ignore")


def fetch_statute(url: str, *, cut: list[str] | tuple[str, ...] = (), timeout: int = 60) -> dict:
    """抓一条法条页，返回 {ok, text, url, via}。

    HTTP 拿到空壳（legislation.gov.uk 对 urllib 回 202 零字节挑战）或直接失败时，
    自动用本机 Chrome 再试一次（playwright 可用时）。
    """
    text = ""
    err = ""
    try:
        html = _decode(_fetch_raw(url, timeout=timeout))
        text = strip_html(html)
        if cut:
            text = cut_text(text, cut)
        if len(text) >= 200:
            return {"ok": True, "text": text, "url": url, "via": "http"}
    except Exception as exc:  # noqa: BLE001
        err = f"{type(exc).__name__}: {exc}"

    # HTTP 空壳 / 失败 → 本机 Chrome 兜底
    try:
        from . import chrome

        html2 = chrome.render(url, wait_ms=4000, timeout_ms=max(30000, int(timeout) * 1000))
        text2 = strip_html(html2)
        if cut:
            text2 = cut_text(text2, cut)
        if len(text2) >= 200:
            return {"ok": True, "text": text2, "url": url, "via": "chrome"}
    except Exception:  # noqa: BLE001
        pass

    if len(text) >= 1:
        return {
            "ok": False,
            "error": err or f"正文过短（{len(text)} 字符，疑似挑战页）",
            "url": url,
        }
    return {"ok": False, "error": err or "正文为空（疑似挑战页）", "url": url}


# ------------------------------------------------------------------ 预设查找 / 保存
def find_caselaw_preset(key: str) -> dict | None:
    k = key.lower()
    for p in CASELAW_PRESETS:
        if p["id"].lower() == k or p["title"].lower().startswith(k):
            return p
    return None


def find_statute_preset(key: str) -> dict | None:
    k = key.lower()
    for p in STATUTE_PRESETS:
        if p["id"].lower() == k or k in p["title"].lower():
            return p
    return None


def corpus_dir(home: str | None = None) -> Path:
    d = Settings.load(home).ensure().data_dir / "corpus"
    d.mkdir(parents=True, exist_ok=True)
    return d


def safe_filename(name: str) -> str:
    keep = "".join(ch if ch.isalnum() or ch in "_-." else "_" for ch in name)
    return re.sub(r"_+", "_", keep).strip("_") or "doc"


def save_doc(kind: str, doc_id: str, text: str, *, home: str | None = None) -> Path:
    """把一篇文章存到 ~/.lawlit/data/corpus/{kind}/{doc_id}.txt。"""
    folder = corpus_dir(home) / kind
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{safe_filename(doc_id)}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def wrap_statute(title: str, url: str, text: str) -> str:
    """给法条正文加一个元数据头（与老脚本的格式一致）。"""
    head = f"# {title}\n\n- 来源：{url}\n\n---\n\n"
    return head + text
