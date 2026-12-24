# 站点专用检索解析（13 个）

从 200 个「可用」入口里挑出最常用的站，写成结构化检索（不是通用抽链接）。

```bash
lawlit sites                                   # 列出支持的站点
lawlit search courtlistener-com "copyright" --limit 5
lawlit search elaws-e-gov-go-jp 著作権 --limit 5
lawlit search law-go-kr 저작권 --limit 5
lawlit search hudoc-echr-coe-int "data protection" --limit 5 --json
lawlit search hklii-hk copyright --limit 5      # 走本机 Chrome
lawlit search sso-agc-gov-sg copyright --limit 5   # 有头 Chrome + 先过 AWS WAF
```

返回统一结构：`title`（标题）、`url`（链接）、`date`（日期）、`snippet`（摘要）、`meta`（案号 / ECLI / CELEX 等）。

## 13 个站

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
| 11 | `hklii-hk` | 港大 HKLII | 搜索页 JS 渲染 → **本机 Chrome**（headless）；`tr.resultrow` | 英文 |
| 12 | `curia-europa-eu` | CURIA / InfoCuria | `infocuria.curia.europa.eu/tabs/affair?...&searchTerm=…` → **本机 Chrome 有头** + 点 `#accept` cookie | 英文 |
| 13 | `sso-agc-gov-sg` | Singapore Statutes Online | `sso.agc.gov.sg/Search/Content?Phrase=…&PhraseType=AllTheseWords&In=InForce_Act_SL&Within=title` → **本机 Chrome 有头** + 先开首页过 AWS WAF | 英文 |

## 走 Chrome 的三站（`Site.browser = True`）

`lawlit/chrome.py` 用 playwright 的 `channel="chrome"` 起本机 Chrome：

- `chrome.render(url, wait_ms=, headless=, click=, wait_selector=, warm_url=)` → 渲染后的 HTML
- `chrome.render_text(...)` → `document.body.innerText`
- `warm_url`：先打开这个页面「暖一下」（过 WAF 挑战、拿 cookie），再跳去 `url`

三站的具体做法：

- **HKLII**：直接 `hklii.hk/search?q=…`，headless 即可；等 5s，解析 `tr.resultrow`
  （`.resulttype` 类型、`.resultcontent` 法院、`.resultcontent.resulttitle` 案名、
  `.resultcontent.darkgrey--text` 引证、最后一格日期）。
- **CURIA**：`infocuria.curia.europa.eu/tabs/affair?lang=EN&sort=AFF_NUM-DESC&searchTerm=<kw>`；
  必须 **有头**（headless 会掉到 "The site is temporarily unavailable"），并且要先点
  cookie 弹窗 `#accept`，再等 `.case-item-title` 出来。每条结果是一张 `case-card`：
  `h2.case-item-title` = `C-1116/26 - 网络研究公司…`，`case-item-date` = 日期，
  块里有 EUR-Lex 的 `CELEX:` 链接与 `Ranking 91%`。
- **SSO（Singapore Statutes Online）**：真正的搜索地址是
  `/Search/Content?Phrase=<kw>&PhraseType=AllTheseWords&In=InForce_Act_SL&Within=title`
  （这一串是 `/bundles/Search` 里 `SearchVM.submitForm()` 拼出来的，`Phrase` 里的 `<` `>` 会先换成 `lt;` `gt;`）。
  - site 前面有 **AWS WAF**（`…edge.sdk.awswaf.com/…/challenge.js`）：新开页面直接跳到
    `/Search/Content` 会拿到 HTTP 202 的挑战页；要先 `warm_url="https://sso.agc.gov.sg/"` 把
    `aws-waf-token` cookie 拿到再跳；
  - 必须 **有头** Chrome（headless 被 CloudFront 403 挡）；
  - 结果在 `table#searchTable` 的 `<tr data-id=…>` 里：`<a class="… title">Copyright Act 2021</a>`，
    下面 `<div class="row">Current version as at 25 Dec 2026</div>`；
    链接形如 `https://sso.agc.gov.sg//Act/CA2021`（双斜杠要修成单斜杠）。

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

## SSO 这一段是怎么啃下来的

`sso-agc-gov-sg` 原来卡在三处，现在都通了：

1. **搜索框没有 name**：首页/高级搜索的输入框是 Knockout 的 `data-bind="value: form.Phrase"`，
   表单 `action="/Search"` 提交后只会得到 `/Search?`（空查询）。真正的跳转在
   `/bundles/Search`→`utility` 里的 `SearchVM.submitForm()`：
   `Search/Content?` + `$.param({Phrase, PhraseType:"AllTheseWords", In:"InForce_Act_SL", Within:"title"})`。
2. **AWS WAF**：网址前有 `awswaf` 的 challenge（`challenge.js` / `mp_verify` / `inputs`）。
   直接开 `/Search/Content?...` 是 HTTP 202 的挑战页；**先开一次首页**（`warm_url`）把
   `aws-waf-token` cookie 拿到，再跳就 200 了。
3. **CloudFront 对 headless 403**：必须 `headless=False`。
   （同一 IP 短时间请求太多会拿到 467，歇一歇/换代理即可。）

另外尝试过但翻车的：`bailii-org` / `juricaf-org`（Anubis 反爬）、`openjur-de`（403）、
`wetten-overheid-nl`（等待页）、`boe-es`（API 只支持列表，不支持关键词）、
`data-rechtspraak-nl`（`zoekterm` 不生效，返回全量）。
