// Modulen i rommets grensesnitt, kjørt i Node med rommets egen three (Tools/Web) og falsk klokke.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const WEB = process.env.ROMSLAG_THREE || '/Users/kjetil/Documents/The Butterpop Collective/Vuo modules/ParticleGenerator/prototypes/ashen_arena/Tools/Web/node_modules/three/build/three.module.js';
const THREE = await import(WEB);
const { lagRomslag, lagKikkertModell } = await import('../romslag.mjs');

function kjor(sek, steg = 1 / 30) {
  const scene = new THREE.Scene();
  const kamera = new THREE.PerspectiveCamera(42, 16 / 9, 0.05, 1200);
  const slag = lagRomslag(THREE, scene, { kamera, sentrum: new THREE.Vector3(), plattformRadius: 12 });
  return { scene, slag, steg, sek };
}

test('test.romslag.modul: grensesnittet finnes og naerhet() øker fra 0 mot 1', () => {
  const { slag } = kjor();
  for (const f of ['oppdater', 'naerhet', 'settNaerhet', 'dispose']) assert.equal(typeof slag[f], 'function');
  slag.oppdater(0, 0); const n0 = slag.naerhet();
  slag.oppdater(0, 400); const n1 = slag.naerhet();
  slag.oppdater(0, 720); const n2 = slag.naerhet();
  assert.ok(n0 < 0.01 && n1 > n0 && n2 > 0.99, `${n0} ${n1} ${n2}`);
  slag.settNaerhet(0.3); assert.equal(slag.naerhet(), 0.3); slag.settNaerhet(null); assert.ok(slag.naerhet() > 0.99);
});

test('12 minutter med falsk klokke: synlige objekter mellom 60 og 180 m, glimt høyst 3/s, lagrene vokser ikke', () => {
  const { scene, slag } = kjor();
  const glimt = [];
  let maksBarn = 0, storeGlimt = 0;
  const v = new THREE.Vector3();
  for (let t = 0; t <= 720; t += 1 / 20) {
    const b = slag.oppdater(1 / 20, t);
    if (b) { glimt.push(t); if (b.styrke >= 1) storeGlimt++; }
    if (Math.abs(t % 30) < 1e-6 || Math.abs(t % 30 - 30) < 1e-6) {
      maksBarn = Math.max(maksBarn, slag.gruppe.children.length);
      for (const c of slag.gruppe.children) {
        if (!c.visible || c.type === 'Points') continue;
        c.getWorldPosition(v); const r = Math.hypot(v.x, v.z);
        if (c.type === 'Group') assert.ok(r >= 60 && r <= 180, `objekt ${r.toFixed(1)} m ved t=${t}`);
      }
    }
  }
  for (const t of glimt) assert.ok(glimt.filter((s) => s <= t && t - s < 1).length <= 3, `for mange glimt ved ${t}`);
  assert.ok(glimt.length > 10, 'nesten ingen glimt');
  assert.ok(storeGlimt >= 2, 'ingen store bomber ga glimt');
  assert.ok(maksBarn < 260, `for mange objekter: ${maksBarn}`);
  slag.dispose();
  assert.equal(scene.children.length, 0);
});

test('test.romslag.ingen-ord: ingen tekst lagt inn i siden, ingen tidtakere', () => {
  const src = readFileSync(new URL('../romslag.mjs', import.meta.url), 'utf8').split('\n').filter((l) => !l.trim().startsWith('//')).join('\n');
  assert.doesNotMatch(src, /setInterval|setTimeout|requestAnimationFrame/);
  assert.doesNotMatch(src, /textContent|innerText|CSS2DObject|TextGeometry|aria-label/);
  assert.doesNotMatch(src, /from ['"]three['"]/);
});

test('kikkertmodellen er rundt 1,3 m høy og står på y=0', () => {
  const k = lagKikkertModell(THREE);
  const box = new THREE.Box3().setFromObject(k);
  assert.ok(box.min.y > -0.01 && box.max.y > 1.2 && box.max.y < 1.5, JSON.stringify(box));
});

test('lytt(): rommet får hendelser til lyd, med type, styrke, avstand og retning, og kan slutte å lytte', () => {
  const { slag } = kjor();
  const fikk = [];
  const fjern = slag.lytt((h) => fikk.push(h));
  for (let t = 0; t <= 90; t += 1 / 20) slag.oppdater(1 / 20, t);
  const typer = new Set(fikk.map((h) => h.type));
  for (const k of ['salve', 'skjoldtreff', 'eksplosjon', 'nedskutt']) assert.ok(typer.has(k), `mangler ${k}`);
  assert.ok(typer.has('atombombe') || typer.has('antimateriebombe'));
  assert.ok(fikk.every((h) => h.avstand > 50 && Math.abs(Math.hypot(...h.retning) - 1) < 1e-6));
  const n = fikk.length; fjern();
  for (let t = 90; t <= 100; t += 1 / 20) slag.oppdater(1 / 20, t);
  assert.equal(fikk.length, n);
});
