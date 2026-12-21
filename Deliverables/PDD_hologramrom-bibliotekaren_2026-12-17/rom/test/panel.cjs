// Kontrollpanelet kan minimeres; liten skjerm starter minimert. Bruk: node panel.cjs <url> <utmappe>
const { chromium, devices } = require('playwright'); const fs = require('fs');
const [url, ut] = process.argv.slice(2); const res = {};
const ok = (n, b, d) => { res[n] = { bestått: b, detalj: d }; console.log(b ? 'GRØNN' : 'RØD  ', n, JSON.stringify(d)); };
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const ctx = await b.newContext({ ...devices['iPhone 15'] }); const p = await ctx.newPage();
  const feil = []; p.on('pageerror', e => feil.push(String(e)));
  await p.goto(url + '?ankomst=0'); await p.waitForFunction(() => document.body.classList.contains('klar')); await p.waitForTimeout(800);
  const h = () => p.evaluate(() => Math.round(document.querySelector('nav.panel').getBoundingClientRect().height));
  const liten = await h(); await p.screenshot({ path: `${ut}/panel-mobil-minimert.png` });
  await p.tap('#btn-panel'); await p.waitForTimeout(300); const stor = await h(); await p.screenshot({ path: `${ut}/panel-mobil-apen.png` });
  await p.reload(); await p.waitForFunction(() => document.body.classList.contains('klar')); const husket = await h();
  await p.tap('#btn-panel'); await p.waitForTimeout(200); const igjen = await h();
  ok('test.panel.minimer-mobil', liten < 70 && stor > 200 && husket > 200 && igjen < 70, { minimertPx: liten, åpenPx: stor, etterOmlasting: husket, minimertIgjen: igjen, skjermhøyde: 664 });
  const d = await (await b.newContext({ viewport: { width: 1600, height: 900 } })).newPage();
  await d.goto(url + '?ankomst=0'); await d.waitForFunction(() => document.body.classList.contains('klar'));
  const åpenDesktop = await d.evaluate(() => !document.querySelector('nav.panel').classList.contains('liten'));
  ok('test.panel.desktop-aapen', åpenDesktop, { åpenDesktop });
  ok('ingen sidefeil', feil.length === 0, feil.slice(0, 3));
  fs.writeFileSync(`${ut}/resultat-panel.json`, JSON.stringify(res, null, 1)); await b.close(); process.exit(Object.values(res).every(r => r.bestått) ? 0 : 1);
})();
