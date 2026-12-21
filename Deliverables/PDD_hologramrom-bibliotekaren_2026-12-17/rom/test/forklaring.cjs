// Tester for iterasjon 5. Bruk: node forklaring.cjs <url> <utmappe>
const { chromium } = require('playwright'); const fs = require('fs');
const [url, ut] = process.argv.slice(2); const res = {};
const ok = (n, b, d) => { res[n] = { bestått: b, detalj: d }; console.log(b ? 'GRØNN' : 'RØD  ', n, JSON.stringify(d)); };
const FORBUDT = ['kunnskap', 'galakse', 'redde', 'redder', 'tilstand', 'forsvar', 'beskytt', 'betyr', 'symbol', 'fiende', 'vinne'];
(async () => {
  const b = await chromium.launch({ channel: 'chrome' }); const ctx = await b.newContext({ viewport: { width: 1600, height: 900 } }); const p = await ctx.newPage();
  const feil = []; p.on('pageerror', e => feil.push(String(e)));
  await p.goto(url); await p.evaluate(() => localStorage.clear());
  const klar = async (q = 'ankomst=0') => { await p.goto(url + '?' + q); await p.waitForFunction(() => document.body.classList.contains('klar')); await p.waitForTimeout(800); };
  const les = () => p.evaluate(() => { const f = document.getElementById('forklaring'); return { tittel: f.querySelector('h2')?.textContent, kort: f.querySelector('.kort')?.textContent || null, mer: !!f.querySelector('details'), kollapset: f.dataset.kollapset === '1' }; });
  const pek = async id => { const xy = await p.evaluate(id => { const h = window.hologramrom; const c = h.holo.celler.get(id); const v = c.hud.getWorldPosition(new c.hud.position.constructor()); v.project(h.kamera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; }, id); await p.mouse.click(xy[0], xy[1]); await p.waitForTimeout(400); };
  // tittel per visning
  const t = {};
  await klar(); t.graf = await les();
  await p.click('#tema button:nth-child(2)'); await p.waitForTimeout(300); t.tema = await les(); await p.click('#tema button:nth-child(1)');
  await p.click('#m-bok'); await p.waitForFunction(() => /Book 23/.test(document.querySelector('#forklaring h2')?.textContent), null, { timeout: 15000 }).catch(() => {}); t.bok = await les();
  await p.click('#m-figur'); await p.waitForTimeout(800); t.figur = await les(); await p.click('#m-graf');
  await p.evaluate(() => localStorage.clear());
  await klar('ankomst=0&kamera=2.2,4.9,6.4,0,4.4,0'); await pek('conversation'); t.celle = await les();
  const setn = s => (s || '').split(/[.!?](\s|$)/).filter(x => x && x.trim()).length;
  const tittelOk = t.graf.tittel === 'Cellegrafen' && /^Tema: /.test(t.tema.tittel) && /Book 23/.test(t.bok.tittel) && t.figur.tittel === 'Figurer' && t.celle.tittel === 'ConversationCell';
  const kortOk = Object.values(t).every(x => x.kollapset || (x.kort && setn(x.kort) <= 2));
  ok('test.forklaring.tittel', tittelOk && kortOk && t.graf.mer, t);
  // kollaps etter fem visninger, og etter pek+snu+tema; kan åpnes igjen
  await p.evaluate(() => localStorage.clear());
  const kol = [];
  for (let i = 1; i <= 6; i++) { await klar(); kol.push((await les()).kollapset); }
  await p.click('#forklaring .vis'); const åpnet = !(await les()).kollapset;
  await p.evaluate(() => localStorage.setItem('hologramrom.forklaring', JSON.stringify({ visninger: 1, gjort: { pek: true, snu: true, tema: true } })));
  await klar(); const vant = (await les()).kollapset;
  const lager = await p.evaluate(() => Object.keys(localStorage));
  ok('test.forklaring.kollaps', JSON.stringify(kol) === '[false,false,false,false,false,true]' && åpnet && vant, { kol, åpnet, etterPekSnuTema: vant, lager });
  // kikkert nøytral: hele teksten i TEKST.kikkert og i boksen
  await p.evaluate(() => localStorage.clear());
  await klar('ankomst=0&kamera=1.5,2.2,4.5,0,4.0,-30'); await p.keyboard.press('Enter'); await p.waitForTimeout(1200);
  const k = await les(); const tekst = await p.evaluate(() => document.getElementById('forklaring').innerText.toLowerCase());
  const treff = FORBUDT.filter(o => tekst.includes(o));
  const over = await p.evaluate(() => { const r = document.getElementById('forklaring').getBoundingClientRect(); const e = document.elementFromPoint(r.left + 20, r.top + 20); return !!e?.closest('#forklaring'); });
  ok('test.forklaring.kikkert-noytral', k.tittel === 'Kikkert' && treff.length === 0 && over, { tittel: k.tittel, tekst, treff, synligOverMasken: over });
  await p.keyboard.press('Escape');
  // flater
  await klar('ankomst=0&kamera=2.2,4.9,6.4,0,4.4,0'); await pek('conversation');
  await p.click('.flateknapp[data-flate="Butler"]'); await p.waitForFunction(() => document.querySelector('#forhand img')?.naturalWidth > 0, null, { timeout: 15000 }).catch(() => {});
  const fh = await p.evaluate(() => { const f = document.getElementById('forhand'); return { åpen: !f.hidden, tittel: f.querySelector('h2')?.textContent, bilde: !!f.querySelector('img')?.naturalWidth, lenke: f.querySelector('a.knapp')?.href }; });
  const [fane] = await Promise.all([ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null), p.click('#forhand a.knapp')]);
  if (fane) await fane.waitForURL(/haven\.digipomps\.org/, { timeout: 15000 }).catch(() => {}); const faneUrl = fane?.url(); if (fane) await fane.close();
  await p.click('#forhand .lukk'); await p.click('.flateknapp[data-flate="Samtaler"]'); await p.waitForTimeout(300);
  const samt = await p.evaluate(() => { const f = document.getElementById('forhand'); return { tittel: f.querySelector('h2')?.textContent, ingenBilde: !!f.querySelector('.ingen-bilde'), lenke: f.querySelector('a.knapp')?.href }; });
  // Hver enkelt flate prøves i flater.cjs.
  ok('test.celleflate.flater', fh.åpen && fh.tittel === 'Butler' && fh.bilde && /min-butler/.test(fh.lenke || '') && /haven\.digipomps\.org/.test(faneUrl || '') && samt.tittel === 'Samtaler' && !samt.ingenBilde && /PersonalChatHub/.test(samt.lenke || ''), { fh, faneUrl, samt });
  ok('ingen sidefeil', feil.length === 0, feil.slice(0, 3));
  fs.writeFileSync(`${ut}/resultat-forklaring.json`, JSON.stringify(res, null, 1));
  await b.close(); process.exit(Object.values(res).every(r => r.bestått) ? 0 : 1);
})();
