# 脚本清单（脱敏归类）

原目录共 **454** 个 Python 脚本，按来源和用途分成 14 组。
说明列来自每个脚本自己的 docstring（已脱敏）；不包含 Cookie、账号、私有路径或机构信息。

## 知网 CNKI（检索 / 筛选 / 下载 / 引用）（96）

| 脚本 | 说明 |
| --- | --- |
| `check_pdf_head.py` | 核对库里 .pdf 文件的真实文件头，找出伪装成 PDF 的非 PDF。 |
| `check_pdf_libs.py` | 检查可用的 PDF 文本提取库。 |
| `check_pdfs.py` | 质检：本次由 CAJ 转出的 PDF 是否真能读。 |
| `classify_library.py` | 按相关性把文献库分三档，输出 Markdown 清单供人工复核。 |
| `clean_cases.py` | 清洗北大法宝抓取的判决文本，去掉页头页脚，加上引用元信息。 |
| `clean_cases_dir.py` | 清理判例目录：删空壳、去网页导航尾巴。 |
| `clean_fake_pdf.py` | 删除后缀为 .pdf 但实际不是 PDF 的文件（CAJ/KDH）。默认预览，传 --apply 才删。 |
| `clean_titles.py` | 清理历史题录里被误抓的出版状态标签（网络首发等）。改前自动备份。 |
| `cnki_auth_b.py` | 在独立窗口（9223）里走一次某高校 → 知网机构认证。 |
| `cnki_batch.py` | 知网批量下载器 v2：多检索词 + 文献类型切换 + 来源类别筛选 |
| `cnki_check_b.py` | 检查独立窗口（9223）当前页与机构状态。 |
| `cnki_collect.py` | 知网文献收集器（整合版） |
| `cnki_dl.py` | 知网逐篇下载：搜索 -> 取下载链接 -> 用 Chrome 原生下载存到目标目录 -> 改名。 |
| `cnki_dl2.py` | 知网逐篇下载 v2：在页面内点击“下载”链接（保持 referer），Chrome 原生落盘。 |
| `cnki_dl_entry2.py` | X 方向下载 —— 入口2 专用版。 |
| `cnki_dl_h.py` | X 方向下载 —— 入口2 专用版。 |
| `cnki_dl_i.py` | X 方向下载 —— 入口2 专用版。 |
| `cnki_dl_list.py` | 按初选清单逐篇精确检索并下载，复用 cdP 上的 Chrome 与 cnki_collect 的下载逻辑。 |
| `cnki_dl_list_b.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_dl_list_c.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_dl_list_d.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_dl_list_e.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_dl_list_f.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_dl_list_x.py` | B 方向 150 篇下载：优先用题录里的详情页 URL 直下，失败再按标题检索。 |
| `cnki_downloader.py` | 知网批量 PDF 下载器（机构 IP 版） |
| `cnki_get.py` | 知网单篇抓取：搜索标题 -> 取下载链接 -> 拦截响应体写盘。 |
| `cnki_meta.py` | 按 A_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_b.py` | 按 B_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_c.py` | 按 C_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_d.py` | 按 D_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_e.py` | 按 E_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_f.py` | 按 F_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_h.py` | 按 H_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_i.py` | 按 I_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_meta_x.py` | 按 X_plan.json 抓题录（标题/作者/来源/年份/被引/下载），不进详情页、不下载。 |
| `cnki_open_tab.py` | 把刚开出来的空白标签页导航到知网首页，并确认机构身份。 |
| `cnki_pdf.py` | 知网单篇 PDF 下载：搜索 -> 进详情页 -> 点“PDF下载” -> 落盘改名。 |
| `cnki_probe.py` | 按 A_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_b.py` | 按 B_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_c.py` | 按 C_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_d.py` | 按 D_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_e.py` | 按 E_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_f.py` | 按 F_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_h.py` | 按 H_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_i.py` | 按 I_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_probe_x.py` | 按 X_plan.json 探每个检索词的存量：总命中 / CSSCI / 北大核心。 |
| `cnki_retry_dl.py` | 重试 A_dl_fail.jsonl 里的失败条目：清洗标题、TI/SU 双检索、PDF→CAJ、等待 90 秒。 |
| `dl_sound5.py` | 3-1 声音学理：按 5 篇已选题名，复用 cnki_batch.download_one 直接下载。 |
| `do_cite.py` | 点知网结果行的「引用」按钮，抓弹窗里的格式化引文。 |
| `do_cite2.py` | 试三种点击方式触发知网「引用」弹窗。 |
| `do_cite_all.py` | 知网：逐条点「引用」，抓 GB/T 7714 格式引文。慢速，遇验证即停。 |
| `do_cnki.py` | 知网：批量按篇名检索，抓来源期刊、年期、作者。 |
| `do_cnki_batch.py` | 知网批量下载：按资源库更新清单的八个方向检索式铺开。 |
| `do_cnki_download.py` | 知网下载链路验证：检索 -> 点下载 -> 保存 PDF。只跑少量。 |
| `do_cnki_fix.py` | 补漏：按作者 / 完整篇名检索剩余 4 条。 |
| `do_pages.py` | 知网：按篇名检索 -> 进详情页 -> 抓年期与页码。 |
| `download_by_titles.py` | 按指定标题清单精确检索并下载。 |
| `export_index.py` | 导出文献库全部文件名，便于分类清理。 |
| `fix_caj.py` | 把库里已有的 CAJ 逐个回查 PDF：能下 PDF 就替换并删掉 CAJ。 |
| `list_caj.py` | 统计：原始 CAJ（用户原有）与批量下载的 CAJ 分开，并检查是否已有对应 PDF。 |
| `probe.py` | 探测知网访问状态：用本机 Chrome 打开知网，保存截图与 HTML。 |
| `probe_adv.py` | 探专业检索页：找到「专业检索」tab 与输入框，验证表达式能否真正执行。 |
| `probe_cite.py` | 探测知网结果行「操作」列的按钮，并试开引用弹窗。 |
| `probe_cite2.py` | 探测知网结果行操作列：列出所有图标/按钮，找「引用」入口。 |
| `probe_cite3.py` | 点「引用」后，在整个 DOM 里找引文节点。 |
| `probe_cnki.py` | 看知网高级检索页结构。 |
| `probe_cnki2.py` | 知网：按篇名检索，读来源与页码。 |
| `probe_cnki_detail.py` | 探知网详情页的 PDF 下载按钮结构。 |
| `probe_count.py` | 看条数文案到底长什么样，顺便测几个方向的 CSSCI 存量。 |
| `probe_detail.py` | 进入详情页，确认 PDF 下载入口是否存在。 |
| `probe_dl_entry.py` | 探针：打开详情页，列出所有跟下载有关的元素，看学位论文到底有没有 PDF 入口。 |
| `probe_download.py` | 探测单篇的下载页结构：从检索结果取第一条，进入下载页并保存结构。 |
| `probe_entry2.py` | 探测入口2 的检索地址和详情页链接格式。只检索一次，轻量。 |
| `probe_expert.py` | 专业检索：点 li#expert 打开输入框，执行表达式，再点 CSSCI 看剩多少。 |
| `probe_expert2.py` | 用 JS 直接切到专业检索 tab（li#expert 被判定为不可见，改派发点击）。 |
| `probe_expert3.py` | 诊断专业检索提交：打印 URL、textarea 值、按钮、错误提示，并截图。 |
| `probe_expert4.py` | 用 and/or 语法执行专业检索，验证条数与 CSSCI 筛选。 |
| `probe_expert5.py` | 最后一次诊断：打印检索按钮结构，用真实 click + 等待跳转。 |
| `probe_filter.py` | 探测知网结果页的文献类型 tab 与来源类别筛选器。 |
| `probe_filter2.py` | 确认 CSSCI 筛选控件位置与点击效果。 |
| `probe_one.py` | 单篇调试：入口2 会话里打开详情页，看 PDF 下载按钮是否存在、长什么样。 |
| `probe_panel.py` | 切到学术期刊后截图，并统计来源类别相关元素。 |
| `probe_pdf.py` | 实测点击详情页的 PDF下载 按钮，观察是否得到 pdf 文件。 |
| `probe_pdfdown.py` | 打印 pdfDown 按钮的 outerHTML，判断点击行为。 |
| `probe_pubinfo.py` | 探测详情页的出版信息结构（刊名/年/期/页码）。只开一个新 tab，不动下载 tab。 |
| `probe_result.py` | 诊断：北大法宝检索结果条目的链接结构。 |
| `probe_search.py` | 探针：专业检索式能否直接用 URL 跑通，以及来源类别（CSSCI/北大核心）怎么筛。 |
| `pubinfo.py` | 批量补出版信息：逐篇打开详情页，读 .top-tip（刊名 . 年 (期) : 起止页）。 |
| `pubinfo_9224.py` | 出版信息采集（9224 专用）。 |
| `report_progress.py` | 清点文献下载进度。 |
| `search_probe.py` | 探测知网检索结果页结构：执行一次检索并保存页面。 |
| `stat_caj.py` | 盘点：全库 CAJ / PDF 配对情况。 |
| `stat_done.py` | 核对 done.jsonl / failed.jsonl 与实际落盘文件。 |
| `stat_kw.py` | 统计 done.jsonl 里按检索词/类型的分布，看哪些批次跑过。 |
| `tmp_dl_game.py` | 补最后一篇：用近似标题匹配蒋一可那篇并下载。 |
| `tmp_dl_game2.py` | 用已抓到的详情页 URL 直接补最后一篇。 |

