// Tester avledet fra formålstreet (FORMAALSSPEC §5), kjørt med falsk klokke: tiden er et tall.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  naerhet, avstand, lagFlaater, skipVed, vinkelMotStedet, hendelser, vrakListe, vrakVed,
  begrensGlimt, ROMSONE, YTTERGRENSE, STOR_BOMBE_MIN_AVSTAND, VARIGHET_TIL_NAERMEST,
} from '../romslag-sim.mjs';

const SEED = 7;
const T = VARIGHET_TIL_NAERMEST;   // 12 min

test('test.romslag.avstand-faller: avstanden faller jevnt fra ca. 150 til ca. 90 m, aldri under 60', () => {
  let forrige = Infinity;
  for (let t = 0; t <= T + 120; t++) {
    const d = avstand(naerhet(t));
    assert.ok(d <= forrige + 1e-9, `avstanden økte ved t=${t}`);
    assert.ok(d >= ROMSONE, `under 60 m ved t=${t}`);
    forrige = d;
  }
  assert.ok(Math.abs(avstand(naerhet(0)) - 150) < 1);
  assert.ok(Math.abs(avstand(naerhet(T)) - 90) < 1);
});

test('test.romslag.storrelser: to flåter og minst tre størrelsesklasser', () => {
  const skip = lagFlaater(SEED);
  const klasser = new Set(skip.map((s) => s.klasse));
  for (const k of ['jager', 'fregatt']) assert.ok(klasser.has(k));
  assert.ok(klasser.has('slagskip') || klasser.has('moderskip'));
  assert.deepEqual([...new Set(skip.map((s) => s.flaate))].sort(), ['A', 'B']);
  const store = skip.filter((s) => s.lengde >= 50), mellom = skip.filter((s) => s.lengde >= 8 && s.lengde <= 15), sma = skip.filter((s) => s.lengde <= 2);
  assert.ok(store.length && mellom.length && sma.length);
});

test('alle skip holder seg mellom 60 og 180 m hele tiden', () => {
  const skip = lagFlaater(SEED);
  for (let t = 0; t <= T + 120; t += 2) for (const s of skip) {
    const { pos } = skipVed(s, t);
    const rh = Math.hypot(pos[0], pos[2]);
    assert.ok(rh >= ROMSONE, `skip ${s.id} innenfor 60 m ved t=${t}`);
    assert.ok(rh <= YTTERGRENSE, `skip ${s.id} utenfor 180 m ved t=${t}`);
  }
});

test('test.romslag.vaapentyper: stråler, salver og store bomber på 12 min, høyst én stor per 90 s', () => {
  const skip = lagFlaater(SEED);
  const h = hendelser(SEED, skip, 0, T);
  const typer = new Set(h.map((x) => x.type));
  for (const k of ['straale', 'salve', 'eksplosjon']) assert.ok(typer.has(k), `mangler ${k}`);
  const store = h.filter((x) => x.type === 'atombombe' || x.type === 'antimateriebombe');
  assert.ok(store.length >= 2, 'for få store bomber');
  for (let i = 1; i < store.length; i++) assert.ok(store[i].t - store[i - 1].t >= STOR_BOMBE_MIN_AVSTAND);
});

test('hendelser er bestemt av frø og tid (samme svar uansett hvordan intervallet deles)', () => {
  const skip = lagFlaater(SEED);
  const hel = hendelser(SEED, skip, 100, 160);
  const delt = [...hendelser(SEED, skip, 100, 130), ...hendelser(SEED, skip, 130, 160)];
  assert.deepEqual(delt, hel);
});

test('test.romslag.baner-mot-stedet: banene peker mot plattformen innen 30° mer enn halve tiden', () => {
  const skip = lagFlaater(SEED);
  let mot = 0, alle = 0;
  for (let t = 0; t <= T; t += 3) for (const s of skip) { alle++; if (vinkelMotStedet(s, t) <= 30) mot++; }
  assert.ok(mot / alle > 0.5, `bare ${(100 * mot / alle).toFixed(0)} %`);
});

