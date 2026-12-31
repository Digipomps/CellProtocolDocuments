// Test av lyd: brytere, lagring, at blink gir lyd, og at av betyr stille. Bruk: node lyd.cjs <url> <utmappe>
const { chromium } = require('playwright'); const fs = require('fs');
const [url, ut] = process.argv.slice(2); const res = {};
const ok = (n, b, d) => { res[n] = { bestått: b, detalj: d }; console.log(b ? 'GRØNN' : 'RØD  ', n, JSON.stringify(d)); };
(async () => {
  const b = await chromium.launch({ channel: 'chrome', args: ['--autoplay-policy=user-gesture-required'] });
  const p = await (await b.newContext({ viewport: { width: 1600, height: 900 } })).newPage();
  const feil = []; p.on('pageerror', e => feil.push(String(e)));
  await p.addInitScript(() => { window.__blink = []; });
  await p.goto(url + '?ankomst=0'); await p.waitForFunction(() => document.body.classList.contains('klar'));
  const før = await p.evaluate(() => window.hologramromLyd.ctx?.state || 'ingen');
  await p.mouse.click(30, 450); await p.waitForTimeout(300);
  // tell blink og lydnivå i 20 s
  await p.evaluate(() => { const l = window.hologramromLyd; const o = l.hendelse.bind(l); l.hendelse = h => { window.__blink.push([h.type, +h.styrke.toFixed(2), Math.round(h.avstand)]); o(h); };
    const a = l.ctx.createAnalyser(); a.fftSize = 2048; l.ut.connect(a); window.__nivå = () => { const d = new Float32Array(a.fftSize); a.getFloatTimeDomainData(d); return Math.sqrt(d.reduce((x, y) => x + y * y, 0) / d.length); }; });
  await p.waitForTimeout(4000); const nivåPå = await p.evaluate(() => window.__nivå());
  await p.waitForTimeout(16000);
  const blink = await p.evaluate(() => window.__blink); const tilstand = await p.evaluate(() => window.hologramromLyd.ctx.state);
  ok('test.lyd.start-etter-handling', før === 'ingen' && tilstand === 'running' && nivåPå > 0.001, { før, etter: tilstand, nivåPå: +nivåPå.toFixed(4) });
  ok('test.lyd.drønn-fra-slaget', blink.length > 0, { blinkPå20s: blink.length, typer: [...new Set(blink.map(x => x[0]))], utvalg: blink.slice(0, 8) });
  await p.click('#btn-musikk'); await p.click('#btn-effekter'); await p.waitForTimeout(3500);
  const nivåAv = await p.evaluate(() => window.__nivå()); const knapper = await p.evaluate(() => [document.getElementById('btn-musikk').textContent, document.getElementById('btn-effekter').textContent]);
  await p.reload(); await p.waitForFunction(() => document.body.classList.contains('klar'));
  const husket = await p.evaluate(() => [window.hologramromLyd.musikk, window.hologramromLyd.effekter, document.getElementById('btn-musikk').textContent]);
  ok('test.lyd.kan-slaas-av', nivåAv < 0.0005 && knapper[0] === 'Musikk: av' && knapper[1] === 'Drønn og skudd: av' && husket[0] === false && husket[1] === false, { nivåAv: +nivåAv.toFixed(5), knapper, etterOmlasting: husket });
  await p.keyboard.press('m'); const m = await p.evaluate(() => window.hologramromLyd.musikk);
  ok('test.lyd.taster', m === true, { musikkEtterM: m });
  ok('ingen sidefeil', feil.length === 0, feil.slice(0, 3));
  fs.mkdirSync(ut, { recursive: true }); fs.writeFileSync(`${ut}/resultat-lyd.json`, JSON.stringify(res, null, 1));
  await b.close(); process.exit(Object.values(res).every(r => r.bestått) ? 0 : 1);
})();