## HeinOnline（检索 / 详情 / PDF）（62）

| 脚本 | 说明 |
| --- | --- |
| `diag_search.py` | 诊断 HeinOnline 检索页结构。 |
| `diag_search2.py` | 用正确的 URL 拉一次检索页，分析结果条目结构。 |
| `do_hein_topics.py` | HeinOnline 按「资源库更新」清单的方向检索式批量下载。 |
| `g_dump.py` | 保存 HeinOnline 检索页 HTML，统计关键结构出现次数。 |
| `g_hein.py` | G 组：HeinOnline 检索 → 逐条进详情页 → 跟跳转取 PDF。 |
| `g_hein_v2.py` | G 组：HeinOnline 检索 → 逐条进详情页 → 跟跳转取 PDF。 |
| `g_req.py` | 用 requests 直接检索 HeinOnline，看结果条目结构。 |
| `g_req2.py` | requests.Session 先访问 Welcome 建会话，再检索。 |
| `g_req3.py` | HeinOnline：解析 JS 重定向页，跟随后取真实结果。 |
| `hein2_pull.py` | HeinOnline 恢复后：按方向关键词检索 → 逐篇下载 PDF。 |
| `hein_300.py` | 外文补录 300 篇长跑版。 |
| `hein_cdp_net.py` | CDP 网络监听：导航到 PrintRequest，等中转跳转，抓 PDF 响应体。 |
| `hein_cdp_search.py` | 在浏览器里执行检索，等渲染后读结果条目。 |
| `hein_check.py` | 外文补录定时检查（由 Windows 计划任务每 15 分钟唤起）。 |
| `hein_click_download.py` | 直接点 Download PDF 链接，用下载事件接住文件。 |
| `hein_daemon.py` | 外文补录守护进程：下完清单就重新采集，采集完接着下，一直转。 |
| `hein_diag.py` | 诊断 HeinOnline 取 PDF 失败的原因。 |
| `hein_diag2.py` | 用已下载条目的 handle 探测：详情页有没有 PrintRequest，fetch 回来的是什么。 |
| `hein_diag3.py` | 直接请求 PDFsearchable，验证长超时能否拿到 PDF。 |
| `hein_dir.py` | G 组：HeinOnline 检索 → 逐条进详情页 → 跟跳转取 PDF。 |
| `hein_form.py` | 在 HeinOnline 首页表单提交检索，等待结果渲染后提取链接。 |
| `hein_form_probe.py` | 列出 HeinOnline 高级搜索表单的控件。 |
| `hein_form_submit.py` | 检查主搜索表单的全部字段，并用 requestSubmit 提交。 |
| `hein_nav.py` | 导航到 HeinOnline 检索页，轮询直到渲染完成，再提取结果链接。 |
| `hein_pager.py` | 用浏览器看检索结果页的分页控件与结果容器。 |
| `hein_pdf.py` | 用 Chrome 的会话 Cookie 从 HeinOnline 下载 PDF。 |
| `hein_pdf_cdp.py` | 用 CDP 让 Chrome 加载 PDF，并从网络响应体直接取出二进制写盘。 |
| `hein_pdf_v2.py` | 用 CDP Fetch 域拦截 HeinOnline 的 PDF 响应，直接取二进制写盘。 |
| `hein_plan.py` | 外文补录：落盘驱动版。 |
| `hein_print_test.py` | 用真实 PrintRequest 链接下载 HeinOnline PDF，验证链路。 |
| `hein_probe.py` | 外文补录 · 阶段一：只检索，不下载。 |
| `hein_pull.py` | 外文补录 · 阶段二：按候选清单逐条下载。 |
| `hein_real_page.py` | 打开用户给的真实 HeinOnline 详情页，找 PDF/打印入口。 |
| `hein_run_search.py` | HeinOnline 检索：填表 + 真实点击 Search + 读结果。 |
| `hein_search.py` | 直接请求 HeinOnline 检索页并解析结果（带 Chrome 会话 Cookie）。 |
| `hein_search_test2.py` | HeinOnline 机构域名恢复后，测一次检索能否出结果。 |
| `hein_try_urls.py` | 试不同的 HeinOnline 检索 URL 组合，找出能出结果的那一个。 |
| `hein_watch.py` | 外文补录监控：每 30 分钟查一次，把现场写进 hein_watch.log。 |
| `inspect_hein.py` | 从 hein_search.html 里找异步接口与脚本。 |
| `nettest.py` | 测 requests 到 HeinOnline 的三种走法。 |
| `nettest2.py` | 检测德国 / 欧盟 / 美国法律源连通性。 |
| `probe_g.py` | HeinOnline 检索试探（新开 tab，不动已有页面）。 |
| `probe_g2.py` | HeinOnline 用表单提交检索，看结果页结构（新开 tab）。 |
| `probe_g3.py` | HeinOnline 检索结果页结构诊断（等更久、看 frame、找结果条目）。 |
| `probe_g4.py` | HeinOnline 表单检索 + 长等待 + 截图，确认到底有没有结果。 |
| `probe_g5.py` | HeinOnline 检索结果加载诊断：分段观察 body 增长、frame、结果条目。 |
| `probe_g6.py` | 在 9225（disable-ipv6）里做一次 HeinOnline 检索，确认结果能读到。 |
| `probe_g7.py` | 看 HeinOnline 详情页的 PDF 下载入口（9225）。 |
| `probe_hein.py` | 探 HeinOnline 入口（9224 新窗口，不碰知网）。 |
| `probe_hein2.py` | 点 HeinOnline 的校园网访问入口，看落地页是否可用（9224）。 |
| `probe_hein3.py` | 直连 HeinOnline 看 IP 授权是否生效（9224）。 |
| `probe_hein4.py` | 读取 9223 里已打开的 HeinOnline 页面，确认授权与检索入口。不改动页面。 |
| `probe_hein_detail.py` | 测 HeinOnline 详情页两种取法耗时：fetch vs goto。 |
| `read_hein_tab.py` | 读已登录的 HeinOnline 标签，确认登录状态与检索界面（不导航、不关闭）。 |
| `retest_hein.py` | 复测 HeinOnline：首页域名 vs 机构访问域名，各 30 秒超时。 |
| `retry_fail.py` | 重试 hein_pull_fail.json 里的失败项（先跑前 N 条试水）。 |
| `retry_failed.py` | 按 failed.jsonl 重试抓取：复用 cnki_downloader.py 的 download_one。 |
| `test_channels.py` | 测三条通道：HeinOnline / Westlaw / Lexis。 |
| `test_hein_search.py` | 测 HeinOnline 检索：跑 E 方向一个关键词，看能否解析出条目。 |
| `test_one_pdf.py` | 验证 HeinOnline 的 PrintRequest 是否能直接取到 PDF（9225）。 |
| `test_page.py` | 测 HeinOnline 检索结果的分页。 |
| `test_pdf2.py` | 跟两层 JS 跳转，直到拿到 PDF 字节（9225）。 |

