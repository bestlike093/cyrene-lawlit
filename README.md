# LawLit · 法学文献采集器

把一份自己攒的法学论文采集脚本（454 个）收敛成一套可复用的小工具 + 一个 Cyrene 插件。

- **Python 包 `lawlit`**：来源注册表、检索计划、JSONL 台账、脱敏工具
- **Cyrene 插件 `lawlit`**：4 个工具 + 一个粉白弹窗（来源总览 / 台账统计 / 最近记录）

> 文档里不含 Cookie、账号、私有路径或机构信息；脚本清单见 [docs/INVENTORY.md](docs/INVENTORY.md)。

---

## 支持的来源

| id | 名称 | 引擎 | 登录 |
| --- | --- | --- | --- |
| `cnki` | 中国知网 CNKI | browser | 校园网 / 机构 IP；可筛 北大核心 / CSSCI / CSCD / SCI / EI |
| `heinonline` | HeinOnline | browser | 机构 IP / 学校订阅 |
| `lexis` | Lexis+ | browser | 机构账号 |
| `springer` | Springer Link | browser | 机构 IP / 学校订阅 |
| `oup` | Oxford Academic | browser | 机构 IP / 学校订阅 |
| `jipitec` | JIPITEC | http | 开放获取 |
| `open-access` | 判例 / 立法开放源 | http | 无需登录 |

`lawlit sources` 可直接看全部字段。

---

## 快速开始

```bash
# 1. 安装（在仓库根目录）
pip install -e .

# 2. 看来源
lawlit sources
lawlit sources --json

# 3. 生成检索计划（只生成 URL，不联网）
lawlit plan --source cnki --kw "虚拟数字人 著作权"
lawlit plan --source heinonline --source lexis --kw "digital twin copyright"

# 4. 记一条台账（done / failed / paid / planned）
lawlit add --source cnki --title "虚拟数字人著作权研究" --status downloaded

# 5. 台账统计
lawlit stats

# 6. 脱敏（管道或文件）
lawlit sanitize notes.txt
lawlit sanitize notes.txt --cookie-names-only   # 只看有哪些 Cookie 字段

# 7. 给插件 UI 的完整总览 JSON
lawlit overview
```

数据默认落在 `~/.lawlit/`（`data/` 台账、`pdf/` 文献），可用 `LAWLIT_HOME` 或 `--home` 改。

---

## Cyrene 插件

`plugin/` 目录就是可直接导入的插件：

```
plugin/
  manifest.json   # id: lawlit, version: 1.0.0
  index.cjs       # 4 个工具 + overview IPC + 弹窗
  ui.html         # 980×680 弹窗（粉白主题）
  sources.json    # 来源数据（由 lawlit sources --json 生成）
  icon.svg
```

### 安装

- **zip 导入**：Cyrene 聊天窗口 → 插件 → 右上角添加 → 选 `dist/lawlit-1.0.0.zip`
- **开发期**：把 `plugin/` 复制到 `%APPDATA%\Cyrene\plugins\lawlit\`（等价于 zip 导入）

装好后在插件面板点「启用」，再点「打开」就能看到弹窗。

### 注册的工具

| 工具 id | 作用 |
| --- | --- |
| `lawlit_sources` | 列出 7 个来源与登录要求 |
| `lawlit_plan` | 按关键词（+来源）生成检索 URL 列表 |
| `lawlit_stats` | 读台账统计 + 最近 10 条 |
| `lawlit_redact` | Cookie / token / 邮箱 / 私有路径 / 机构名脱敏 |

插件的统计读的是同一个数据目录：`LAWLIT_HOME`（若设置）或 `~/.lawlit` 下的 `data/*.jsonl`。
所以 `lawlit add` 写进去之后，弹窗里点「↻ 刷新」就能看到。

---

## 测试

```bash
python -m unittest discover -s tests -v     # 14 条 Python 测试（不联网）
node tests/plugin_smoke.cjs                 # 插件契约 + 4 个工具 + IPC
```

测试覆盖：来源 URL 生成、台账去重与统计、脱敏规则、CLI（sources / plan / overview）、
插件 `registerTool` 前缀规则、工具返回、IPC `overview`。

---

## 目录结构

```
lawlit/
  config.py        # 路径 / LAWLIT_HOME
  models.py        # Record + 标题归一化 + 去重 key
  ledger.py        # done/failed/paid/plan.jsonl
  sanitize.py      # 脱敏
  service.py       # build_overview()
  cli.py           # lawlit 命令
  sources/         # 7 个来源的注册（含检索 URL 模板）
docs/
  INVENTORY.md     # 454 个原始脚本的脱敏归类清单
  MULTI_AI.md      # 多 AI 协作记录
plugin/            # Cyrene 插件（即 zip 的根）
tests/
  test_smoke.py
  plugin_smoke.cjs
```

---

## 脱敏做了什么

`lawlit/sanitize.py` 里只做结构化识别，不做范围过大的猜测：

- `BDUSS=...` / `STOKEN=...` / `token=...` 等 Cookie 与令牌值 → `***`
- JSON 里的 `token: "..."` 字段 → `***`
- `?webEnc=...` / `?token=...` 等查询参数值 → `***`
- 32 位以上十六进制串 → `<HEX>`
- 邮箱 → `<EMAIL>`
- `C:\Users\<name>` → `<USER>`；`D:\…工作区` → `<WORKDIR>`
- 学校名 / 缩写 → `<ORG>`

`docs/INVENTORY.md` 的说明列和文件名已按同样规则处理（`auth_swupl.py` 写作 `auth_school.py`）。

---

## 边界与免责

- 只做检索计划、台账与脱敏；不绕过验证码、不破解付费墙。
- 各数据库使用条款与版权归其所有，请只在自己获得授权的范围内使用（校园网 / 机构订阅 / 开放获取）。
- 请求频率请自行控制（原脚本里的 1.5s 间隔、WAF 退避等经验已写在来源备注里）。

## License

MIT
