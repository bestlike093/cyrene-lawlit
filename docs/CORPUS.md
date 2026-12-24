# 判例 / 法条全文（旧脚本整合）

这一块把之前在 `cnki/` 下写的「判例全文 + 法条全文」抓取脚本收进了 lawlit：
`fetch_caselaw.py`、`fetch_caselaw_batch.py`、`fetch_statutes.py`、
`fetch_statutes_retry.py`、`fetch_statutes_chrome.py`、`fetch_cl_opinions.py`。

## 命令

```bash
lawlit corpus list                                 # 11 判例 + 17 法条 的预设清单
lawlit corpus case Baker_v_Selden                  # 抓判例全文（预设 id）
lawlit corpus case us/101/99                       # 或自己给 reporter/volume/page
lawlit corpus statute US_17USC_102                 # 抓法条全文（预设 id）
lawlit corpus statute https://www.law.cornell.edu/uscode/text/17/102   # 或直接给 URL
```

输出写到 `~/.lawlit/data/corpus/cases/<id>.txt` 与 `.../statutes/<id>.txt`
（可用 `--home` 指定别处）。

## 判例预设（11 个）

来源是 **Harvard Caselaw Access Project** 的静态 JSON 接口：

```
https://static.case.law/{reporter}/{vol}/cases/{page:04d}-01.json
```

| 预设 id | 案件 | reporter / vol / page |
| --- | --- | --- |
| Nichols_v_Universal | Nichols v. Universal Pictures Corp. | f2d / 45 / 119 |
| Warner_Bros_v_CBS | Warner Bros. Pictures v. CBS | f2d / 216 / 945 |
| DC_Comics_v_Towle | DC Comics v. Towle | f3d / 802 / 1012 |
| Baker_v_Selden | Baker v. Selden | us / 101 / 99 |
| Bleistein_v_Donaldson | Bleistein v. Donaldson Lithographing Co. | us / 188 / 239 |
| Feist_v_Rural_Telephone | Feist Publications v. Rural Telephone Service Co. | us / 499 / 340 |
| Walt_Disney_v_Air_Pirates | Walt Disney Productions v. Air Pirates | f2d / 581 / 751 |
| Krofft_v_McDonalds | Sid & Marty Krofft Television Productions v. McDonald's Corp. | f2d / 562 / 1157 |
| Computer_Associates_v_Altai | Computer Associates v. Altai | f2d / 982 / 693 |
| Gaiman_v_McFarlane | Gaiman v. McFarlane | f3d / 360 / 644 |
| Halicki_Films_v_Sanderson | Halicki Films v. Sanderson Sales & Marketing | f3d / 547 / 1213 |

返回的文本是「`# 案件名` + 元数据（简称/日期/法院/引证/卷页/来源）+ 正文」：

- `casebody.head_matter`
- `casebody.opinions` 里 `type == majority` 的正文（只有一个 opinion 时直接全部要）
- 非 majority 的另外追加，带 `[dissenting — 作者]` 这样的前缀

## 法条预设（17 条）

| 预设 id | 条文 | 站点 |
| --- | --- | --- |
| US_17USC_101 / _102 / _106 / _106A / _512 / _1201 / _1202 | 17 U.S.C. 7 条 | law.cornell.edu |
| EU_2001-29-EC_InfoSoc | Directive 2001/29/EC | EUR-Lex CELEX:32001L0029 |
| EU_2009-24-EC_Software | Directive 2009/24/EC | CELEX:32009L0024 |
| EU_2019-790_DSM | Directive (EU) 2019/790 | CELEX:32019L0790 |
| EU_2024-1689_AI_Act | Regulation (EU) 2024/1689 (AI Act) | CELEX:32024R1689 |
| DE_UrhG_EN | 德国 UrhG 英译 | gesetze-im-internet.de |
| UK_CDPA_s1 / _s3 / _s4 / _s20 | CDPA 1988 四节 | legislation.gov.uk |
| INT_TRIPS | TRIPS Agreement | wto.org |

处理方式：`strip_html()`（去脚本/样式 → 块级换行 → 去标签 → 还实体 → 压空行）
+ `cut_text()` 按各条预设的标记截断（US 的 `Historical and Revision Notes / Editorial Notes`、
UK 的 `Back to top`）。部分站点有一个备选 URL（`STATUTE_FALLBACKS`），失败会自动再试。

## 已知短板

- 美国 17 U.S.C. 走 Cornell LII 页面，`strip_html()` 出来的文本还夹着页面导航（跟老脚本一样）。
  要拿干净正文，后续可按该页面的主体选择器再收窄。
- `EU_2019-790` / `EU_2024-1689` 这类很长的文件，抓回来是整篇 HTML 的纯文本，需要自己按
  章节标记再切。

## 与「站点检索」的分工

- `lawlit search <site> <kw>` —— 查新（结构化条目，带标题/链接/日期）。
- `lawlit corpus ...` —— 取全文（判例/法条，带元数据头，一篇一个 txt）。
