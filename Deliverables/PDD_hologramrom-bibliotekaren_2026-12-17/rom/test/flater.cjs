// Prøver forhåndsvisningen av HVER flate i student-grafen, fra den ekte knappen i celleflaten.
// Bruk: node flater.cjs <url> <utmappe>. Rød hvis én flate mangler bilde, bildetekst, eller både adresse og grunn.
const { chromium } = require('playwright'); const fs = require('fs');
const [url, ut] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ channel: 'chrome' }); const p = await (await b.newContext({ viewport: { width: 1600, height: 900 } })).newPage();
  const feil = []; p.on('pageerror', e => feil.push(String(e)));
  await p.goto(url + '?ankomst=0'); await p.waitForFunction(() => document.body.classList.contains('klar'));
  const noder = (await p.evaluate(async () => (await (await fetch('data/graf.student.json')).json()).noder)).filter(n => n.flater?.length);
  const rader = [];
  for (const n of noder) for (const flate of n.flater) {
    await p.evaluate(id => window.hologramrom.flate.vis(id), n.id);
    await p.click(`.flateknapp[data-flate="${flate}"]`);
    await p.waitForFunction(() => { const i = document.querySelector('#forhand img'); return !i || i.complete; });
    const r = await p.evaluate(() => { const f = document.getElementById('forhand'), i = f.querySelector('img'), k = f.getBoundingClientRect(); return { åpen: !f.hidden, tittel: f.querySelector('h2')?.textContent, bilde: i?.naturalWidth || 0, tekst: f.querySelector('.merknad')?.textContent, lenke: f.querySelector('a.knapp')?.href || null, mål: f.querySelector('a.knapp')?.target || null, iSkjermen: k.top >= 0 && k.bottom <= innerHeight }; });
    const ok = r.åpen && r.tittel === flate && r.bilde > 400 && r.iSkjermen && /202\d|Tegning/.test(r.tekst) && (r.lenke ? r.mål === '_blank' : /ikke/.test(r.tekst));
    await p.screenshot({ path: `${ut}/flate-${n.id}-${flate.replace(/\W+/g, '_')}.png` });
    await p.click('#forhand .lukk'); rader.push({ celle: n.id, flate, ok, ...r }); console.log(ok ? 'GRØNN' : 'RØD  ', n.id, flate, JSON.stringify(r));
  }
  const alt = rader.length > 0 && rader.every(r => r.ok) && !feil.length; console.log(alt ? 'ALT GRØNT' : 'RØDT', rader.length, 'knapper, sidefeil', feil.length);
  fs.writeFileSync(`${ut}/resultat-flater.json`, JSON.stringify(rader, null, 1)); await b.close(); process.exit(alt ? 0 : 1);
})();
