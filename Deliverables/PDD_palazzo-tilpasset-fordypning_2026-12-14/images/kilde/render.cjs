// Rendrer kandidatflatene med Palazzos egen tegner (palazzo-visitt.js fra PZ origin/main 7ddebdb), uten server.
// WEB_SRC = mappe med Public-filene (visitt/index.html, css/, js/). Bruk: node render.cjs
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const HER = __dirname, WEB = process.env.WEB_SRC, UT = path.join(HER, "..");
const FLATER = path.join(HER, "flater");
const manifest = JSON.parse(fs.readFileSync(path.join(FLATER, "manifest.json")));
const types = { ".html": "text/html", ".css": "text/css", ".js": "application/javascript" };
(async () => {
  const browser = await chromium.launch({ channel: "chrome" });
  const rapport = [];
  const bare = process.env.FLATER ? process.env.FLATER.split(",") : null;
  for (const { flate } of manifest.flater.filter(f => !bare || bare.includes(f.flate))) {
    for (const [bredde, merke] of [[400, "mobil"], [1024, "skjerm"]]) {
      const data = fs.readFileSync(path.join(FLATER, flate + ".json"));
      const page = await browser.newPage({ viewport: { width: bredde, height: 900 }, deviceScaleFactor: 2 });
      const handlinger = [];
      await page.route("http://palazzo.test/**", async route => {
        const u = new URL(route.request().url());
        if (u.pathname === "/visitt/flate") return route.fulfill({ contentType: "application/json", body: data });
        if (u.pathname === "/visitt/handling") { handlinger.push(JSON.parse(route.request().postData())); return route.fulfill({ contentType: "application/json", body: data }); }
        let p = u.pathname === "/visitt/" ? "/visitt/index.html" : u.pathname;
        const fil = path.join(WEB, p);
        if (fs.existsSync(fil)) return route.fulfill({ contentType: types[path.extname(fil)] || "text/plain", body: fs.readFileSync(fil) });
        return route.fulfill({ status: 404, body: "" });
      });
      const feil = [];
      page.on("pageerror", e => feil.push(String(e)));
      await page.goto("http://palazzo.test/visitt/");
      await page.waitForFunction(() => document.querySelector("#surface").children.length > 0, null, { timeout: 5000 });
      const knapper = await page.$$eval("#surface button", bs => bs.map(b => ({ tekst: b.textContent, av: b.disabled })));
      const fil = path.join(UT, `${flate}-${merke}-v1.png`);
      await page.screenshot({ path: fil, fullPage: true });
      // trykk første aktive knapp for å vise hvilken handling den sender
      const forste = await page.$("#surface button:not([disabled])");
      if (forste) { await forste.click(); await page.waitForTimeout(150); }
      rapport.push({ flate, merke, fil: path.basename(fil), knapper, handling_ved_forste_trykk: handlinger[0] || null, feil });
      await page.close();
    }
  }
  fs.writeFileSync(path.join(HER, "render-rapport.json"), JSON.stringify(rapport, null, 1));
  await browser.close();
  console.log(rapport.map(r => `${r.fil}: ${r.knapper.length} knapper, feil ${r.feil.length}`).join("\n"));
})();
