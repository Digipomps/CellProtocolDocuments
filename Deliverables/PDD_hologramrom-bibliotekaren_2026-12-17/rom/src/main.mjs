import { Lyd } from './lyd.mjs';
// Hologramrommet hos Bibliotekaren. Alt animeres fra én requestAnimationFrame-løkke.
// Data lastes én gang (per valgt rolle). Ingen tidtakere, ingen gjentatte nettkall.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { CSS2DRenderer, CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
import { lagHimmel, lagDybde, lagPlattform, PORTAL_Z, HOLO_Y } from './plattform.mjs';
import { Hologram } from './hologram.mjs';
import { Avspiller } from './avspilling.mjs';
import { Celleflate } from './celleflate.mjs';
import { Boken } from './boken.mjs';
import { Samtale } from './samtale.mjs';
import { Forklaring } from './forklaring.mjs';
import * as romslag from 'romslag';
import TEKS from './teksturer.mjs';

const $ = id => document.getElementById(id);
const sp = new URLSearchParams(location.search);
const redusert = matchMedia('(prefers-reduced-motion: reduce)').matches;

const renderer = new THREE.WebGLRenderer({ canvas: $('lerret'), antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5));
renderer.setSize(innerWidth, innerHeight);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.9;
const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x2a2634, 0.0035);
const kamera = new THREE.PerspectiveCamera(42, innerWidth / innerHeight, 0.05, 1200);

const merker = new CSS2DRenderer(); merker.setSize(innerWidth, innerHeight);
merker.domElement.id = 'merker'; document.body.appendChild(merker.domElement);

scene.add(new THREE.HemisphereLight(0xffd6b8, 0x101820, 0.7));
const sol = new THREE.DirectionalLight(0xffd2a8, 1.6); sol.position.set(-30, 18, 25); scene.add(sol);
const holoLys = new THREE.PointLight(0x7fe8ff, 2.5, 12, 1.6); holoLys.position.set(0, HOLO_Y, 0); scene.add(holoLys);
const blinkLys = new THREE.PointLight(0xffffff, 0, 60, 1.2); blinkLys.position.set(0, 12, 0); scene.add(blinkLys);

const himmel = lagHimmel(scene);
const dybde = lagDybde(scene);
const plattform = await lagPlattform(scene, TEKS);
const holo = new Hologram(scene, { y: HOLO_Y, skala: 1.45 });
const boken = new Boken(scene, { y: HOLO_Y });

const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, kamera));
const bloom = new UnrealBloomPass(new THREE.Vector2(innerWidth / 2, innerHeight / 2), 0.55, 0.45, 0.82);
composer.addPass(bloom); composer.addPass(new OutputPass());

const styring = new OrbitControls(kamera, renderer.domElement);
styring.target.set(0, HOLO_Y, 0); styring.enableDamping = true; styring.dampingFactor = 0.08;
styring.minDistance = 3.2; styring.maxDistance = 22; styring.maxPolarAngle = Math.PI * 0.62;
styring.enabled = false;

// ---- merkelapper (test.utforske.merkelapper): én knapp og tasten L, valget huskes ----
let visMerker = true;
try { visMerker = localStorage.getItem('hologramrom.merkelapper') !== 'av'; } catch {}
function settMerker(v) {
  visMerker = v; merker.domElement.style.display = v ? '' : 'none';
  $('btn-merker').setAttribute('aria-pressed', String(v)); $('btn-merker').textContent = v ? 'Merkelapper: på' : 'Merkelapper: av';
  try { localStorage.setItem('hologramrom.merkelapper', v ? 'på' : 'av'); } catch {}
}
$('btn-merker').onclick = () => settMerker(!visMerker);
// døren hjem: huset ligger på librarian.haven.nexus, også når rommet vises fra haven.digipomps.org
$('hjem').href = location.hostname === 'librarian.haven.nexus' ? '/' : 'https://librarian.haven.nexus/';
// Kontrollpanelet kan minimeres (Kjetil 18.12: tar for mye plass på liten skjerm). Liten skjerm starter minimert; valget huskes.
const panel = document.querySelector('nav.panel');
const settPanel = åpen => { panel.classList.toggle('liten', !åpen); $('btn-panel').setAttribute('aria-expanded', String(åpen)); $('btn-panel').textContent = åpen ? '▾ Skjul' : '▴ Kontroller'; try { localStorage.setItem('hologramrom.panel', åpen ? 'åpen' : 'liten'); } catch {} };
{ const lagret = (() => { try { return localStorage.getItem('hologramrom.panel'); } catch { return null; } })(); settPanel(lagret ? lagret === 'åpen' : !matchMedia('(max-width: 700px)').matches); }
$('btn-panel').onclick = () => settPanel(panel.classList.contains('liten'));
const lyd = new Lyd(); lyd.redusert = redusert; window.hologramromLyd = lyd;
const visLyd = () => { for (const [id, v, n] of [['btn-musikk', lyd.musikk, 'Musikk'], ['btn-effekter', lyd.effekter, 'Drønn og skudd']]) { $(id).setAttribute('aria-pressed', String(v)); $(id).textContent = n + (v ? ': på' : ': av'); } };
visLyd();
$('btn-musikk').onclick = () => { lyd.start(); lyd.settMusikk(!lyd.musikk); visLyd(); };
$('btn-effekter').onclick = () => { lyd.start(); lyd.settEffekter(!lyd.effekter); visLyd(); };
// lyd kan bare starte etter en handling fra brukeren
addEventListener('pointerdown', () => lyd.start(), { once: true }); addEventListener('keydown', () => lyd.start(), { once: true });

