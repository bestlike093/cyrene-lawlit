# 多 AI 协作记录

这次把法学文献采集脚本收敛成 LawLit 时，用了几个模型各做一段。

## 分工

| 角色 | 谁 | 做了什么 |
| --- | --- | --- |
| 主力 / 整合 | 昔涟（主 Agent） | 清点 454 个脚本、归类、脱敏规则、`lawlit` 包、台账、测试、插件 `index.cjs`、README |
| 前端 | Kimi（`kimi-code/k3.1-pro`，经 `cli-toolbox_kimi_chat`） | 按数据形状设计弹窗：粉白主题、统计卡、来源卡、搜索、最近记录、空状态、Electron IPC 兜底 |

## 前端交接说明

给 Kimi 的输入是插件 `overview` IPC 的返回结构：

```json
{
  "app": "lawlit", "version": "1.0.0",
  "sources": [{ "id", "name", "homepage", "login", "engine", "notes", "search_template", "filters", "open_access" }],
  "stats": { "counts": {"downloaded","failed","paid","planned","total"}, "by_source": {}, "updated": "", "data_dir": "" },
  "recent": [{ "source", "title", "status", "year", "venue", "added" }]
}
```

Kimi 交回来的 `ui.html` 特点：

- 980×680，`body{width:980px;height:680px}`，与 BrowserWindow `useContentSize:true` 对齐
- `require("electron").ipcRenderer.invoke("plugin:lawlit:overview")`，catch 后落回内嵌 DEMO，不白屏
- 统计 4 卡（已下载 / 失败 / 付费 / 计划中）+ 数据目录一行
- 来源区两列网格，带 engine 标签（浏览器 / HTTP）、开放获取 / 需登录标签、filters 小芯片、搜索框
- 最近记录最多 10 条，状态色：downloaded 绿 / failed 红 / paid 橙 / planned 紫
- 无外链资源

整合时的改动：

1. 第一版 32K 字符，改成精简版（约 7.8K），保留全部功能
2. DEMO 数据改为空壳（`sources: []`），避免演示来源和真实来源表对不上
3. 与 `plugin/index.cjs` 的 IPC 通道名对齐为 `plugin:lawlit:overview`

## 审阅要点（给后续维护者）

- 来源 URL 模板只保留原脚本里验证过的：CNKI `kns.cnki.net/kns8s/defaultresult`、
  Hein `HOL/LuceneSearch`、Lexis `plus.lexis.com/search/`、Springer `link.springer.com/search`。
  OUP / JIPITEC 没有可可靠拼出的搜索模板，就留空（`search_url: null`），不编造。
- 脱敏只做结构化规则：不把「token」「cookie」这类普通单词一律删掉，避免破坏可读文本。
- 台账去重用「来源 + 归一化标题」的 sha1 前 16 位，标题空白/大小写/标点差异视为同一篇。