## Lexis+ / Nimmer（法刊、二次文献）（24）

| 脚本 | 说明 |
| --- | --- |
| `cx_toc.py` | 把畅想之星客户端缓存里的 _pdf.dat（JSON 目录）导出成可读大纲。 |
| `cx_toc_expand.py` | 循环展开 Lexis TOC 树，导出完整目录。 |
| `cx_toc_fix.py` | 修复 Lexis TOC 中"展开但无子节点"的节点：折叠→再展开，触发懒加载。 |
| `grab_nimmer.py` | 批量抓取 Nimmer on Copyright 指定节的正文（Lexis+ 会话内复用单标签）。 |
| `grab_nimmer_retry.py` | Nimmer 失败节重试：加长等待、加大重试次数。 |
| `lexis_batch.py` | 批量：Lexis 结果页取链接 → 逐篇 page.pdf() → 落盘。 |
| `lexis_download.py` | 在 Lexis 文档页点 Download，看是否落盘 PDF。 |
| `lexis_gap_pull.py` | Lexis 补四组窄争点 → 存 TXT。 |
| `lexis_gap_pull2.py` | 第二批：按诊断补 merger 精确组、许可兼容、自动绑定、中之人劳动。 |
| `lexis_gap_pull3.py` | 第三批：补 merger 变体、scènes à faire、德法竞合、中之人。 |
| `lexis_lawreviews.py` | 点 Lexis 的 Law Reviews and Journals，读结果与可下载性。 |
| `lexis_night.py` | 整夜连续跑（第二轮）：换更细的检索词，补数字人、模型文件、3D 技术、公开权新法。 |
| `lexis_open_full.py` | 从 Lexis 结果页取完整文档 URL，再打开看正文与导出入口。 |
| `lexis_pdf.py` | 把 Lexis 文档页用 page.pdf() 存成 PDF。 |
| `lexis_search.py` | 在 Lexis+ 搜索框输入关键词并回车，等待结果后输出页面文本。 |
| `lexis_secondary.py` | 在 Lexis+ 标签点 Secondary Materials，读法刊结果（只点击，不导航）。 |
| `lexis_secondary2.py` | 再试切 Lexis 的 Secondary Materials：点击后长等，并检查 tab 是否高亮。 |
| `lexis_tab_probe.py` | 探一次：新开页 → 展开 Secondary → 打印展开后的 tab 文本，看清结构再改。 |
| `lexis_txt_batch.py` | Lexis 法刊 → TXT（正文直接存文本，比 PDF 快）。 |
| `lexis_txt_from_tab.py` | 从用户已展开的 Lexis 标签取 Law Reviews 链接 → 逐篇存 TXT。 |
| `probe_lexis_doc.py` | 打开 Lexis 一篇法刊，找 PDF/下载/打印入口（只点开自己的新页）。 |
| `probe_westlaw_reviews.py` | 在 Westlaw 搜 Law Reviews（美国法刊），看 E/F 方向命中。 |
| `read_lexis_tab.py` | 读已登录的 Lexis+ 标签，看有没有 EIPR / 法刊库（不导航、不关闭）。 |
| `read_westlaw_tab.py` | 读已登录的 Westlaw 标签，看检索界面与 EIPR 可用性（不导航、不关闭）。 |

