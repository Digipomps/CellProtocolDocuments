// Bildesett av den kjørende siden (skive 1). Bruk: node bilder.cjs <url> <utmappe>
const { chromium } = require('playwright');
(async () => {
  const [url, ut] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome' });
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  const klar = async q => { await p.goto(url + '?' + q); await p.waitForFunction(() => document.body.classList.contains('klar')); await p.waitForTimeout(2500); };
  const skudd = n => p.screenshot({ path: `${ut}/${n}.png` });
  const pek = async id => { const xy = await p.evaluate(id => { const h = window.hologramrom; const c = h.holo.celler.get(id); const v = c.hud.getWorldPosition(new c.hud.position.constructor()); v.project(h.kamera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; }, id); await p.mouse.click(xy[0], xy[1]); await p.waitForTimeout(600); };
  await p.goto(url); await p.waitForFunction(() => document.body.classList.contains('klar')); await p.waitForTimeout(700); await skudd('rom-ankomst-v2');                                   // på vei gjennom portalen
  await klar('ankomst=0'); await skudd('rom-hologram-v2');
  await klar('ankomst=0&kamera=2.2,4.9,6.4,0,4.4,0'); await pek('conversation'); await skudd('rom-celleflate-v2');
  await klar('ankomst=0'); await p.click('#tema button:nth-child(2)'); await p.waitForTimeout(2000); await skudd('rom-tema-v2');
  await klar('ankomst=0'); await p.click('#btn-merker'); await p.waitForTimeout(500); await skudd('rom-merkelapper-av-v2'); await p.click('#btn-merker');
  await klar('ankomst=0&rolle=gjest'); await skudd('rom-gjest-v2');
  await klar('ankomst=0&kamera=3.5,5.2,9,0,4.3,0'); await p.click('#m-bok'); await p.waitForTimeout(2500); await skudd('rom-book23-v2');
  await klar('ankomst=0&kamera=0,4.5,8.8,0,4.3,0'); await p.click('#m-figur'); await p.waitForTimeout(2500);
  const xy = await p.evaluate(() => { const h = window.hologramrom; return null; });
  await skudd('rom-figurer-v2');
  await klar('ankomst=0&kamera=-1.5,1.7,-8.6,0,0.6,0'); await skudd('rom-plattform-v2');
  await b.close();
})();
