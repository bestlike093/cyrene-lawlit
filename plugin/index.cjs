"use strict";

const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const PLUGIN_ID = "lawlit";
const VERSION = "1.0.0";
const SOURCES_FILE = path.join(__dirname, "sources.json");
const STATUS_FILES = {
  downloaded: "done.jsonl",
  failed: "failed.jsonl",
  paid: "paid.jsonl",
  planned: "plan.jsonl",
};

let win = null;

function loadSources() {
  try {
    const raw = fs.readFileSync(SOURCES_FILE, "utf8");
    const data = JSON.parse(raw);
    return Array.isArray(data) ? data : [];
  } catch {
    return [];
  }
}

function dataDir() {
  const home = (process.env.LAWLIT_HOME || "").trim();
  if (home) return path.join(home, "data");
  return path.join(os.homedir(), ".lawlit", "data");
}

function readJsonl(filePath) {
  let text = "";
  try {
    text = fs.readFileSync(filePath, "utf8");
  } catch {
    return [];
  }
  const rows = [];
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      const row = JSON.parse(trimmed);
      if (row && typeof row === "object") rows.push(row);
    } catch {
      // 跳过坏行，不影响其余记录
    }
  }
  return rows;
}

function collectRecords() {
  const dir = dataDir();
  const rows = [];
  for (const [status, file] of Object.entries(STATUS_FILES)) {
    for (const row of readJsonl(path.join(dir, file))) {
      rows.push(Object.assign({ status }, row));
    }
  }
  rows.sort((a, b) => (Number(b.added) || 0) - (Number(a.added) || 0));
  return { rows, dir };
}

function nowText() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
}

function buildOverview() {
  const { rows, dir } = collectRecords();
  const counts = { downloaded: 0, failed: 0, paid: 0, planned: 0, total: rows.length };
  const bySource = {};
  for (const row of rows) {
    if (Object.prototype.hasOwnProperty.call(counts, row.status)) counts[row.status] += 1;
    const src = String(row.source || "unknown");
    bySource[src] = (bySource[src] || 0) + 1;
  }
  return {
    app: PLUGIN_ID,
    version: VERSION,
    sources: loadSources(),
    stats: { counts, by_source: bySource, updated: nowText(), data_dir: dir },
    recent: rows.slice(0, 30),
  };
}

