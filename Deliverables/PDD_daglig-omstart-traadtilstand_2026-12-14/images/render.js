// Rendrer kandidat-skjelettet for lista «Føniks» med CellScaffolds EGEN web-renderer
// (Public/js/skeleton-runtime.js + Public/css/porthole-webo.css + Public/js/haven-localization.js
// fra origin/main, og temaet Public/css/developer-workbench.css fra gren claude/jobbkort-20261202;
// md5 i README.md) i installert Google Chrome. Ingen piksel er tegnet for hånd.
// Mal: ../../PDD_onskeliste-celle_2026-11-18/images/render.js
// Kjør: python3 gen_skeleton.py && WEB_SRC=<mappe med de fire filene> NODE_PATH=<node_modules med playwright> node render.js
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const SRC = process.env.WEB_SRC;
if (!SRC) { console.error("WEB_SRC mangler"); process.exit(2); }
const SK = path.join(__dirname, "..", "skeleton");
const IMG = __dirname;
const V = process.env.VERSION || "v1";
const WEB = { width: 1500, height: 900 };

function harnessHTML() {
  return [
    "<!doctype html><html><head><meta charset=\"utf-8\">",
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
    "<title>Føniks — kandidat</title>",
    "<link rel=\"stylesheet\" href=\"/css/porthole-webo.css\">",
    "<link rel=\"stylesheet\" href=\"/css/developer-workbench.css\">",
    "<style>body{margin:0;background:#fff;font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;}</style>",
    "</head><body><main class=\"canvas product-view view-mode\">",
    "<div id=\"porthole-skeleton-root\" class=\"skeleton-host\" data-workbench-theme=\"light\"></div></main>",
    "<script src=\"/js/haven-localization.js\"></script>",
    "<script src=\"/js/skeleton-runtime.js\"></script></body></html>",
  ].join("");
}

async function route(page) {
  const files = {
    "/js/skeleton-runtime.js": ["skeleton-runtime.js", "application/javascript"],
    "/js/haven-localization.js": ["haven-localization.js", "application/javascript"],
    "/css/porthole-webo.css": ["porthole-webo.css", "text/css"],
    "/css/developer-workbench.css": ["developer-workbench.css", "text/css"],
  };
  await page.route("**/*", async (r) => {
    const u = new URL(r.request().url());
    if (u.pathname === "/") return r.fulfill({ contentType: "text/html", body: harnessHTML() });
    const f = files[u.pathname];
    if (f) return r.fulfill({ path: path.join(SRC, f[0]), contentType: f[1] });
    return r.abort();
  });
}

const load = (f) => JSON.parse(fs.readFileSync(path.join(SK, f), "utf8"));

async function open(b, cfg, state) {
  const page = await b.newPage({ viewport: WEB, deviceScaleFactor: 2, colorScheme: "light" });
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("console", (m) => { if (m.type() === "warning" || m.type() === "error") errors.push(m.type() + ": " + m.text()); });
  await route(page);
  await page.goto("http://foniks.kandidat.test/");
  await page.waitForFunction(() => Boolean(window.HavenSkeletonRuntime?.createRenderer));
  await page.evaluate(({ skeleton, state, viewport }) => {
    window.__actions = [];
    const root = document.getElementById("porthole-skeleton-root");
    window.__renderer = window.HavenSkeletonRuntime.createRenderer({
      rootElement: root,
      skeleton,
      onAction: async (keypath, payload, meta) => { window.__actions.push({ keypath, payload }); return { status: "ok" }; },
    });
    if (window.__renderer.setLayoutContext) {
      window.__renderer.setLayoutContext({ availableWidth: viewport.width - 32, availableHeight: viewport.height,
        capabilities: ["pointer", "hover", "keyboard", "drag"] });
    }
    window.__renderer.update(state);
  }, { skeleton: cfg.skeleton, state, viewport: WEB });
  await page.waitForTimeout(200);
  return { page, errors };
}

(async () => {
  const b = await chromium.launch({ channel: "chrome" });
  const cfg = load("foniks-utviklerbenk.cellconfiguration.json");
  const report = {};
  for (const name of ["utviklerbenk-tom", "utviklerbenk-fylt", "utviklerbenk-ukjent"]) {
    const { page, errors } = await open(b, cfg, load(`state-${name}.json`));
    const file = path.join(IMG, `${name}-${V}.png`);
    await page.locator("#porthole-skeleton-root").screenshot({ path: file });
    const dom = await page.evaluate(() => ({
      unsupported: Array.from(document.querySelectorAll("[data-skeleton-error]")).map((e) => e.textContent),
      buttons: Array.from(document.querySelectorAll("button")).filter((e) => e.offsetParent !== null).map((e) => e.textContent.trim()),
      overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      height: document.documentElement.scrollHeight,
      clipped: Array.from(document.querySelectorAll(".style-role-job-agent-waiting")).filter((e) => e.scrollHeight > e.clientHeight + 1).map((e) => e.textContent),
    }));
    report[name] = { file: path.basename(file), state: `state-${name}.json`, viewport: WEB, errors, dom };
    console.log("ok", name, JSON.stringify(dom), errors.slice(0, 3));
    await page.close();
  }

  // Oppførselsprøve: hva sender hver knapp til cellen?
  const { page } = await open(b, cfg, load("state-utviklerbenk-fylt.json"));
  const click = async (label) => { await page.locator("button:visible", { hasText: label }).first().click(); };
  await click("eks-b001");
  await click("Åpne overleveringen");
  await click("Vis kilde");
  await click("Agenter");
  await click("Butler");
  report.behaviour = await page.evaluate(() => window.__actions);
  await page.close();
  fs.writeFileSync(path.join(IMG, "render-report.json"), JSON.stringify(report, null, 2) + "\n");
  console.log("behaviour", JSON.stringify(report.behaviour));
  await b.close();
})().catch((e) => { console.error(e); process.exit(1); });