function merkelapp(tekst, klasse, forelder, y = 0.32) {
  const d = document.createElement('div'); d.className = 'merke ' + klasse; d.textContent = tekst;
  const o = new CSS2DObject(d); o.position.set(0, y, 0); forelder.add(o); return o;
}
function lagMerker() {
  for (const c of holo.celler.values()) {
    const n = c.node;
    if (n.art === 'cell') merkelapp(n.type || n.id, n.tilstand === 'persistert' ? 'persistert' : 'celle', c.gruppe);
    else merkelapp(n.persona || 'identitet (skjult)', n.persona ? 'persona' : 'identitet', c.gruppe, 0.2);
  }
  for (const g of holo.grupper.values()) {
    const u = g.userData;
    if (u.art === 'tjener') merkelapp(u.navn, 'tjener', g, g.geometry.parameters.radius + 0.1);
    if (u.art === 'tjeneste') merkelapp(`${u.navn} · ${u.kontainer}`, 'tjeneste', g, -0.95);
  }
}

// Merkelapper som dekker en nærmere merkelapp skjules (grådig, nærmeste først).
const _v = new THREE.Vector3();
function ryddMerker() {
  const liste = [];
  scene.traverseVisible(o => { if (o.isCSS2DObject && o.element.classList.contains('merke')) liste.push(o); });
  const plassert = [];
  for (const o of liste) { o.getWorldPosition(_v); o.userData.avstand = _v.distanceTo(kamera.position); }
  liste.sort((a, b) => (b.element.classList.contains('tjener') - a.element.classList.contains('tjener')) || a.userData.avstand - b.userData.avstand);
  for (const o of liste) {
    const el = o.element;
    if (el.style.visibility === 'hidden' && el.dataset.modus === 'av') continue;
    o.getWorldPosition(_v).project(kamera);
    const w = (el._b ??= el.offsetWidth || 80), h = 16;
    const x = (_v.x + 1) / 2 * innerWidth, y = (1 - _v.y) / 2 * innerHeight;
    const r = [x - w / 2, y - h / 2, x + w / 2, y + h / 2];
    const kolliderer = _v.z > 1 || plassert.some(p => r[0] < p[2] && r[2] > p[0] && r[1] < p[3] && r[3] > p[1]);
    el.style.opacity = kolliderer ? '0' : String(Math.max(0.45, Math.min(1, 9 / o.userData.avstand)));
    if (!kolliderer) plassert.push(r);
  }
}

// ---- roller (simulerte i skive 1); hver rolle har sin egen datafil ----
const avspiller = new Avspiller(holo);
const flate = new Celleflate($('flate'));
const samtale = new Samtale($('samtale'));
const forklaring = new Forklaring($('forklaring'), $('forhand'), await (await fetch('data/flater.json')).json());
flate.vedFlate = navn => forklaring.visFlate(navn);
styring.addEventListener('start', () => forklaring.gjort('snu'));
let rolle = sp.get('rolle') || 'student';
let lastNr = 0;
async function lastRolle(r) {
  rolle = r; const nr = ++lastNr;
  const data = await (await fetch(`data/graf.${r}.json`)).json();
  if (nr !== lastNr) return;   // en nyere rolle er valgt mens denne lastet
  holo.last(data); lagMerker(); flate.lukk(); flate.settData(data); samtale?.settKontekst(null);
  avspiller.nullstill();
  $('skjult').textContent = data.skjulte ? `${data.skjulte} celler kan være skjult for deg.` : '';
  byggTema(data);
  document.body.dataset.rolle = r;   // ferdig lastet (brukes av testene)
}
const hendelser = await (await fetch('data/hendelser.json')).json();
avspiller.sett(hendelser);
$('rolle').value = rolle;
$('rolle').onchange = e => lastRolle(e.target.value);
await lastRolle(rolle);

