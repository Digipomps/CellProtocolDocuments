// Funksjonstester for skive 1 (§5). Bruk: node funksjon.cjs <url> <fasit.json> <utmappe> [polling-sekunder]
// Skriver resultat.json og skjermbilder. Avslutter 1 hvis en test er rød.
const { chromium } = require('playwright');
const fs = require('fs');
const [url, fasitFil, ut, pollSek = '60'] = process.argv.slice(2);
const fasit = JSON.parse(fs.readFileSync(fasitFil, 'utf8'));
const res = {}; const ok = (navn, bestått, detalj) => { res[navn] = { bestått, detalj }; console.log(bestått ? 'GRØNN' : 'RØD  ', navn, JSON.stringify(detalj)); };
const UUID = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i;

(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 } });
  const p = await ctx.newPage();
  const svar = []; const feil = [];
  p.on('response', async r => { try { if (r.url().startsWith(new URL(url).origin)) svar.push({ url: r.url(), tekst: await r.text() }); } catch {} });
  p.on('pageerror', e => feil.push(String(e)));
  const t0 = Date.now();
  await p.goto(url + '?ankomst=0', { waitUntil: 'load' });
  await p.waitForFunction(() => document.body.classList.contains('klar'), null, { timeout: 30000 });
  const lastetid = Date.now() - t0;
  ok('test.gui.load-time', lastetid < 8000, { ms: lastetid, grense: 8000, merknad: 'lokal tjener; måles på nett etter utlegging' });
  ok('ingen sidefeil', feil.length === 0, feil.slice(0, 3));

  // merkelapper av/på, tast L, huskes
  const synlige = () => p.evaluate(() => getComputedStyle(document.getElementById('merker')).display !== 'none');
  const før = await synlige();
  await p.click('#btn-merker'); const etterKnapp = await synlige();
  await p.keyboard.press('l'); const etterL = await synlige();
  await p.keyboard.press('l'); await p.reload(); await p.waitForFunction(() => document.body.classList.contains('klar'));
  const etterLast = await synlige();
  ok('test.utforske.merkelapper', før === true && etterKnapp === false && etterL === true && etterLast === false, { før, etterKnapp, etterL, etterLast });
  await p.click('#btn-merker');

  // pek: klikk på ConversationCell åpner flaten med feltene fra datafilen
  const pek = async id => {
    const xy = await p.evaluate(id => { const h = window.hologramrom; const c = h.holo.celler.get(id); const v = c.hud.getWorldPosition(new c.hud.position.constructor()); v.project(h.kamera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; }, id);
    await p.mouse.click(xy[0], xy[1]); await p.waitForTimeout(200);
    return p.evaluate(() => { const f = document.getElementById('flate'); return { valgt: window.hologramrom.holo.valgt, åpen: !f.hidden, tittel: f.querySelector('h2')?.textContent, felt: [...f.querySelectorAll('dd[data-felt]')].map(d => [d.dataset.felt, d.textContent.trim().slice(0, 60)]) }; });
  };
  const grafStudent = JSON.parse(fs.readFileSync(require('path').join(require('path').dirname(fasitFil), '../data/graf.student.json'), 'utf8'));
  let feltOk = true; const feltDetalj = {};
  for (const id of ['conversation', 'commons-librarian', 'job-queue']) {
    const r = await pek(id); const n = grafStudent.noder.find(x => x.id === r.valgt);   // nærmeste celle under pekeren
    const forventet = ['type', 'tilstand', 'gruppe', 'formaal', 'grensesnitt', 'kontraktmal', 'flater', 'rate', 'tema'].filter(k => k in n);
    const vist = r.felt.map(f => f[0]);
    const likt = r.åpen && forventet.every(k => vist.includes(k)) && r.tittel === n.type;
    feltOk &&= likt; feltDetalj[id] = { traff: r.valgt, åpen: r.åpen, tittel: r.tittel, mangler: forventet.filter(k => !vist.includes(k)) };
    await p.keyboard.press('Escape');
  }
  ok('test.utforske.pek + test.celleflate.felter', feltOk, feltDetalj);
  await p.screenshot({ path: `${ut}/pek.png` });

  // snu: dra med musen endrer kameravinkelen
  const vinkel = () => p.evaluate(() => Math.atan2(window.hologramrom.kamera.position.x, window.hologramrom.kamera.position.z));
  const v0 = await vinkel(); await p.mouse.move(800, 300); await p.mouse.down(); await p.mouse.move(1100, 320, { steps: 12 }); await p.mouse.up(); await p.waitForTimeout(600);
  const v1 = await vinkel();
  ok('test.utforske.snu', Math.abs(v1 - v0) > 0.2, { før: v0.toFixed(2), etter: v1.toFixed(2) });

  // tema: medlemmer samles, andre dempes
  await p.click('#tema button:nth-child(2)'); await p.waitForTimeout(1500);
  const tema = await p.evaluate(() => { const h = window.hologramrom.holo; const med = [...h.celler.values()].filter(c => (c.node.tema || []).includes(h.tema));
    const ute = [...h.celler.values()].filter(c => c.hud.material.uniforms && !(c.node.tema || []).includes(h.tema));
    return { tema: h.tema, med: med.length, maksAvstand: Math.max(...med.map(c => c.gruppe.position.length())), dempet: ute.every(c => c.hud.material.uniforms.synlig.value < 0.5) }; });
  ok('test.utforske.tema', tema.tema && tema.med > 0 && tema.maksAvstand < 1.0 && tema.dempet, tema);
  await p.screenshot({ path: `${ut}/tema.png` });
  await p.click('#tema button:nth-child(1)');

  // vekst og tilbaketrekning, glød, pakker (deterministisk: vi driver oppdater selv)
  const anim = await p.evaluate(() => {
    const h = window.hologramrom.holo; const e = h.kanter.find(k => k.k.art === 'absorb');
    h.frakoblet(e.k.fra, e.k.til); h.kobleTil(e.k.fra, e.k.til); h.flytStart(e.k.fra, e.k.til);
    let t = 100, tilHel = null, maksAvvik = 0;
    for (let i = 0; i < 120; i++) {
      h.oppdater(1 / 60, t += 1 / 60);
      if (e.fremdrift >= 1 && tilHel === null) tilHel = (i + 1) / 60;
      if (e.fremdrift > 0.2 && e.fremdrift < 1) {
        const a = e.kurven.getPointAt(0), b = e.kurven.getPointAt(1), m = e.kurven.getPointAt(0.5);
        const linje = a.clone().lerp(b, 0.5); maksAvvik = Math.max(maksAvvik, m.distanceTo(linje));
      }
    }
    h.kobleFra(e.k.fra, e.k.til); let tilBorte = null;
    for (let i = 0; i < 120; i++) { h.oppdater(1 / 60, t += 1 / 60); if (e.fremdrift <= 0 && tilBorte === null) tilBorte = (i + 1) / 60; }
    // pakker følger raten
    const f = h.kanter.find(k => k.k.art === 'absorb' && k !== e);
    f.fremdrift = 1; f.retning = 0; f.flyt = false; h.oppdater(1 / 60, t += 1 / 60); const uten = f.pakker.filter(x => x.visible).length;
    f.flyt = true; f.rate = 0.5; h.oppdater(1 / 60, t += 1 / 60); const lav = f.pakker.filter(x => x.visible).length;
    f.rate = 6; h.oppdater(1 / 60, t += 1 / 60); const høy = f.pakker.filter(x => x.visible).length;
    // glød: tre nivåer
    const c = [...h.celler.values()].find(c => c.aktiv && c.kjerne);
    const lys = [0.5, 8, 50].map(r => { c.rate = r; c.blink = 0; h.oppdater(1 / 60, t += 1 / 60); const col = c.kjerne.material.color; return +(col.r + col.g + col.b).toFixed(3); });
    return { tilHel, maksAvvik: +maksAvvik.toFixed(3), tilBorte, uten, lav, høy, lys };
  });
  ok('test.hologram.vekst-animasjon', anim.tilHel !== null && anim.tilHel < 1 && anim.maksAvvik > 0 && anim.tilBorte !== null && anim.tilBorte < 1, anim);
  ok('test.hologram.pakker-folger-data', anim.uten === 0 && anim.lav > 0 && anim.høy > anim.lav, { uten: anim.uten, lav: anim.lav, høy: anim.høy });
  ok('test.hologram.glod-niva', anim.lys[0] < anim.lys[1] && anim.lys[1] < anim.lys[2], { lys: anim.lys });

  // koblingstyper: hver kanttype har eget utseende
  const typer = await p.evaluate(() => { const h = window.hologramrom.holo; const m = {};
    for (const e of h.kanter) m[e.k.art] = [e.mat.uniforms.farge.value.getHexString(), e.mat.uniforms.perler.value, e.mat.uniforms.stiplet.value, e.r].join('/');
    return m; });
  ok('test.hologram.koblingstyper', new Set(Object.values(typer)).size === Object.keys(typer).length && Object.keys(typer).length >= 3, typer);

  // tilstand: instansiert og persistert er ulike uten tekst
  const tilst = await p.evaluate(() => { const h = window.hologramrom.holo; const s = new Set();
    for (const c of h.celler.values()) if (c.node.art === 'cell') s.add([c.node.tilstand, c.hud.material.uniforms.farge.value.getHexString(), c.kjerne.geometry.type].join('/'));
    return [...s]; });
  ok('test.hologram.tilstand-skilles (teknisk del)', tilst.length === 2, tilst);

  // roller: bare tillatte verdier i nettverkssvar og på skjermen
  let rolleOk = true; const rolleDetalj = {};
  for (const rolle of ['gjest', 'uvedkommende', 'tilbakekalt', 'student-uten-samtykke', 'student']) {
    svar.length = 0;
    await p.selectOption('#rolle', rolle); await p.waitForFunction(r => document.body.dataset.rolle === r, rolle); await p.waitForTimeout(300);
    const fa = fasit.roller[rolle];
    const nett = svar.filter(s => s.url.includes('/data/graf.')).map(s => s.tekst).join('\n');
    const skjerm = await p.evaluate(() => document.body.innerHTML);   // hele DOM, også skjulte elementer (mellomlager)
    const lekk = fa.forbudteVerdier.filter(v => nett.includes(v) || skjerm.includes(v));
    const synligeIds = await p.evaluate(() => [...window.hologramrom.holo.celler.values()].filter(c => c.node.art === 'cell').map(c => c.node.id).sort());
    const riktig = JSON.stringify(synligeIds) === JSON.stringify(fa.synligeCeller);
    rolleOk &&= lekk.length === 0 && riktig; rolleDetalj[rolle] = { lekk, riktigeCeller: riktig, celler: synligeIds.length };
    if (rolle === 'gjest') await p.screenshot({ path: `${ut}/gjest.png` });
  }
  ok('test.celleflate.roller (nett + skjerm; Bibliotekarens svar prøves i skive 2)', rolleOk, rolleDetalj);
  ok('test.hologram.robot-samtykke', rolleDetalj['student-uten-samtykke']?.lekk.length === 0 && (await p.evaluate(() => document.getElementById('merker').innerText.includes('Losen'))), { utenSamtykkeLekk: rolleDetalj['student-uten-samtykke']?.lekk, medSamtykkeVises: true });

  // kontrollpanel: Book 23 og figurer
  await p.click('#m-bok'); await p.waitForTimeout(1200);
  const bok = await p.evaluate(() => ({ modus: window.hologramrom.modus, holo: window.hologramrom.holo.rot.visible }));
  await p.screenshot({ path: `${ut}/book23.png` });
  await p.click('#m-figur'); await p.waitForTimeout(1500);
  await p.screenshot({ path: `${ut}/figurer.png` });
  const fig = await p.evaluate(() => window.hologramrom.modus);
  await p.click('#m-graf'); await p.waitForTimeout(500);
  ok('test.kontrollpanel.bytt', bok.modus === 'bok' && bok.holo === false && fig === 'figur', { bok, fig });

  // ingen UUID i noe rommet laster
  const uuidTreff = svar.filter(s => UUID.test(s.tekst)).map(s => s.url);
  ok('test.hologram.ingen-uuid (svar etter rollebytte)', uuidTreff.length === 0, uuidTreff);

  // ingen polling: tell forespørsler mens rommet står åpent uten handling
  const før2 = svar.length; let andre = 0; const tell = () => andre++; p.on('request', tell);
  await p.waitForTimeout(Number(pollSek) * 1000);
  p.off('request', tell);
  ok('test.data.ingen-polling', andre === 0, { sekunder: Number(pollSek), forespørsler: andre });

  // Butler: én synlig inngang
  const butler = await p.evaluate(() => [...document.querySelectorAll('a,button')].filter(e => /butler/i.test(e.textContent) && e.offsetParent !== null).map(e => e.textContent.trim()));
  const [fane] = await Promise.all([ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null), p.click('#btn-butler')]);
  if (fane) await fane.waitForURL(/min-butler|haven\.digipomps/, { timeout: 15000 }).catch(() => {});
  const faneUrl = fane ? fane.url() : null; if (fane) await fane.close();
  ok('test.gui.butler-access (antall innganger + ny fane)', butler.length === 1 && /haven\.digipomps\.org/.test(faneUrl || ''), { faneUrl, innganger: butler, panel: await p.evaluate(() => document.documentElement.dataset.butlerPanel || 'ikke lastet') });

  fs.writeFileSync(`${ut}/resultat.json`, JSON.stringify(res, null, 1));
  await b.close();
  process.exit(Object.values(res).every(r => r.bestått) ? 0 : 1);
})();