## Springer Link（IIC 等）（10）

| 脚本 | 说明 |
| --- | --- |
| `probe_other.py` | 探 OUP / Springer / 易阅通：结果条目与 PDF 直链。只新开自己的页。 |
| `probe_springer_g.py` | 在已登录 Springer 标签里 fetch 检索页，探 G 方向（AI & Law）命中与 PDF。 |
| `probe_springer_g2.py` | 打开 Springer 检索页（AI & Law），等 JS 渲染后读结果标题与链接。 |
| `springer_html_check.py` | 看 Springer fetch 回来的 HTML 到底是什么（挑战页 / 空结果 / 正常）。 |
| `springer_iic.py` | 在 Springer 里按期刊 IIC(40319) 筛著作权文章，并验证 PDF 可取。 |
| `springer_iic_pull.py` | IIC 批量补录：检索 → 抓 DOI → 逐篇取 PDF → 校验落盘。 |
| `springer_iic_retry.py` | IIC 补漏：重跑全部检索，只下 seen 里没有的（即上次失败的），带 WAF 退避。 |
| `springer_j_pull.py` | J 方向专项：在 IIC 里跑比较法/艺术统一性检索式，带 WAF 退避与随机间隔。 |
| `springer_pdf_test.py` | 测 Springer 的 PDF 直链能否下载（带 cookie 的页面内 fetch）。 |
| `springer_status.py` | 单页快速探测 Springer 是否还被 WAF 拦。 |

## Oxford Academic / OUP（GRUR Int / JIPLP）（9）

| 脚本 | 说明 |
| --- | --- |
| `oup_batch_pull.py` | 批量下载 OUP（GRUR Int / JIPLP）文章：文章页 → PDF 链接 → silverchair token → 落盘。 |
| `oup_download_nav.py` | 让浏览器直接下载 OUP 的 PDF：设下载目录 + 导航到 PDF 地址。 |
| `oup_nav_test.py` | 新开标签导航到 OUP 文章页，看能否过 Cloudflare 并拿到 PDF 链接。 |
| `oup_pdf_download_test.py` | 在已加载的 GRUR Int 文章页里 fetch PDF，验证权限。 |
| `oup_pdf_find.py` | 在已登录 OUP 标签里 fetch 文章页，解析 PDF 直链（不导航、不关标签）。 |
| `oup_silverchair_dl.py` | 拿到 silverchair 的带 token PDF 地址后直接下载。 |
| `oup_wait_read.py` | 等 OUP 文章页渲染完，再读正文与 PDF 链接。 |
| `probe_oup_grur.py` | 探 OUP 的 GRUR International：期刊页结构、文章与 PDF 链接。 |
| `read_oup_tab.py` | 读已登录的 Oxford Academic 标签（不导航、不关闭），看能否拿到文章与 PDF。 |

## JIPITEC（开放获取）（3）

| 脚本 | 说明 |
| --- | --- |
| `jipitec_archive.py` | 拉 JIPITEC 卷期归档，列出全部期号。 |
| `jipitec_probe.py` | 探 JIPITEC 站点结构：卷期列表、文章页、PDF 直链规律。 |
| `jipitec_pull.py` | JIPITEC 批量下载：卷期页 → 文章 galley → PDF，验 %PDF 后落盘。 |

## 开放获取 / 判例 / 立法（16）

| 脚本 | 说明 |
| --- | --- |
| `fetch_case.py` | 打开琼瑶案二审判决页，抓正文并尝试下载原文。 |
| `fetch_caselaw.py` | 从 Harvard Caselaw Access Project 静态接口抓取三个美国判例全文。 |
| `fetch_caselaw_batch.py` | 按参考文献补充单批量抓取美国判例全文（Harvard Caselaw Access Project 静态接口）。 |
| `fetch_cases.py` | 批量抓取北大法宝案例正文（一审 + 评析案例）。 |
| `fetch_cl_opinions.py` | 抓取 CourtListener 三个判例的判决正文。 |
| `fetch_meshwerks.py` | 从 Chrome 当前页面读取 CAP JSON，提取判决正文并保存。 |
| `fetch_statutes.py` | 批量抓取域外立法条文原文，清理为纯文本，存入 立法文本 目录。 |
| `fetch_statutes_chrome.py` | 用本机 Chrome（CDP）抓取需要 JS 渲染或反爬的立法文本。 |
| `fetch_statutes_retry.py` | 针对首轮失败的立法文本做多地址重试（更长等待）。 |
| `fetch_uk_s1.py` | CDPA 1988 s.1 用 legislation.gov.uk 的 XML 数据源抓取。 |
| `fetch_via_chrome.py` | 用本机 Chrome（CDP 9222）打开页面并保存正文，专治 JS 反爬站点。 |
| `oa_sources_check.py` | 测几个开放获取源在当前线路下是否可达。 |
| `probe_foreign.py` | 探测外文判例免费源的可访问性。 |
| `ssrn_probe.py` | 新开标签页去 SSRN 搜著作权+AI，读完只关自己开的页，不碰任何已有标签。 |
| `ssrn_read.py` | 直接通过 CDP 读已打开的 SSRN 标签内容（不关标签）。 |
| `thaler_fetch.py` | 尝试多个来源抓取 Thaler v. Perlmutter，PDF 用 fitz 提取文本。 |

## 北大法宝 / 中国判例（14）

