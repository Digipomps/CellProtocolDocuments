// Rendrer kandidat-skjelettene gjennom CellScaffolds egen web-renderer i Chromium.
// Mal: ../../PDD_onskeliste-celle_2026-11-18/images/render.js
// Kjør: python3 gen_skeleton.py && WEB_SRC=<mappe> NODE_PATH=<node_modules med playwright> node render.js
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const SRC = process.env.WEB_SRC; if (!SRC) { console.error("WEB_SRC mangler"); process.exit(2); }
const SK = path.join(__dirname, "..", "skeleton"), IMG = __dirname, V = process.env.VERSION || "v1";
const WEB = { width: 1050, height: 760 }, APP = { width: 390, height: 844 };
const html = ["<!doctype html><html><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
  "<link rel=\"stylesheet\" href=\"/css/porthole-webo.css\"><link rel=\"stylesheet\" href=\"/css/themes/palazzo-sosial.css\"><style>main.canvas{background:transparent!important;box-shadow:none!important;border:0!important}body{margin:0;padding:12px;background:#f3dca1;font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;}</style>",
  "</head><body><main class=\"canvas product-view view-mode\"><div id=\"porthole-skeleton-root\" class=\"skeleton-host\"></div></main>",
  "<script src=\"/js/haven-localization.js\"></script><script src=\"/js/skeleton-runtime.js\"></script></body></html>"].join("");
async function open(b, viewport) {
  const page = await b.newPage({ viewport, deviceScaleFactor: 2 });
  await page.route("**/*", async (r) => {
    const u = new URL(r.request().url());
    if (u.pathname === "/") return r.fulfill({ contentType: "text/html", body: html });
    const m = { "/js/skeleton-runtime.js": "skeleton-runtime.js", "/js/haven-localization.js": "haven-localization.js", "/css/porthole-webo.css": "porthole-webo.css" }[u.pathname];
    if (m) return r.fulfill({ path: path.join(SRC, m), contentType: m.endsWith("css") ? "text/css" : "application/javascript" });
    if (u.pathname === "/css/themes/palazzo-sosial.css") return r.fulfill({ path: path.join(__dirname, "..", "theme", "Palazzo Sosial.css"), contentType: "text/css" });
    if (u.pathname.startsWith("/css/themes/palazzo/")) { const f = path.join(SRC, "themes", decodeURIComponent(u.pathname.slice("/css/themes/".length))); if (fs.existsSync(f)) return r.fulfill({ path: f }); }
    return r.abort();
  });
  await page.goto("http://etterinnlegg.kandidat.test/");
  await page.waitForFunction(() => Boolean(window.HavenSkeletonRuntime?.createRenderer));
  return page;
}
async function mount(page, skeleton, state, viewport) {
  await page.evaluate(({ skeleton, state, viewport }) => {
    window.__actions = [];
    const root = document.getElementById("porthole-skeleton-root"); root.innerHTML = "";
    window.__renderer = window.HavenSkeletonRuntime.createRenderer({ rootElement: root, skeleton,
      onAction: async (keypath, payload) => { window.__actions.push({ keypath, payload }); return { status: "ok" }; } });
    if (window.__renderer.setLayoutContext) window.__renderer.setLayoutContext({ availableWidth: viewport.width - 56, availableHeight: viewport.height,
      capabilities: viewport.width < 700 ? ["touch"] : ["pointer", "hover", "keyboard", "drag"] });
    window.__renderer.update(state);
  }, { skeleton, state, viewport });
  await page.waitForTimeout(150);
}
const load = (f) => JSON.parse(fs.readFileSync(path.join(SK, f), "utf8"));
(async () => {
  const b = await chromium.launch({channel: "chrome"}); const report = {};
  for (const [cfgName, st] of load("manifest.json")) {
    const cfg = load(cfgName + ".cellconfiguration.json"), state = load(`state-${st}.json`);
    for (const [label, viewport] of [["web", WEB], ["app", APP]]) {
      const page = await open(b, viewport); const errors = [];
      page.on("pageerror", (e) => errors.push(String(e)));
      page.on("console", (m) => { if (m.type() === "warning" || m.type() === "error") errors.push(m.type() + ": " + m.text()); });
      await mount(page, cfg.skeleton, state, viewport);
      const name = `${st}-${label}`, file = path.join(IMG, `${name}-${V}.png`);
      await page.screenshot({ path: file, fullPage: true });
      const dom = await page.evaluate(() => ({
        unsupported: Array.from(document.querySelectorAll("[data-skeleton-error]")).map((e) => e.textContent),
        buttons: Array.from(document.querySelectorAll("button")).filter((e) => e.offsetParent !== null).map((e) => e.textContent.trim()),
        overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth, height: document.documentElement.scrollHeight }));
      // Oppførsel: trykk hver synlige knapp én gang og noter hva cellen får.
      let actions = [];
      if (label === "web") {
        const n = await page.locator("button:visible").count();
        for (let i = 0; i < n; i++) { try { await page.locator("button:visible").nth(i).click({ timeout: 800 }); } catch (e) { errors.push("klikk " + i + ": " + String(e).slice(0, 80)); } }
        actions = await page.evaluate(() => window.__actions);
      }
      report[name] = { file: path.basename(file), config: cfgName, state: `state-${st}.json`, viewport, errors, dom, actions };
      console.log("ok", name, "unsupported", dom.unsupported.length, "overflowX", dom.overflowX, "h", dom.height, "knapper", dom.buttons.length, "handlinger", actions.length, errors.slice(0, 2).join(" | "));
      await page.close();
    }
  }
  fs.writeFileSync(path.join(IMG, "render-report.json"), JSON.stringify(report, null, 2));
  await b.close();
})().catch((e) => { console.error(e); process.exit(1); });
