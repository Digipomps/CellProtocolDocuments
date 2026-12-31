// Skjermbilder og konsollfeil fra rommet. Bruk: node skjerm.cjs <url> <utmappe> [navn=spørring ...]
const { chromium } = require('playwright');
(async () => {
  const [url, ut, ...vis] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=metal', '--enable-gpu'] });
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  const feil = []; p.on('console', m => { if (m.type() === 'error') feil.push(m.text()); }); p.on('pageerror', e => feil.push(String(e)));
  for (const v of vis) {
    const i = v.indexOf('='); const navn = v.slice(0, i), q = v.slice(i + 1);
    await p.goto(url + '?' + (q || ''), { waitUntil: 'load' });
    await p.waitForFunction(() => document.body.classList.contains('klar'), null, { timeout: 30000 }).catch(() => feil.push(navn + ': ikke klar'));
    await p.waitForTimeout(2500);
    await p.screenshot({ path: `${ut}/${navn}.png` });
    console.log('bilde', navn);
  }
  console.log('feil:', feil.length ? feil.slice(0, 10).join('\n  ') : 0);
  await b.close();
})();