function byggTema(data) {
  const t = $('tema'); t.innerHTML = '';
  const tema = data.grupper.filter(g => g.niva === 'tema');
  const alle = document.createElement('button'); alle.textContent = 'Alle'; alle.setAttribute('aria-pressed', 'true');
  t.appendChild(alle);
  const knapper = [alle];
  alle.onclick = () => { holo.settTema(null); forklaring.vis('graf'); knapper.forEach(k => k.setAttribute('aria-pressed', String(k === alle))); };
  for (const g of tema) {
    const b = document.createElement('button'); b.textContent = g.navn; b.setAttribute('aria-pressed', 'false');
    b.onclick = () => { holo.settTema(g.navn); forklaring.gjort('tema'); forklaring.vis('tema', g.navn); knapper.forEach(k => k.setAttribute('aria-pressed', String(k === b))); };
    t.appendChild(b); knapper.push(b);
  }
}

// ---- peke: klikk (uten å dra) åpner flaten for cellen ----
const stråle = new THREE.Raycaster(); const mus = new THREE.Vector2(); let ned = null;
renderer.domElement.addEventListener('pointerdown', e => { ned = [e.clientX, e.clientY]; });
renderer.domElement.addEventListener('pointerup', e => {
  if (!ned || Math.hypot(e.clientX - ned[0], e.clientY - ned[1]) > 5) return;
  mus.set(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight) * 2 + 1);
  stråle.setFromCamera(mus, kamera);
  if (modus === 'bok') { const f = boken.plukk(stråle); if (f) flate.visFormaal(f); return; }
  const treff = stråle.intersectObjects(holo.plukkbare, false)[0];
  if (treff && treff.object.userData.id) { holo.velg(treff.object.userData.id); flate.vis(treff.object.userData.id); forklaring.gjort('pek'); forklaring.vis('celle', flate.kontekst()?.type || 'Identitet'); samtale.settKontekst(flate.kontekst()); }
  else if (kikkert?.modell && stråle.intersectObject(kikkert.modell, true).length) startKikkert();
});
flate.vedLukk = () => holo.velg(null);

// ---- kontrollpanel: cellegraf, Book 23, figurer ----
let modus = 'graf';
async function settModus(m) {
  modus = m;
  for (const id of ['graf', 'bok', 'figur']) $('m-' + id).setAttribute('aria-pressed', String(id === m));
  holo.rot.visible = m === 'graf'; merker.domElement.querySelectorAll('.merke').forEach(d => d.style.visibility = m === 'graf' ? '' : 'hidden');
  $('tema').style.display = m === 'graf' ? '' : 'none';
  if (m === 'bok') await boken.visBok('data/book23.json');
  else if (m === 'figur') await boken.visFigurer('data/figurer.json', f => flate.visFigur(f));
  else boken.skjul();
  forklaring.vis(m);
}
for (const id of ['graf', 'bok', 'figur']) $('m-' + id).onclick = () => settModus(id);

// ---- samtale (skrevet i skive 1) ----


// ---- romslaget (egen tråd); av med ?slag=0 ----
let slag = null, kikkert = null;
if (romslag.lagRomslag && !['0', 'av'].includes(sp.get('slag'))) {
  slag = romslag.lagRomslag(THREE, scene, { kamera, sentrum: new THREE.Vector3(0, 0, 0), plattformRadius: 12 });
  if (typeof slag.lytt === 'function') slag.lytt(h => lyd.hendelse(h));
  if (romslag.lagKikkertModell) {
    const modell = romslag.lagKikkertModell(THREE); modell.position.set(2.6, 0, -10.55); scene.add(modell);
    kikkert = { modell, visning: null };
  }
}
function startKikkert() {
  if (!kikkert || kikkert.visning) return;
  styring.enabled = false;
  kikkert.visning = romslag.kikkertVisning(kamera, new THREE.Vector3(0, 0, -1));
  kikkert.visning.start({ redusert });
  document.body.classList.add('kikkert'); forklaring.vis('kikkert');      // paneler skjules mens kikkerten er oppe
}
addEventListener('keydown', e => {
  if (e.target.closest('input,textarea,select')) return;
  if (e.key === 'l' || e.key === 'L') settMerker(!visMerker);
  if ((e.key === 'm' || e.key === 'M') && !e.metaKey && !e.ctrlKey) $('btn-musikk').click();
  if ((e.key === 'n' || e.key === 'N') && !e.metaKey && !e.ctrlKey) $('btn-effekter').click();
  if ((e.key === 'p' || e.key === 'P') && !e.metaKey && !e.ctrlKey) $('btn-panel').click();
  if (e.key === 'Escape') { if (kikkert?.visning) { kikkert.visning.stopp(); kikkert.visning = null; styring.enabled = true; document.body.classList.remove('kikkert'); forklaring.vis(modus); } else flate.lukk(); }
  if (e.key === 'Enter' && document.activeElement === document.body && kikkert && !kikkert.visning) startKikkert();
});