| 脚本 | 说明 |
| --- | --- |
| `do_case.py` | 北大法宝司法案例库：按案号精确检索。 |
| `do_case_full.py` | 北大法宝：按案号检索 -> 进详情页 -> 保存判决正文。 |
| `extract_sents.py` | 从判决文本中提取含关键词的句子，便于核对判决说理原文。 |
| `find_case_url.py` | 抓取琼瑶案条目的真实链接与下载控件结构。 |
| `open_case.py` | 打开琼瑶案二审判决详情页，抓取正文与下载入口。 |
| `open_pkulaw.py` | 打开北大法宝详情页，找访问入口并进入。 |
| `pkulaw_case.py` | 北大法宝：进入司法案例库，检索「琼瑶 于正」。 |
| `probe_case.py` | 在北大法宝「司法案例」库按案号检索。 |
| `probe_case2.py` | 看北大法宝司法案例库首页结构。 |
| `probe_pkulaw.py` | 在 9224 的北大法宝里按案号检索判决。 |
| `search_qq.py` | 北大法宝司法案例库检索「琼瑶 于正」，输出结果列表。 |
| `search_qq2.py` | 北大法宝司法案例库：多关键词检索，输出带案号的结果条目。 |
| `search_qq3.py` | 北大法宝：切精确模式后检索琼瑶案，列出带案号的结果。 |
| `search_qq4.py` | 北大法宝：检索陈喆 余征，输出结果区原文。 |

## 电子书阅读器 / 图书馆（畅想、掌阅、文泉、读秀）（109）

