"use strict";
/**
 * 插件冒烟测试：模拟 Cyrene 的 ctx，验证 registerTool / registerIpc 契约与 4 个工具的返回。
 * 运行：node tests/plugin_smoke.cjs
 */
const assert = require("node:assert");
const path = require("node:path");

const plugin = require(path.join(__dirname, "..", "plugin", "index.cjs"));

(async () => {
  const tools = new Map();
  const ipcs = new Map();
  const ctx = {
    registerTool(t) {
      assert.ok(t.id.startsWith("lawlit_"), `工具 id 必须以 lawlit_ 开头: ${t.id}`);
      tools.set(t.id, t);
    },
    registerIpc(channel, fn) {
      ipcs.set(channel, fn);
    },
    log() {},
  };

  await plugin.register(ctx);

  for (const id of ["lawlit_sources", "lawlit_plan", "lawlit_stats", "lawlit_redact"]) {
    assert.ok(tools.has(id), `缺少工具: ${id}`);
  }
  assert.ok(ipcs.has("overview"), "缺少 overview IPC");

  const sources = JSON.parse(await tools.get("lawlit_sources").execute({}));
  assert.strictEqual(sources.length, 7, "应该是 7 个来源");

  const plan = JSON.parse(
    await tools.get("lawlit_plan").execute({ keyword: "虚拟数字人 著作权", sources: "cnki" })
  );
  assert.strictEqual(plan.length, 1);
  assert.ok(plan[0].search_url.includes("kns.cnki.net"), "知网检索 URL 应含 kns.cnki.net");

  const stats = JSON.parse(await tools.get("lawlit_stats").execute({}));
  assert.ok(stats.stats && typeof stats.stats.counts.total === "number");
  assert.ok(typeof stats.stats.data_dir === "string");

  const redacted = await tools.get("lawlit_redact").execute({
    text: "BDUSS=abc123; STOKEN=999; 西南政法大学 D:\\昔涟工作区\\cnki",
  });
  assert.ok(!redacted.includes("abc123"), "BDUSS 值应被脱敏");
  assert.ok(!redacted.includes("西南政法大学"), "学校名应被脱敏");

  const overview = ipcs.get("overview")();
  assert.strictEqual(overview.app, "lawlit");
  assert.strictEqual(overview.sources.length, 7);
  assert.ok(overview.stats && overview.stats.counts);

  await plugin.unregister();
  console.log("plugin smoke OK —", tools.size, "tools,", ipcs.size, "ipc");
})().catch((err) => {
  console.error("plugin smoke FAILED:", err);
  process.exit(1);
});
