# 站点专用检索解析（第一批 10 个）

从 200 个「可用」入口里挑出最常用的 10 个，写成结构化检索（不是通用抽链接）。

```bash
lawlit sites                                   # 列出支持的站点
lawlit search courtlistener-com "copyright" --limit 5
lawlit search elaws-e-gov-go-jp 著作権 --limit 5
lawlit search law-go-kr 저작권 --limit 5
lawlit search hudoc-echr-coe-int "data protection" --limit 5 --json
```

返回统一结构：`title`（标题）、`url`（链接）、`date`（日期）、`snippet`（摘要）、`meta`（案号 / ECLI / CELEX 等）。

## 10 个站

| # | site id | 站点 | 用的接口 | 关键词语言 |
| --- | --- | --- | --- | --- |
| 1 | `courtlistener-com` | CourtListener 判例 | HTML 搜索 `/?q=…&type=o` | 英文 |
| 2 | `caselaw-nationalarchives-gov-uk` | Find Case Law（英国） | Atom `atom.xml?query=…` | 英文 |
| 3 | `hudoc-echr-coe-int` | ECHR HUDOC | JSON `app/query/results` | 英文 |
| 4 | `eur-lex-europa-eu` | EUR-Lex | Cellar SPARQL（cdm:expression_title） | 英文 |
| 5 | `fedlex-admin-ch` | FedLex（瑞士） | SPARQL（jolux:title） | 德文/法文 |
| 6 | `elaws-e-gov-go-jp` | e-Gov 法令（日本） | 法令 API v1 `/api/1/lawlists/2` + 本地筛名 | 日文 |
| 7 | `ecfr-gov` | eCFR（美国联邦法规） | JSON `/api/search/v1/results` | 英文 |
| 8 | `law-go-kr` | 国家法令信息中心（韩国） | HTML `lsSc.do?query=…`（lawInfoPop 序号） | 韩文 |
| 9 | `gesetze-im-internet-de` | gesetze-im-internet（德国） | htsearch POST（`config=Titel_bmjhome2005`） | 德文 |
| 10 | `conseil-constitutionnel-fr` | 法国宪法委员会 | HTML `/recherche?search=…`（`/les-decisions/decision-n-…`） | 法文/英文 |

## 几个实现上的事实

- **CourtListener** 的 REST API 要 token（匿名 403/401），所以走 HTML 搜索结果页
  （`<article>` → `/opinion/<id>/...` 链接 + `<time datetime>`）。
- **Find Case Law** 的 `atom.xml` 一行参数 `per_page` 最多 50。
- **HUDOC** 的查询串是 `(contentsitename=ECHR) AND ("kw")`，返回 `results[].columns`。
- **EUR-Lex** 用 `publications.europa.eu/webapi/rdf/sparql`；限定 `LANG(?title)="en"`，
  有 CELEX 号时拼 `eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:{celex}`。
- **FedLex** 的谓词前缀是 `jolux:`（`http://data.legilux.public.lu/resource/ontology/jolux#`），
  不是 fedlex vocabulary 的 `ontology#title`。
- **e-Gov** 的 `/api/1/keyword` 已 404，只剩 `/api/1/lawlists/{1..}`（1=憲法、2=法律），
  所以拉一次「法律」全量（约 156 KB）本地筛 `LawName` —— 结果缓存在进程内。
- **eCFR** 结果里有 `hierarchy` / `hierarchy_headings`，用 `title-{N}/section-{X}` 拼当前版本链接。
- **law.go.kr** 的搜索结果链接是 `javascript:void(0)` + `lawInfoPop('<lsiSeq>', …)`，只能用序号拼
  `lsInfoP.do?lsiSeq=…`。
- **gesetze-im-internet** 的 Titelsuche 是 POST `/cgi-bin/htsearch`，必须带
  `config=Titel_bmjhome2005`（别的 config 会报 ht://Dig error）；结果在 `<dt><a href=…>` 里。
- **Conseil constitutionnel** 的结果链接是 `/les-decisions/decision-n-…`，锚文字带「Contenu associé」前缀（原样保留）。

## 还没做的 3 个（候选）

这几个是纯 JS 前端（Angular / SPA），纯 HTTP 拿到的 HTML 里没有结果：

- `sso-agc-gov-sg`（Singapore Statutes Online）—— 搜索表单是 JS 提交
- `curia-europa-eu`（CURIA）—— Angular 壳
- `hklii-hk`（HKLII）—— SPA

另外尝试过但翻车的：`bailii-org` / `juricaf-org`（Anubis 反爬）、`openjur-de`（403）、
`wetten-overheid-nl`（等待页）、`boe-es`（API 只支持列表，不支持关键词）、
`data-rechtspraak-nl`（`zoekterm` 不生效，返回全量）。

本机有 playwright，可走无头浏览器再攻；也可以换其他「可用」站。