| 脚本 | 说明 |
| --- | --- |
| `cx_anchors.py` | 只抓 <a> 与 data-url/data-href 上的真实链接。用法：python cx_anchors.py <URL片段> [关键词正则] |
| `cx_api.py` | 在阅读器页面里寻找 pdf.js 文档对象或 Vue 实例，准备直接从 API 取文本。 |
| `cx_book.py` | 看超星本地镜像 bookDetail 页有没有全文阅读入口。 |
| `cx_canvas.py` | 从畅想之星 PDF 阅读器的 canvas 逐页导出图片（断点续传）。 |
| `cx_clean.py` | 关闭抓取残留的 cxstar/mloader 标签，释放资源。只关指定的 id。 |
| `cx_click_read.py` | 点击详情页「在线阅读」，等阅读器标签出现，检查渲染状态。 |
| `cx_diag.py` | 检查当前标签的阅读器状态：是否有错误提示、loading 层、DOM 结构。 |
| `cx_dl.py` | 探测畅想之星整本 PDF 接口是否可直接取回。 |
| `cx_dump.py` | 按 URL 片段找到标签，输出页面文本与主要结构。 |
| `cx_epub.py` | epub 单页模式：用真实方向键翻页，观察进度与文字层。 |
| `cx_epub_walk.py` | epub 模式逐屏翻页，导出每屏文字，写入 JSONL。 |
| `cx_eval.py` | 绕过 playwright，直接用 CDP WebSocket 读取指定标签页。 |
| `cx_fill.py` | 补抓缺失页：从顶部滚轮缓推，缺哪页抓哪页。 |
| `cx_find.py` | 在详情页找「在线阅读」入口并点击。 |
| `cx_grab.py` | 畅想之星 PDF 阅读器：小步滚轮推进 + canvas 导出，断点续抓。 |
| `cx_grab_live.py` | 连着已打开的阅读器标签，JS 滚动推进并抓指定页。 |
| `cx_js.py` | 在已打开的标签上执行任意 JS 表达式。用法：python cx_js.py <URL片段> <表达式> |
| `cx_jsgrab.py` | 新开标签，用 JS scrollBy + 派发 scroll 事件推进，边推边抓。 |
| `cx_jsgrab2.py` | 新开标签，慢速 JS 滚动推进，边推边抓指定区间。 |
| `cx_jump.py` | 列出页面所有 input，尝试用跳页框直达目标页。 |
| `cx_jump2.py` | 用真实鼠标点击 + 真实键盘输入在跳页框里跳页。 |
| `cx_jump3.py` | 对 #inputPage 聚焦后派发 keyup/change 事件，尝试触发跳页。 |
| `cx_key.py` | 测试 PageDown / 方向键能否推进畅想之星阅读器。 |
| `cx_links.py` | 抓取页面内所有 http 链接（可按关键词过滤）。用法：python cx_links.py <URL片段> [关键词正则] |
| `cx_nav.py` | 导航指定标签到 URL 并读回文本。用法：python cx_nav.py <标签URL片段> <目标URL> [等待秒] [输出字符] |
| `cx_newtab.py` | 新建标签并返回其 targetId。用法：python cx_newtab.py <url> |
| `cx_open.py` | 在指定标签里导航到畅想之星阅读页，并等待 canvas 出现。 |
| `cx_open_dump.py` | 打开任意 URL，等待加载后输出页面文本与主要链接。用法：python cx_open_dump.py <url> [文本长度] [是否列链接] |
| `cx_pdfapp.py` | 查找 PDFViewerApplication / pdfDocument 对象。 |
| `cx_preview.py` | 点开超星试读，看能读到多少页、是什么形态。 |
| `cx_probe.py` | 列出所有畅想之星阅读页标签的存活状态、canvas 数量与当前页码。 |
| `cx_realclick.py` | 在指定标签里用真实鼠标点击元素。用法：python cx_realclick.py <标签URL片段> <CSS选择器> [双击:1] |
| `cx_reload.py` | 重新加载畅想之星阅读器标签页，并等待渲染就绪。 |
| `cx_reopen.py` | 打开书籍详情页，列出可点击的阅读入口，并尝试点击进入在线阅读。 |
| `cx_retry.py` | 清理卡死的阅读标签，新开一个，用整页步长慢速推进并补抓缺页。 |
| `cx_rolltest.py` | 测试滚轮是否真的能推进页面，并观察 canvas 渲染情况。 |
| `cx_scroll2.py` | 设置滚动位置并手动派发 scroll/resize 事件，看阅读器是否重新渲染。 |
| `cx_scrollhost.py` | 找阅读器真正的滚动容器，并尝试直接设置 scrollTop。 |
| `cx_search.py` | 在畅想之星搜索关键词，输出结果条目。用法：python cx_search.py "关键词 |
| `cx_search2.py` | 在畅想之星逐个搜索关键词，只输出命中条数与首条记录摘要。 |
| `cx_tail.py` | 在现有标签上补抓指定页，并顺带导出这些页的文字层。 |
| `cx_text.py` | 检查畅想之星阅读器的 textLayer 是否含可读文字。 |
| `cx_text2.py` | 查看当前 DOM 里所有 textLayer 及其文字长度，并导出指定页文本。 |
| `cx_tid.py` | 按 targetId 前缀对指定标签执行 JS 并返回结果。 |
| `cx_type.py` | 在指定标签的可聚焦元素里真实键入文本并可回车。 |
| `cx_wake.py` | 尝试唤醒阅读器：真实点击、resize、滚动，观察 page-div 是否生成。 |
| `cx_wheel.py` | 用真实滚轮事件驱动畅想之星阅读器加载后续页。 |
| `duxiu_search.py` | 读秀图书搜索（GBK 参数编码）。用法：python duxiu_search.py 关键词 [关键词2 ...] |
| `find_site.py` | 在 Quark / Chrome / Edge 的历史库里找最近访问的「畅享」相关页面。 |
| `lib_detail.py` | 进入读秀图书详情页，确认是否有电子全文/试读/文献传递。 |
| `lib_detail2.py` | 打印指定读秀详情页的关键区块。 |
| `lib_diag.py` | 诊断读秀结果页结构。 |
| `lib_diag2.py` | 诊断读秀搜索框控件，并按书名精确检索。 |
| `lib_probe.py` | 探查某高校图书馆首页的检索入口。 |
| `lib_probe2.py` | 列出某高校图书馆资源导航里的电子书类数据库。 |
| `lib_probe3.py` | 从导航页拿到读秀入口并检索四本书。 |
| `lib_probe4.py` | 进入读秀，确认检索入口。 |
| `lib_probe5.py` | 找某高校自建「馆藏图书数字化服务平台」入口。 |
| `lib_search.py` | 在读秀里逐本检索，读结果页。 |
| `lib_search2.py` | 读秀：按书名精确检索四本书，输出结果摘要。 |
| `lib_search3.py` | 读秀图书列表：确认每本书的获取途径（包库全文/试读/文献传递）。 |
| `lib_selfbuild.py` | 进入某高校自建馆藏数字化平台，看访问入口与检索能力。 |
| `lib_selfbuild2.py` | 某高校自建馆藏数字化平台检索四本书。 |
| `lib_selfbuild3.py` | 诊断自建平台搜索表单并提交检索。 |
| `lib_selfbuild4.py` | 对照检索：先用常见词验证平台检索，再查四本书。 |
| `lib_selfbuild5.py` | 打印自建平台「美国知识产权法」「网络著作权」的结果条目。 |
| `toc2md.py` | 把 nimmer_toc_raw.tsv 转成分层 Markdown。 |
| `toc_sections.py` | 按章节提取 Nimmer 目录里的 § 节点，生成精读节号表。 |
| `wq_api.py` | 监听文泉学堂搜索时的 XHR，找后端接口。 |
| `wq_book102874.py` | 打开文泉学堂 /book/102874（崔国斌《著作权法：原理与案例》）详情页。 |
| `wq_detail.py` | 点开崔国斌《著作权法：原理与案例》详情页，看阅读/下载入口。 |
| `wq_dom.py` | dump 文泉学堂搜索结果条目的真实 DOM 结构。 |
| `wq_epub_probe.py` | 只读：分析 EPUB 阅读器结构（iframe / canvas / 内嵌数据）。 |
| `wq_epub_probe2.py` | 只读：刷新后再看 EPUB 阅读器渲染结果。 |
| `wq_hits.py` | 直接走搜索 URL，抓结果里的 /book/ 链接与对应书名。 |
| `wq_list.py` | 只读：列出所有标签页 URL。 |
| `wq_open.py` | 用系统 Chrome 打开文泉学堂，确认机构入口与登录状态。 |
| `wq_probe.py` | 连上已登录的文泉学堂，dump 搜索框结构。 |
| `wq_query.py` | 用文泉学堂站内接口批量查 9 本专著，输出书名/作者/出版社/年份/书籍ID。 |
| `wq_read_dump.py` | 只读：dump 文泉学堂阅读器的页面结构，不点击、不导航。 |
| `wq_read_only.py` | 纯只读：抓 EPUB 阅读器当前页文字。不点击、不刷新、不导航。 |
| `wq_read_stable.py` | 纯只读：等页面 URL 稳定后再抓 EPUB 正文。不点击、不刷新、不导航。 |
| `wq_read_state.py` | 只读：查看疑似阅读器窗口（页1）的加载状态与内容。 |
| `wq_reader.py` | 点开文泉学堂阅读器，确认形态（图片/流式）与有无导出入口。 |
| `wq_reader2.py` | 定位「阅读」按钮的真实跳转地址，捕获新窗口。 |
| `wq_search.py` | 文泉学堂：按篇名检索，dump 结果结构。 |
| `zy_cand.py` | 对掌阅候选替代书：搜索 → 进详情页 → 判断是否可读。 |
| `zy_check.py` | 检查跳号 cid 是否有独立内容（与已抓段落比对）。 |
| `zy_cidwalk.py` | 按 chapterId 递增遍历抓取（掌阅正文按屏切 cid，next_btn 会跳章漏页）。 |
| `zy_grab.py` | 按 chapterId 逐章抓取掌阅正文，写 JSON。 |
| `zy_grab2.py` | 按 chapterId 逐章抓取掌阅正文（带 URL + 文本双稳定检测）。 |
| `zy_grab3.py` | 逐章抓取掌阅正文 v3：必须读到与上一章不同的内容，并稳定两次。 |
| `zy_home.py` | 打开掌阅首页，找搜索表单与导航入口。 |
| `zy_merge.py` | 合并两次抓取结果，去重排序，生成 TXT。 |
| `zy_one.py` | 看单个 chapterId 的内容概况。 |
| `zy_param.py` | 试掌阅搜索页的参数名，找能出结果的那个。 |
| `zy_probe.py` | 探测阅读器正文的 DOM 结构与是否分屏加载。 |
| `zy_probe2.py` | 只读：摸清掌阅阅读器的正文容器、目录结构、全局数据。 |
| `zy_probe3.py` | 只读：从 performance 资源与 store 里找章节接口和完整目录。 |
| `zy_search.py` | 掌阅搜索探测：给定关键词，打开搜索页并读出结果条目。 |
| `zy_search2.py` | 细看掌阅 /search/index 页面：结构、输入框、按钮、结果容器。 |
| `zy_sr.py` | 在掌阅批量搜索清单上的书，列出命中结果与链接。 |
| `zy_sr2.py` | 用短核心词再搜一轮，输出完整结果文本供判断。 |
| `zy_try.py` | 试几个掌阅入口，找有内容的那个。 |
| `zy_turn.py` | 只点一次「下一页」，验证翻页是否可用、正文是否变化。 |
| `zy_txt.py` | 把 zy_cidwalk 产出的 JSON 合成带书目信息与目录的 TXT。 |
| `zy_walk.py` | 顺序翻页抓取：打开起始章，然后反复点 next_btn，直到不再前进。 |
| `zy_walk2.py` | 从当前页面续抓：反复点 next_btn，翻不动就重试。 |
| `zy_walk_book.py` | 按 bookId 顺序翻页抓取全书。 |