const REDACT_RULES = [
  [/\b(BDUSS|STOKEN|PTOKEN|SUBP|SUB|SU|SESSIONID|SESSION|TOKEN|ACCESS_TOKEN|REFRESH_TOKEN|AUTH|PASSWORD|PASSWD|PWD|SECRET|APIKEY|API_KEY|X-CSRF-TOKEN|CSRF|SIGNATURE|SIGN)\s*=\s*([^\s;,'"&]+)/gi, "$1=***"],
  [/([?&](?:webenc|token|key|sig|sign|auth|ticket)=)[^&#\s]+/gi, "$1***"],
  [/\b[a-fA-F0-9]{32,}\b/g, "<HEX>"],
  [/\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g, "<EMAIL>"],
  [/[A-Za-z]:\\Users\\[^\\\s"']+/g, "<USER>"],
  [/[A-Za-z]:\\(?:[^\s"']*?(?:工作区|学习区))/g, "<WORKDIR>"],
  [/西南政法大学|西政|swupl/gi, "<ORG>"],
];

function redactText(input) {
  let out = String(input == null ? "" : input);
  for (const [re, rep] of REDACT_RULES) out = out.replace(re, rep);
  return out;
}

function planFor(keyword, sourceIds) {
  const all = loadSources();
  const wanted = sourceIds && sourceIds.length ? sourceIds : null;
  const picked = all.filter((s) => !wanted || wanted.includes(s.id));
  return picked.map((s) => {
    let url = null;
    if (s.search_template) {
      const kw = encodeURIComponent(keyword);
      const kwp = encodeURIComponent(keyword).replace(/%20/g, "+");
      url = s.search_template.replace(/\{kwp\}/g, kwp).replace(/\{kw\}/g, kw);
    }
    return {
      source: s.id,
      name: s.name,
      keyword,
      search_url: url,
      login: s.login,
      engine: s.engine,
    };
  });
}

module.exports = {
  async register(ctx) {
    ctx.registerTool({
      id: "lawlit_sources",
      name: "列出法学文献来源",
      description:
        "列出 LawLit 收录的法学期刊/文献来源（知网、HeinOnline、Lexis+、Springer、OUP、JIPITEC、开放获取），包含是否需要机构登录、引擎类型与筛选器。用户问『有哪些法学文献数据库』『知网怎么配』时使用。",
      enabled: true,
      risk: "safe",
      effectKind: "read",
      inputSchema: { type: "object", properties: {}, required: [] },
      async execute() {
        return JSON.stringify(loadSources(), null, 2);
      },
    });

    ctx.registerTool({
      id: "lawlit_plan",
      name: "生成法学文献检索计划",
      description:
        "为法学期刊检索生成检索计划：给定关键词（keyword）和可选来源（sources，逗号分隔，如 cnki,heinonline），返回每个来源的检索 URL 与登录要求。仅生成计划，不联网抓取。",
      enabled: true,
      risk: "safe",
      effectKind: "read",
      inputSchema: {
        type: "object",
        properties: {
          keyword: { type: "string", description: "检索关键词，例如：虚拟数字人 著作权" },
          sources: { type: "string", description: "可选，逗号分隔的来源 id；缺省为全部来源" },
        },
        required: ["keyword"],
      },
      async execute(args) {
        const keyword = String(args && args.keyword ? args.keyword : "").trim();
        if (!keyword) return JSON.stringify({ error: "keyword 不能为空" });
        const ids = String(args.sources || "")
          .split(",")
          .map((s) => s.trim())
          .filter(Boolean);
        return JSON.stringify(planFor(keyword, ids), null, 2);
      },
    });

    ctx.registerTool({
      id: "lawlit_stats",
      name: "查看法学文献台账统计",
      description:
        "读取 LawLit 台账（~/.lawlit/data 下的 done/failed/paid/plan.jsonl），统计已下载、失败、付费、计划中的数量与各来源分布，并返回最近记录。用户问『法学文献下了多少』『还有哪些失败』时使用。",
      enabled: true,
      risk: "safe",
      effectKind: "read",
      inputSchema: { type: "object", properties: {}, required: [] },
      async execute() {
        const o = buildOverview();
        return JSON.stringify({ stats: o.stats, recent: o.recent.slice(0, 10) }, null, 2);
      },
    });

    ctx.registerTool({
      id: "lawlit_redact",
      name: "脱敏文本",
      description:
        "对一段文本做脱敏：把 Cookie（BDUSS/SUB/STOKEN 等）、token、长十六进制串、邮箱、Windows 用户路径、学校名替换成占位符。用户要把抓取日志/脚本片段发给别人看之前使用。",
      enabled: true,
      risk: "safe",
      effectKind: "read",
      inputSchema: {
        type: "object",
        properties: { text: { type: "string", description: "要脱敏的文本" } },
        required: ["text"],
      },
      async execute(args) {
        return redactText(args && args.text);
      },
    });

    ctx.registerIpc("overview", () => buildOverview());

    ctx.log(`lawlit 插件已注册（${loadSources().length} 个来源）`);
  },

  async open() {
    if (win && !win.isDestroyed()) {
      win.focus();
      return;
    }
    const { BrowserWindow } = require("electron");
    win = new BrowserWindow({
      width: 980,
      height: 680,
      useContentSize: true,
      autoHideMenuBar: true,
      backgroundColor: "#fff7fa",
      title: "法学文献采集器 · LawLit",
      webPreferences: { nodeIntegration: true, contextIsolation: false },
    });
    win.on("closed", () => {
      win = null;
    });
    await win.loadFile(path.join(__dirname, "ui.html"));
  },

  async unregister() {
    if (win && !win.isDestroyed()) win.close();
    win = null;
  },
};
