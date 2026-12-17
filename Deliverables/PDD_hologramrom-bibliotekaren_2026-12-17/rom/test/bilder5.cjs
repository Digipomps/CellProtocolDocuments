// G1-GUI-bilder for iterasjon 5. Bruk: node bilder5.cjs <url> <utmappe>
const { chromium } = require('playwright');
(async () => {
  const [url, ut] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome' });
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const feil = []; p.on('pageerror', e => feil.push(String(e)));
  const klar = async q => { await p.goto(url + '?' + q); await p.waitForFunction(() => document.body.classList.contains('klar')); await p.waitForTimeout(2500); };
  const pek = async id => { const xy = await p.evaluate(id => { const h = window.hologramrom; const c = h.holo.celler.get(id); const v = c.hud.getWorldPosition(new c.hud.position.constructor()); v.project(h.kamera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; }, id); await p.mouse.click(xy[0], xy[1]); await p.waitForTimeout(600); };
  await p.goto(url); await p.evaluate(() => localStorage.clear());
  await klar('ankomst=0'); await p.click('#forklaring details summary'); await p.waitForTimeout(300);
  await p.screenshot({ path: `${ut}/forklaring-graf-v1.png` });
  await klar('ankomst=0&kamera=2.2,4.9,6.4,0,4.4,0'); await pek('conversation');
  await p.screenshot({ path: `${ut}/forklaring-celle-v1.png` });
  await p.click('.flateknapp[data-flate="Butler"]').catch(async () => { await p.click('.flateknapp'); }); await p.waitForTimeout(800);
  await p.screenshot({ path: `${ut}/flate-forhandsvisning-v1.png` });
  await p.evaluate(() => { localStorage.setItem('hologramrom.forklaring', JSON.stringify({ visninger: 6, gjort: {} })); });
  await klar('ankomst=0'); await p.screenshot({ path: `${ut}/forklaring-kollapset-v1.png` });
  await klar('ankomst=0&kamera=1.5,2.2,4.5,0,4.0,-30'); await p.keyboard.press('Enter'); await p.waitForTimeout(2000);
  await p.screenshot({ path: `${ut}/forklaring-kikkert-v1.png` });
  console.log(JSON.stringify({ feil }));
  await b.close();
})();