test('test.romslag.vrak: vrak av ulik form og størrelse driver forbi, roterer, aldri innenfor 60 m', () => {
  const v = vrakListe(SEED, T);
  assert.ok(v.length >= 12, `bare ${v.length} vrak`);
  assert.equal(new Set(v.map((x) => x.formFro)).size, v.length, 'to vrak er like');
  assert.ok(new Set(v.map((x) => x.form)).size >= 5);
  assert.ok(Math.max(...v.map((x) => x.storrelse)) / Math.min(...v.map((x) => x.storrelse)) > 3);
  const tidlig = v.filter((x) => x.start < 240).length, sent = v.filter((x) => x.start > T - 240).length;
  assert.ok(sent > tidlig, 'vrak skal komme oftere når slaget er nær');
  for (const x of v) {
    assert.ok(x.spinn.every((w) => w !== 0));
    for (let u = 0; u <= x.varighet; u += 1) {
      const p = vrakVed(x, x.start + u);
      const rh = Math.hypot(p.pos[0], p.pos[2]);
      assert.ok(rh >= ROMSONE && rh <= YTTERGRENSE);
    }
  }
});

test('test.romslag.glimt: høyst tre glimt per sekund, også i den travleste perioden', () => {
  const skip = lagFlaater(SEED);
  const h = hendelser(SEED, skip, 0, T);
  // legg inn en kunstig klynge for å prøve begrenseren
  const klynge = Array.from({ length: 10 }, (_, i) => ({ t: 300 + i * 0.05, type: 'eksplosjon', styrke: 0.5 }));
  const g = begrensGlimt([...h, ...klynge].sort((a, b) => a.t - b.t));
  for (const x of g) assert.ok(g.filter((y) => y.t <= x.t && x.t - y.t < 1).length <= 3);
});

test('test.romslag.redusert-bevegelse: ingen store glimt', () => {
  const skip = lagFlaater(SEED);
  const g = begrensGlimt(hendelser(SEED, skip, 0, T), { redusertBevegelse: true });
  assert.equal(g.filter((x) => x.stor).length, 0);
  assert.ok(g.every((x) => x.styrke <= 0.3));
});

test('test.romslag.ingen-polling: ingen tidtakere eller egne løkker i modulen', () => {
  const src = readFileSync(new URL('../romslag-sim.mjs', import.meta.url), 'utf8')
    .split('\n').filter((l) => !l.trim().startsWith('//')).join('\n');
  assert.doesNotMatch(src, /setInterval|setTimeout|requestAnimationFrame/);
});

test('test.romslag.synlig-tidlig: i første minutt skjer det en stor bombe, et skip skytes ned og det er minst 3 stråler i sekundet', () => {
  const skip = lagFlaater(SEED);
  const h = hendelser(SEED, skip, 0, 60);
  assert.ok(h.some((x) => x.type === 'nedskutt'), 'ingen nedskutt');
  assert.ok(h.some((x) => x.type === 'atombombe' || x.type === 'antimateriebombe'), 'ingen stor bombe');
  assert.ok(h.filter((x) => x.type === 'straale').length >= 180);
});

test('test.romslag.om-stedet: angriperne skyter mot stedet (skjoldtreff) fra første halvminutt, oftere når de er nær', () => {
  const skip = lagFlaater(SEED);
  const tidlig = hendelser(SEED, skip, 0, 60).filter((x) => x.type === 'skjoldtreff');
  const sent = hendelser(SEED, skip, T - 60, T).filter((x) => x.type === 'skjoldtreff');
  assert.ok(tidlig.length >= 20 && tidlig[0].t < 30, `tidlig ${tidlig.length}`);
  assert.ok(sent.length > tidlig.length * 1.5);
  assert.ok(tidlig.every((h) => skip[h.fra].flaate === 'B'));
});