## 题录 / 引注 / 统计表 / 文档生成（21）

| 脚本 | 说明 |
| --- | --- |
| `append_verified.py` | 把已核引注并入 引用索引.txt，作为置顶章节。 |
| `build_b_table.py` | 合并 B_探量 + B_补探，按 B_plan.json 顺序重出汇总表。 |
| `build_citation_index.py` | 生成「引用索引」TXT：扫描两个库的文件，与题录总表匹配，按学校规范著录。 |
| `build_total_table.py` | A + B + C 合并成一张统计总表（多 sheet）。 |
| `convert_citation.py` | 把知网 GB/T 7714 引文转成学校脚注格式，生成 引注_已核.md。 |
| `filter_german.py` | 在导航页点「德文」筛选，列出德语库（只操作导航页，不碰登录标签）。 |
| `filter_selected.py` | 从候选清单里筛出真正合题的，生成 selected.json 给 hein_pull 用。 |
| `find_german_db.py` | 在已打开的某高校数据库导航页里找德语库（Beck / GRUR / ZUM / 德国）。只读 DOM。 |
| `gen_docs.py` | 生成两份工作文档： |
| `just_list.py` | 只做一件事：打开导航页 → 点英文 → 打印当前页库名和详情链接。不碰任何已有标签。 |
| `list_all_db.py` | 翻完某高校数据库导航的 3 页，汇总外文库。 |
| `list_foreign.py` | 在导航页筛选英文库，抓出所有外文库的详情页链接（含翻页）。 |
| `list_links.py` | 抓图书馆首页里数据库入口的链接。 |
| `make_meta_xlsx.py` | 把 A 方向题录做成统计表，并给出 200 篇初选清单。 |
| `make_stats_xlsx.py` | 把 A 方向探量结果做成 Excel 统计表（综述可直接引用）。 |
| `merge_meta.py` | 合并补抓题录，按标题去重，重写 A_题录.jsonl。 |
| `read_xlsx.py` | 读总表结构：sheet 名、表头、行数、样例行。 |
| `stat_candidates.py` | 把候选清单按方向整理成可审阅的 Markdown。 |
| `stat_tilu.py` | 统计题录总表的子项分布，供 350 篇配额分配。 |
| `survey_quota.py` | 按 9 个方向抽样检索，统计「总数 / CSSCI 数」，作为配额可行性依据。 |
| `tag_ic_by_keywords.py` | 把已入库的 IIC 全文过一遍关键词，给出方向码建议（零下载成本）。 |

## 浏览器 / CDP / 基础工具（32）

| 脚本 | 说明 |
| --- | --- |
| `auth_swupl.py` | 在 cnki/profile 里走一遍某高校图书馆渠道，建立机构会话。 |
| `cdp_click.py` | CDP：在当前页点击指定文本的元素，返回跳转后 URL 与标题。 |
| `cdp_enter.py` | 向毓秀发现检索框填词并回车，随后汇报所有标签页与新页面内容。 |
| `cdp_eval.py` | 在 CDP 页面里执行一段 JS（从文件读），打印返回值。 |
| `cdp_inspect.py` | 检查页面表单/输入框/全局搜索对象，定位真实检索入口。 |
| `cdp_key.py` | 用 CDP 原生键盘事件在检索框输入并回车，绕开 jQuery 事件委托。 |
| `cdp_nav.py` | CDP：导航到指定 URL，输出标题与含关键词的链接。 |
| `cdp_read.py` | 轮询当前页，等 SPA 渲染出内容后再抓正文与全部链接。 |
| `cdp_retry.py` | 连接已打开的 Chrome(CDP 9222)，按 failed.jsonl 批量重试下载知网 PDF/CAJ。 |
| `cdp_search.py` | 在当前页向检索框填词并提交，抓结果页。 |
| `cdp_shot.py` | 对指定标签截图。用法：python cdp_shot.py <URL片段> [文件名] |
| `check_auth.py` | 检测当前出口 IP 与 HeinOnline 机构授权状态。 |
| `check_login.py` | 快速检查图书馆 / 北大法宝是否仍处于登录授权状态。 |
| `chk_chrome.py` | 列出 chrome.exe 进程及其 user-data-dir / 调试端口。 |
| `click_by_text.py` | 按文字定位元素，用真实鼠标事件点击（绕过 Angular 事件绑定问题）。 |
| `click_download.py` | 真实点击一次下载按钮，观察 popup / download / 跳转行为。 |
| `click_entry.py` | 点击北大法宝详情页的「校园网访问入口」，输出跳转结果。 |
| `cmp_auth.py` | 比对直连与代理拿到的 HeinOnline 首页，判断机构授权是否还在。 |
| `copy_profile.py` | 把默认 Chrome 配置里的登录态复制到独立配置目录，用于带调试端口启动。 |
| `db_links.py` | 抓某高校数据库导航里每个库的链接，并给指定的几个新开标签页。 |
| `docx_text.py` | 从 docx 提取纯文本（不依赖 python-docx）。 |
| `login_wait.py` | 打开图书馆登录页，等待用户微信扫码，登录成功后停住。 |
| `open_db_nav.py` | 打开某高校资源导航，列出数据库。 |
| `open_lib.py` | 打开某高校图书馆官网，读页面结构。 |
| `open_nav_keep.py` | 打开某高校资源导航，抓每个库的详情页链接（不关闭任何已有标签）。 |
| `probe_meta_tags.py` | 读取详情页的 citation_* meta 标签，确认能否拿到刊名/年/卷/期/页码/DOI。 |
| `probe_vpn.py` | 解码 vmess 节点，测端口与域名连通性。 |
| `proxycheck.py` | 检查系统代理与本机代理客户端进程。 |
| `save_page.py` | 把当前活动标签页的正文保存为文本文件（附来源 URL 与标题）。 |
| `verify_lib.py` | 验证图书馆登录状态，并打印首页导航文字。 |
| `verify_pdf.py` | 校验 pdf_done 记录的文件是否真实存在且可读。 |
| `visit_db_nav.py` | 打开数据库导航页，列出目标数据库入口。 |