// ---- ankomst: gjennom portalen og inn på plattformen ----
const fra = new THREE.Vector3(0, 2.4, PORTAL_Z + 9), via = new THREE.Vector3(0, 2.3, PORTAL_Z - 0.5), til = new THREE.Vector3(4.6, 5.4, 11.2);
let ankomst = sp.get('ankomst') === '0' || redusert ? 1 : 0;
kamera.position.copy(ankomst >= 1 ? til : fra); kamera.lookAt(0, HOLO_Y, 0);
if (ankomst >= 1) styring.enabled = true;
const kp = sp.get('kamera');                     // for bildetester: kamera=x,y,z,tx,ty,tz
if (kp) { const v = kp.split(',').map(Number); kamera.position.set(v[0], v[1], v[2]); styring.target.set(v[3], v[4], v[5]); ankomst = 1; styring.enabled = true; }

settMerker(visMerker);
addEventListener('resize', () => {
  kamera.aspect = innerWidth / innerHeight; kamera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight); composer.setSize(innerWidth, innerHeight); merker.setSize(innerWidth, innerHeight);
});

const klokke = new THREE.Clock();
let fryst = sp.has('tid') ? Number(sp.get('tid')) : null;   // for bildetester: fast tid
window.hologramrom = { holo, avspiller, flate, settMerker, settModus, lastRolle, kamera, styring, get modus() { return modus; }, steg: s => { fryst = (fryst ?? 0) + s; } };
function ramme() {
  const dt = fryst !== null ? 1 / 60 : Math.min(0.05, klokke.getDelta());
  const t = fryst !== null ? fryst : klokke.elapsedTime;
  if (ankomst < 1) {
    ankomst = Math.min(1, ankomst + dt / 5.5);
    const u = ankomst < 0.5 ? (ankomst / 0.5) : (ankomst - 0.5) / 0.5;
    const e = u * u * (3 - 2 * u);
    if (ankomst < 0.5) kamera.position.lerpVectors(fra, via, e); else kamera.position.lerpVectors(via, til, e);
    kamera.lookAt(0, ankomst < 0.5 ? 2.3 : 2.3 + (HOLO_Y - 2.3) * e, 0);
    if (ankomst >= 1) { styring.enabled = true; styring.update(); }
  } else if (!kikkert?.visning) styring.update();
  avspiller.oppdater(dt);
  holo.oppdater(dt, t); boken.oppdater(dt, t, kamera);
  plattform.oppdater(t); dybde.oppdater(t); himmel.material.uniforms.tid.value = t;
  if (slag) {
    const b = slag.oppdater(dt, t);
    blinkLys.intensity = b ? b.styrke * (redusert ? 0.3 : 1) * 40 : blinkLys.intensity * Math.exp(-dt * 8);
    if (b?.farge) blinkLys.color.set(b.farge);
    // himmelen dempes litt når slaget er nær (Kjetil 17.12: «Ja demp»)
    const nær = typeof slag.naerhet === 'function' ? slag.naerhet() : 0;
    himmel.material.uniforms.demp.value += (Math.max(0, Math.min(1, nær)) - himmel.material.uniforms.demp.value) * Math.min(1, dt * 0.5);
  }
  if (kikkert?.visning) kikkert.visning.oppdater(dt);
  composer.render(); merker.render(scene, kamera); if (visMerker) ryddMerker();
  requestAnimationFrame(ramme);
}
requestAnimationFrame(ramme);
forklaring.vis('graf');
document.body.classList.add('klar');