## 探索 / 一次性试验脚本（16）

| 脚本 | 说明 |
| --- | --- |
| `diag_block.py` | 分析结果块 HTML 结构，定位标题与链接。 |
| `diag_pager2.py` | 在结果页 HTML 里找分页机制。 |
| `probe_cl_opinion.py` | 探测 CourtListener 判决页实际渲染情况。 |
| `probe_db.py` | 在 9224 打开资源导航，找 CNKI 与北大法宝的机构入口。 |
| `probe_degruyter.py` | 探 De Gruyter Brill：能否检索、能否拿到 PDF 直链。 |
| `probe_dg2.py` | De Gruyter 结果页结构探测：等更久，dump 文本与链接。 |
| `probe_emerald.py` | 细看 Emerald 结果页：条目结构、PDF 直链。 |
| `probe_lib.py` | 用本机 Chrome 访问西南政法图书馆，检查能否正常加载。 |
| `probe_nav.py` | 在 9224 里从图书馆首页找数据库导航与 CNKI / 北大法宝入口。 |
| `probe_real_urls.py` | 按真实 URL 汇总逐个读取结果页，只新开自己的页，读完只关自己的页。 |
| `probe_state.py` | 检查 9224 知网与 9225 HeinOnline 当前页状态。 |
| `probe_topics.py` | 按清单检索式探测知网结果，只收标题，不下载。 |
| `probe_yuxiu.py` | 找「毓秀中文（超星发现）」入口，看检索界面和题录字段。新开 tab，不动下载。 |
| `probe_yuxiu2.py` | 在 9224 新窗口里找「毓秀中文 / 超星发现」入口。不碰知网。 |
| `test_one2.py` | 单篇补：检索页慢加载，等足 4 秒再抓，确认这篇到底能不能下。 |
| `test_one_dl.py` | 单篇验证：学位论文的「PDF下载」按钮到底给不给 PDF。 |

## 修补 / 清洗脚本（10）

| 脚本 | 说明 |
| --- | --- |
| `check_springer_url.py` | 验证用户给的 performers&page=5 现在是否能正常出结果。只新开自己的页。 |
| `clean_hein_tabs.py` | 只读巡检：列出 9225 上的标签，不关闭任何一个。 |
| `fix_c.py` |  |
| `fix_c2.py` |  |
| `fix_d.py` |  |
| `fix_e.py` |  |
| `fix_f.py` |  |
| `fix_h.py` |  |
| `fix_i.py` |  |
| `fix_x.py` |  |

## 其他（32）

| 脚本 | 说明 |
| --- | --- |
| `batch_curl.py` | 批量检索：curl 取页面 + Python 解析，汇总候选池。 |
| `batch_search.py` | 批量跑 HeinOnline 检索式，汇总候选池（每条取前 10 条）。 |
| `batch_v2.py` | 批量检索 v2：宽检索式 + 超时跳过 + 失败重试。 |
| `caj2pdf.py` | 把已有 CAJ 的文献重新下成 PDF。 |
| `caj2pdf_v2.py` | CAJ → PDF：按篇名回知网重下 PDF，存回 CAJ 所在目录、同名。 |
| `categorize_scripts.py` | 把 cnki 工作目录的历史脚本按用途归档到毕业论文相关材料，并生成索引。 |
| `cdp.py` | 通过 CDP 控制本机 Chrome（调试端口 9222）。 |
| `chan_check.py` | 只验证「图书馆→导航→CNKI 机构入口」通道，不下载。 |
| `chan_check2.py` | 试非校园网访问入口1 这条通道，只验证不下载。 |
| `chan_check3.py` | 逐个试「校园网访问入口2 / 3」，只验证通道不下载。 |
| `cl_search.py` | CourtListener 搜索并列出结果链接。 |
| `cl_search2.py` | CourtListener 搜索并列出结果链接（带重试）。 |
| `core_after_verify.py` | CORE 验证后读取：若仍在验证页则重新导航到搜索页，再抓条目。 |
| `core_browser.py` | 新开标签用浏览器打开 CORE 搜索，看能否过反爬并读出条目。 |
| `core_fetch_test.py` | 在已过验证的 CORE 标签里用 fetch 取 PDF（带会话 cookie）。 |
| `core_pdf_retry.py` | 重试 CORE PDF：新开标签 → 判断验证状态 → 浏览器内 fetch 取 PDF。 |
| `core_pdf_test.py` | 测 CORE 的 /download/pdf/<id>.pdf 直链是否可下。 |
| `core_probe.py` | 探 CORE 搜索：结果条目与 PDF 可下载性。 |
| `core_work_probe.py` | 看 CORE 单篇 works 页里有没有 PDF 下载直链。 |
| `curl_debug.py` | 单条 curl 调试：打印返回码/stderr/长度。 |
| `curl_search.py` | 用 curl 抓 HeinOnline 检索页（绕开 requests 的连接问题）。 |
| `curl_test_multi.py` | 测多条检索式的响应情况（超时/条数）。 |
| `curl_test_typea.py` | 测标题检索 vs 全文检索的响应速度。 |
| `emerald_goto.py` | 用浏览器直接 goto PDF 地址，看能否拿到 application/pdf 响应。 |
| `emerald_test.py` | Emerald 下载验证：抓结果页 PDF 直链，用页面内 fetch 取第一篇并存盘。 |
| `emerald_which.py` | 探 Emerald：换几本不同刊的 PDF 试取，看学校订了哪几本。 |
| `emerald_why.py` | 看 Emerald PDF 直链实际返回了什么。 |
| `pdf_cdp.py` | 通用 CDP PDF 抓取：导航到指定 URL，拦截响应体写盘。 |
| `peek_pdf.py` |  |
| `peek_pdf2.py` |  |
| `peek_year.py` |  |
| `scan_opensource_3d.py` | 在开源许可类文献中检索"3D 模型 / 资产 / 网格"相关论述。 |

共 454 条。
