// Romslaget rundt Hologramrommet (AP3 + AP4).
// Grensesnitt avtalt med romtråden:
//   lagRomslag(THREE, scene, { kamera, sentrum, plattformRadius })
//     -> { oppdater(dt, tid) -> blink {styrke, farge} | null, naerhet() -> 0..1, settNaerhet(x|null),
//          lytt(fn) -> fjern()  (fn({ type, styrke, avstand, retning:[x,y,z], tid }) for lyd i rommet), dispose() }
//   lagKikkertModell(THREE) -> THREE.Group (rommet plasserer den ved rekkverket)
//   kikkertVisning(kamera, retning) -> { start({redusert, posisjon}), oppdater(dt), stopp() }
// THREE kommer fra rommet; modulen importerer ingen egen kopi. Ingen tidtakere: alt drives av
// rommets requestAnimationFrame gjennom oppdater(). Ingen tekst i opplevelsen.
// Modellene er bygd i kode etter samme designspråk som Blender-arkene (skipsverft.py), så siden
// forblir én fil uten store nedlastinger.

import {
  lagFlaater, skipVed, hendelser, vrakListe, vrakVed, naerhet as simNaerhet, NEDSKUTT_VARIGHET,
} from './romslag-sim.mjs';

const SEED = 20261217;
const VIS_LENGDE = { moderskip: 26, slagskip: 14, baerer: 14, fregatt: 5, jager: 1.4 };
const FARGE = {
  aSkrog: 0xcfd8e4, aSkrog2: 0xe8e0cc, aMork: 0x2a2d36, aRibbe: 0x6e7787, aKoye: 0xffa24d, aMotor: 0xbfe6ff,
  bSkrog: 0xb4381f, bMork: 0x3a1d18, bMotor: 0xff8a3a, bLys: 0xffd86a,
  blekk: 0x15121c, messing: 0xb58a4a, drakt: 0xc9c2ad, kappe: 0x9c2a1e,
  straaleA: 0x9fe4ff, straaleB: 0xff7a48, sporlys: 0xffe2a8, ild: 0xff9a40, atom: 0xfff4dc, anti: 0xdcc0ff,
};

// ---------------------------------------------------------------- materialer
function lagMaterialer(THREE) {
  const g = new Uint8Array([70, 150, 255]);                       // tre tonetrinn: flatt, tegnet lys
  const trinn = new THREE.DataTexture(g, 3, 1, THREE.RedFormat);
  trinn.minFilter = trinn.magFilter = THREE.NearestFilter; trinn.needsUpdate = true;
  const toon = (c, striper = false) => {
    const m = new THREE.MeshToonMaterial({ color: c, gradientMap: trinn });
    if (striper) {                                               // mørke, skjeve striper på flåte B
      m.onBeforeCompile = (sh) => {
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj;')
          .replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj = position;');
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj;')
          .replace('#include <color_fragment>', '#include <color_fragment>\nfloat st = fract((vObj.x * 0.9 + vObj.z * 0.6 + sin(vObj.y * 3.0) * 0.15) * 1.4);\ndiffuseColor.rgb *= mix(1.0, 0.32, step(0.66, st));');
      };
    }
    return m;
  };
  const lys = (c) => new THREE.MeshBasicMaterial({ color: c, fog: true });
  const glod = (c, o = 1) => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, fog: false });
  return {
    trinn,
    aSkrog: toon(FARGE.aSkrog), aSkrog2: toon(FARGE.aSkrog2), aMork: toon(FARGE.aMork), aRibbe: toon(FARGE.aRibbe),
    bSkrog: toon(FARGE.bSkrog, true), bPlate: toon(0xc4482a), bMork: toon(FARGE.bMork),
    messing: toon(FARGE.messing), drakt: toon(FARGE.drakt), kappe: toon(FARGE.kappe), mork: toon(0x22202a),
    aKoye: lys(FARGE.aKoye), bLys: lys(FARGE.bLys), kuppel: lys(0xffb070),
    aMotor: glod(FARGE.aMotor, 0.9), bMotor: glod(FARGE.bMotor, 0.9),
    blekk: lagBlekk(THREE),
  };
}

// Blekklinje rundt silhuetten: baksiden blåst ut et fast antall piksler i skjermrommet,
// så streken er like tynn i kikkerten som med det blotte øye.
function lagBlekk(THREE) {
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, fog: true,
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { px: { value: 1.3 }, hoyde: { value: 900 }, farge: { value: new THREE.Color(FARGE.blekk) } }]),
    vertexShader: `
      #include <fog_pars_vertex>
      uniform float px; uniform float hoyde;
      void main() {
        vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
        vec4 clip = projectionMatrix * mvPosition;
        vec3 n = normalize(normalMatrix * normal);
        vec2 d = (projectionMatrix * vec4(n, 0.0)).xy;
        float L = length(d);
        if (L > 1e-5) clip.xy += d / L * px * 2.0 / hoyde * clip.w;
        gl_Position = clip;
        #include <fog_vertex>
      }`,
    fragmentShader: `
      #include <fog_pars_fragment>
      uniform vec3 farge;
      void main() { gl_FragColor = vec4(farge, 1.0);
        #include <fog_fragment>
      }`,
  });
}

// ---------------------------------------------------------------- frøstyrt tilfeldighet
function rngFra(seed) {
  let a = seed >>> 0;
  return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}

// ---------------------------------------------------------------- byggeklosser
// En Bygg samler geometrier per materiale og slår dem sammen til ett mesh per materiale.
class Bygg {
  constructor(THREE, M) { this.T = THREE; this.M = M; this.deler = new Map(); this.blekk = []; }
  legg(geo, mat, { pos = [0, 0, 0], rot = [0, 0, 0], skala = [1, 1, 1], blekk = true } = {}) {
    const T = this.T;
    const m4 = new T.Matrix4().compose(new T.Vector3(...pos), new T.Quaternion().setFromEuler(new T.Euler(...rot)), new T.Vector3(...skala));
    geo.applyMatrix4(m4);
    const g = geo.index ? geo.toNonIndexed() : geo;
    if (g !== geo) geo.dispose();
    for (const k of Object.keys(g.attributes)) if (k !== 'position' && k !== 'normal') g.deleteAttribute(k);
    if (!this.deler.has(mat)) this.deler.set(mat, []);
    this.deler.get(mat).push(g);
    if (blekk) this.blekk.push(g);
    return this;
  }
  ferdig() {
    const T = this.T;
    const gruppe = new T.Group();
    const slaa = (liste) => {
      let n = 0; for (const g of liste) n += g.attributes.position.count;
      const p = new Float32Array(n * 3), no = new Float32Array(n * 3); let o = 0;
      for (const g of liste) { p.set(g.attributes.position.array, o * 3); no.set(g.attributes.normal.array, o * 3); o += g.attributes.position.count; }
      const ut = new T.BufferGeometry();
      ut.setAttribute('position', new T.BufferAttribute(p, 3)); ut.setAttribute('normal', new T.BufferAttribute(no, 3));
      ut.computeBoundingSphere();
      return ut;
    };
    for (const [mat, liste] of this.deler) gruppe.add(new T.Mesh(slaa(liste), mat));
    if (this.blekk.length) { const b = new T.Mesh(slaa(this.blekk), this.M.blekk); b.renderOrder = -1; gruppe.add(b); }
    for (const liste of this.deler.values()) for (const g of liste) g.dispose();
    return gruppe;
  }
}

// kapsel langs x
function pille(B, x0, x1, r, { y = 0, z = 0, sq = [1, 1], m } = {}) {
  const T = B.T, L = Math.max(0.001, x1 - x0 - 2 * r);
  return B.legg(new T.CapsuleGeometry(r, L, 6, 24), m, { pos: [(x0 + x1) / 2, y, z], rot: [0, 0, -Math.PI / 2], skala: [sq[1], 1, sq[0]] });
}
function baand(B, x, r, { y = 0, z = 0, sq = [1, 1], m, w = 0.03 } = {}) {
  const T = B.T;
  return B.legg(new T.TorusGeometry(r, r * w, 6, 32), m, { pos: [x, y, z], rot: [0, Math.PI / 2, 0], skala: [1, sq[1], sq[0]], blekk: false });
}
function koyer(B, x0, x1, r, n, vinkel, { y = 0, z = 0, sq = [1, 1], m, str = 0.05 } = {}) {
  const T = B.T;
  for (let i = 0; i < n; i++) {
    const x = x0 + (x1 - x0) * (i + 0.5) / n;
    B.legg(new T.SphereGeometry(r * str, 6, 4), m, { pos: [x, y + Math.sin(vinkel) * r * sq[0] * 1.0, z + Math.cos(vinkel) * r * sq[1] * 1.0], blekk: false });
  }
}
function spir(B, base, h, r, opp, M) {
  const T = B.T; let y = base[1];
  for (let k = 0; k < 4; k++) {
    const hh = h * (0.34 - k * 0.06), rr = r * (1 - k * 0.22);
    B.legg(new T.CylinderGeometry(rr, rr, hh, 8), M.aRibbe, { pos: [base[0], y + opp * hh / 2, base[2]] });
    B.legg(new T.CylinderGeometry(rr * 1.7, rr * 1.7, hh * 0.08, 10), M.aMork, { pos: [base[0], y + opp * hh, base[2]], blekk: false });
    y += opp * hh;
  }
  B.legg(new T.ConeGeometry(r * 0.3, h * 0.25, 6), M.aRibbe, { pos: [base[0], y + opp * h * 0.125, base[2]], rot: [opp > 0 ? 0 : Math.PI, 0, 0] });
}
function motor(B, x, y, z, r, L, M, glod) {
  const T = B.T;
  B.legg(new T.CylinderGeometry(r, r * 0.85, L, 20), M.aSkrog, { pos: [x - L / 2, y, z], rot: [0, 0, Math.PI / 2] });
  for (let k = 0; k < 4; k++) B.legg(new T.TorusGeometry(r * 0.95, r * 0.08, 6, 20), M.aMork, { pos: [x - L * (0.2 + k * 0.18), y, z], rot: [0, Math.PI / 2, 0], blekk: false });
  B.legg(new T.ConeGeometry(r * 0.7, r * 1.6, 16), glod, { pos: [x - L - r * 0.8, y, z], rot: [0, 0, Math.PI / 2], blekk: false });
}
function kile(B, pos, L, w, h, m, taper = 0.25, rot = [0, 0, 0]) {    // pilform: smal nese mot +x
  const T = B.T;
  const g = new T.BoxGeometry(L, h, w, 2, 1, 1);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const u = p.getX(i) / L + 0.5;
    const s = 1 - (1 - taper) * u;
    p.setY(i, p.getY(i) * (0.4 + 0.6 * s)); p.setZ(i, p.getZ(i) * s);
    if (u > 0.99) { p.setY(i, p.getY(i) * 0.1); p.setZ(i, p.getZ(i) * 0.1); }
  }
  g.computeVertexNormals();
  return B.legg(g, m, { pos, rot });
}
function finne(B, rot0, spenn, korde, sveip, tykk, m, side = 1, opp = false) {
  const T = B.T;
  const s = new T.Shape(); s.moveTo(0, 0); s.lineTo(-korde, 0); s.lineTo(-korde - sveip * 0.3, spenn); s.lineTo(-sveip, spenn); s.closePath();
  const g = new T.ExtrudeGeometry(s, { depth: tykk, bevelEnabled: false });
  g.translate(0, 0, -tykk / 2);
  const rot = opp ? [0, 0, 0] : [side * Math.PI / 2, 0, 0];
  return B.legg(g, m, { pos: rot0, rot });
}

// ---------------------------------------------------------------- skipene
function moderskip(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.moderskip, R = L * 0.1;
  pille(B, -L / 2, L / 2, R, { sq: [0.8, 1], m: M.aSkrog });
  for (let i = 0; i < 6; i++) baand(B, -L * 0.38 + i * L * 0.13 + (i % 2) * L * 0.03, R * 1.005, { sq: [0.8, 1], m: M.aRibbe, w: 0.035 });
  for (const s of [-1, 1]) {
    pille(B, -L * 0.36, L * 0.18, R * 0.32, { z: s * R * 0.95, y: -R * 0.2, m: M.aSkrog2 });
    for (let i = 0; i < 6; i++) baand(B, -L * 0.33 + i * L * 0.09, R * 0.33, { z: s * R * 0.95, y: -R * 0.2, m: M.aMork });
    koyer(B, -L * 0.45, L * 0.42, R, 34, s * 1.25, { sq: [0.8, 1], m: M.aKoye, str: 0.045 });
    koyer(B, -L * 0.4, L * 0.38, R, 28, s * 1.7, { sq: [0.8, 1], m: M.aKoye, str: 0.04 });
    motor(B, -L * 0.5, 0, s * R * 0.55, R * 0.45, L * 0.12, M, M.aMotor);
  }
  // etasjetårn med flenser
  let y = R * 0.78;
  for (let k = 0; k < 6; k++) {
    const rr = R * (0.85 - k * 0.12), hh = R * 0.32;
    B.legg(new THREE.CylinderGeometry(rr * 0.8, rr, hh, 24), M.aSkrog2, { pos: [-L * 0.05, y + hh / 2, 0] });
    B.legg(new THREE.CylinderGeometry(rr * 1.25, rr * 1.25, hh * 0.12, 28), M.aRibbe, { pos: [-L * 0.05, y + hh, 0] });
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; B.legg(new THREE.SphereGeometry(R * 0.03, 5, 3), M.aKoye, { pos: [-L * 0.05 + Math.cos(a) * rr * 0.92, y + hh * 0.5, Math.sin(a) * rr * 0.92], blekk: false }); }
    y += hh;
  }
  B.legg(new THREE.SphereGeometry(R * 0.28, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M.kuppel, { pos: [-L * 0.05, y, 0] });
  spir(B, [L * 0.12, R * 0.7, 0], L * 0.55, R * 0.05, 1, M);
  spir(B, [-L * 0.25, R * 0.6, 0], L * 0.4, R * 0.05, 1, M);
  spir(B, [L * 0.0, -R * 0.75, 0], L * 0.45, R * 0.05, -1, M);
  B.legg(new THREE.SphereGeometry(R * 0.3, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M.kuppel, { pos: [L * 0.46, R * 0.2, 0], rot: [0, 0, -1.1] });
  for (let i = 0; i < 14; i++) B.legg(new THREE.BoxGeometry(R * 0.2, R * 0.08, R * 0.12), M.aMork, { pos: [-L * 0.4 + i * L * 0.06, -R * 0.78, ((i * 37) % 7 - 3) * R * 0.1], blekk: false });
  return B.ferdig();
}
function slagskip(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.slagskip, R = L * 0.09;
  pille(B, -L / 2, L / 2, R, { sq: [0.85, 1], m: M.aSkrog });
  pille(B, -L * 0.3, L * 0.25, R * 0.55, { y: R * 0.6, m: M.aSkrog2 });
  for (let i = 0; i < 7; i++) baand(B, -L * 0.4 + i * L * 0.13, R * 1.01, { sq: [0.85, 1], m: M.aMork });
  for (const s of [-1, 1]) { koyer(B, -L * 0.42, L * 0.4, R, 22, s * 1.3, { sq: [0.85, 1], m: M.aKoye }); motor(B, -L * 0.5, 0, s * R * 0.5, R * 0.42, L * 0.14, M, M.aMotor); }
  for (const x of [L * 0.3, L * 0.15, -L * 0.05]) {
    B.legg(new THREE.CylinderGeometry(R * 0.3, R * 0.34, R * 0.2, 16), M.aMork, { pos: [x, R * 0.88, 0] });
    B.legg(new THREE.SphereGeometry(R * 0.26, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), M.aSkrog2, { pos: [x, R * 0.95, 0] });
    for (const dz of [-0.08, 0.08]) B.legg(new THREE.CylinderGeometry(R * 0.035, R * 0.035, R * 0.9, 6), M.aRibbe, { pos: [x + R * 0.5, R * 1.08, dz * R * 1.5], rot: [0, 0, Math.PI / 2] });
  }
  spir(B, [-L * 0.1, R * 1.1, 0], L * 0.4, R * 0.06, 1, M);
  spir(B, [L * 0.05, -R * 0.8, 0], L * 0.3, R * 0.06, -1, M);
  return B.ferdig();
}
function baerer(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.baerer, R = L * 0.085;
  pille(B, -L / 2, L * 0.4, R, { sq: [0.75, 1.15], m: M.aSkrog });
  for (let i = 0; i < 7; i++) baand(B, -L * 0.4 + i * L * 0.12, R * 1.01, { sq: [0.75, 1.15], m: M.aMork });
  B.legg(new THREE.CylinderGeometry(R * 1.9, R * 1.9, R * 0.18, 40), M.aSkrog2, { pos: [L * 0.02, R * 0.82, 0], skala: [L * 0.55 / (R * 1.9), 1, 1] });
  koyer(B, -L * 0.45, L * 0.45, R * 2.0, 26, Math.PI / 2, { y: R * 0.92, m: M.aKoye, str: 0.025 });
  B.legg(new THREE.SphereGeometry(R * 0.4, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M.kuppel, { pos: [-L * 0.25, R * 0.9, 0] });
  for (const s of [-1, 1]) motor(B, -L * 0.5, 0, s * R * 0.6, R * 0.45, L * 0.12, M, M.aMotor);
  spir(B, [-L * 0.25, R * 1.2, 0], L * 0.25, R * 0.06, 1, M);
  return B.ferdig();
}
function aJager(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.jager, R = L * 0.16;
  pille(B, -L / 2, L / 2, R, { m: M.aSkrog });
  B.legg(new THREE.TorusGeometry(L * 0.38, R * 0.18, 6, 24), M.aSkrog2, { rot: [Math.PI / 2, 0, 0], skala: [0.7, 1, 1] });
  B.legg(new THREE.ConeGeometry(R * 0.8, R * 2, 10), M.aMotor, { pos: [-L * 0.6, 0, 0], rot: [0, 0, Math.PI / 2], blekk: false });
  return B.ferdig();
}
function fregatt(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.fregatt, k = L / 28;
  kile(B, [0, 0, 0], 28 * k, 12 * k, 2.6 * k, M.bSkrog, 0.1);
  kile(B, [-2 * k, 1.6 * k, 0], 18 * k, 6 * k, 2 * k, M.bSkrog, 0.15);
  kile(B, [-1 * k, -1.4 * k, 0], 22 * k, 8 * k, 1.2 * k, M.bMork, 0.15);
  [[4, 9], [-3, 10.5], [-9, 11.5]].forEach(([x, w], i) => kile(B, [x * k, (1.05 + i * 0.05) * k, 0], 5.5 * k, w * k, 0.35 * k, M.bPlate, 0.6));
  for (const s of [-1, 1]) {
    finne(B, [-7 * k, 0, s * 5.2 * k], 3.5 * k, 5 * k, 3.5 * k, 0.45 * k, M.bSkrog, s);
    kile(B, [-8 * k, -0.3 * k, s * 6.4 * k], 10 * k, 1.8 * k, 1.6 * k, M.bSkrog, 0.4);
    B.legg(new THREE.CylinderGeometry(0.6 * k, 0.6 * k, 0.4 * k, 12), M.bMotor, { pos: [-13.2 * k, -0.3 * k, s * 6.4 * k], rot: [0, 0, Math.PI / 2], blekk: false });
    B.legg(new THREE.CylinderGeometry(0.8 * k, 0.8 * k, 0.4 * k, 12), M.bMotor, { pos: [-14.2 * k, 0, s * 1.3 * k], rot: [0, 0, Math.PI / 2], blekk: false });
  }
  for (const [x, z] of [[5, -1.6], [5, 1.6], [0, 0]]) {
    B.legg(new THREE.CylinderGeometry(0.9 * k, 0.9 * k, 0.6 * k, 14), M.bMork, { pos: [x * k, 2.75 * k, z * k] });
    B.legg(new THREE.BoxGeometry(1.6 * k, 0.6 * k, 1.2 * k), M.bSkrog, { pos: [(x + 0.2) * k, 3.2 * k, z * k] });
    for (const dz of [-0.25, 0.25]) B.legg(new THREE.CylinderGeometry(0.1 * k, 0.1 * k, 2.6 * k, 6), M.bMork, { pos: [(x + 2.1) * k, 3.25 * k, (z + dz) * k], rot: [0, 0, Math.PI / 2], blekk: false });
  }
  for (let i = 0; i < 8; i++) B.legg(new THREE.SphereGeometry(0.16 * k, 5, 3), M.bLys, { pos: [(6 - i * 2) * k, 2.2 * k, (i % 2 ? 1 : -1) * 2.1 * k], blekk: false });
  finne(B, [-6 * k, 2.6 * k, 0], 3.5 * k, 4 * k, 3 * k, 0.35 * k, M.bSkrog, 1, true);
  return B.ferdig();
}
function bJager(THREE, M) {
  const B = new Bygg(THREE, M), L = VIS_LENGDE.jager, k = L / 7;
  kile(B, [0, 0, 0], 7 * k, 1.2 * k, 0.9 * k, M.bSkrog, 0.05);
  for (const s of [-1, 1]) finne(B, [0.5 * k, -0.1 * k, s * 0.4 * k], 3.2 * k, 2.6 * k, 2.6 * k, 0.12 * k, M.bSkrog, s);
  finne(B, [-1.5 * k, 0.4 * k, 0], 1.8 * k, 1.8 * k, 1.4 * k, 0.1 * k, M.bSkrog, 1, true);
  B.legg(new THREE.ConeGeometry(0.3 * k, 1.2 * k, 8), M.bMotor, { pos: [-4.1 * k, 0, 0], rot: [0, 0, Math.PI / 2], blekk: false });
  return B.ferdig();
}

// Små folk i tunge drakter med kappe: synlige bare i kikkerten.
function marine(THREE, M, pose = 'staar') {
  const B = new Bygg(THREE, M), h = 0.5;                      // hele figuren ca. 0,5 m i himmelskala
  const s = h / 1.9;
  B.legg(new THREE.CapsuleGeometry(0.15 * s, 0.45 * s, 4, 10), M.drakt, { pos: [0, 1.25 * s, 0] });
  B.legg(new THREE.SphereGeometry(0.15 * s, 12, 8), M.drakt, { pos: [0, 1.78 * s, 0] });
  B.legg(new THREE.SphereGeometry(0.09 * s, 8, 6), M.kuppel, { pos: [0, 1.76 * s, 0.09 * s], blekk: false });
  B.legg(new THREE.TorusGeometry(0.14 * s, 0.03 * s, 6, 14), M.messing, { pos: [0, 1.63 * s, 0], rot: [Math.PI / 2, 0, 0] });
  for (const x of [-0.1, 0.1]) {
    const spark = pose === 'rom' ? 0.5 * Math.sign(x) : 0;
    B.legg(new THREE.CapsuleGeometry(0.06 * s, 0.6 * s, 3, 8), M.drakt, { pos: [x * s, 0.55 * s, 0], rot: [spark, 0, 0] });
    for (let k = 0; k < 4; k++) B.legg(new THREE.TorusGeometry(0.065 * s, 0.015 * s, 4, 10), M.mork, { pos: [x * s, (0.25 + k * 0.1) * s, 0], rot: [Math.PI / 2 + 0.2, 0, 0], blekk: false });
    B.legg(new THREE.CapsuleGeometry(0.05 * s, 0.45 * s, 3, 8), M.drakt, { pos: [x * 2.6 * s, 1.2 * s, 0], rot: [0, 0, x * 1.2] });
  }
  B.legg(new THREE.SphereGeometry(0.11 * s, 8, 6), M.messing, { pos: [-0.22 * s, 1.48 * s, 0], skala: [1.4, 0.6, 1.1] });
  B.legg(new THREE.SphereGeometry(0.11 * s, 8, 6), M.messing, { pos: [0.22 * s, 1.48 * s, 0], skala: [1.4, 0.6, 1.1] });
  B.legg(new THREE.BoxGeometry(0.3 * s, 0.4 * s, 0.16 * s), M.messing, { pos: [0, 1.3 * s, -0.2 * s] });
  const kappe = new THREE.PlaneGeometry(0.5 * s, 1.1 * s, 4, 6);
  const p = kappe.attributes.position;
  for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 30) * 0.03 * s - (0.55 * s - p.getY(i)) * 0.25);
  kappe.computeVertexNormals();
  B.legg(kappe, M.kappe, { pos: [0, 1.0 * s, -0.3 * s], rot: [pose === 'rom' ? 0.8 : 0.15, 0, 0] });
  B.legg(new THREE.CylinderGeometry(0.02 * s, 0.02 * s, 1.1 * s, 5), M.mork, { pos: [0.18 * s, 1.15 * s, 0.15 * s], rot: [0.3, 0, -0.9], blekk: false });
  return B.ferdig();
}

// ---------------------------------------------------------------- vrakrester
function vrakModell(THREE, M, v) {
  const r = rngFra(v.formFro), B = new Bygg(THREE, M), S = v.storrelse * 0.5;
  const skrog = r() < 0.55 ? M.aSkrog : M.bSkrog;
  if (v.form === 'plate') {
    const arc = 0.6 + r() * 1.4;
    B.legg(new THREE.CylinderGeometry(S, S, S * (0.8 + r()), 16, 1, true, 0, arc), skrog, { rot: [0, 0, Math.PI / 2] });
    for (let i = 0; i < 3; i++) B.legg(new THREE.TorusGeometry(S * 1.01, S * 0.02, 4, 16, arc), M.aMork, { pos: [S * (-0.3 + i * 0.3), 0, 0], rot: [0, Math.PI / 2, Math.PI / 2], blekk: false });
    for (let i = 0; i < 6; i++) { const a = arc * (0.2 + 0.6 * r()); B.legg(new THREE.SphereGeometry(S * 0.035, 5, 3), r() < 0.5 ? M.aKoye : M.aMork, { pos: [S * (r() - 0.5), Math.sin(a) * S * 1.01, Math.cos(a) * S * 1.01], blekk: false }); }
  } else if (v.form === 'ribbe') {
    for (let i = 0; i < 3 + Math.floor(r() * 3); i++) B.legg(new THREE.TorusGeometry(S, S * 0.04, 5, 16, 0.8 + r() * 2), M.aRibbe, { pos: [i * S * 0.25, 0, 0], rot: [0, Math.PI / 2, r()] });
  } else if (v.form === 'motorring') {
    B.legg(new THREE.TorusGeometry(S, S * 0.18, 8, 24, 3 + r() * 2.5), M.aSkrog, { rot: [0, Math.PI / 2, 0] });
    for (let i = 0; i < 4; i++) B.legg(new THREE.TorusGeometry(S * 0.86, S * 0.04, 4, 20, 2 + r() * 3), M.aMork, { pos: [S * (i * 0.08 - 0.12), 0, 0], rot: [0, Math.PI / 2, 0], blekk: false });
  } else if (v.form === 'antenne') {
    B.legg(new THREE.CylinderGeometry(S * 0.03, S * 0.05, S * 2.2, 6), M.aRibbe, { rot: [0, 0, Math.PI / 2] });
    for (let i = 0; i < 5; i++) B.legg(new THREE.TorusGeometry(S * 0.07, S * 0.02, 4, 10), M.aMork, { pos: [S * (-0.8 + i * 0.35), 0, 0], rot: [0, Math.PI / 2, 0], blekk: false });
    B.legg(new THREE.CylinderGeometry(S * 0.35, S * 0.05, S * 0.15, 12), M.aSkrog2, { pos: [-S * 1.1, 0, 0], rot: [0, 0, Math.PI / 2] });
  } else if (v.form === 'finne') {
    finne(B, [0, 0, 0], S * 1.6, S * 1.4, S * 1.2, S * 0.08, M.bSkrog, 1, true);
  } else if (v.form === 'kabel') {
    const pts = []; for (let i = 0; i < 6; i++) pts.push(new THREE.Vector3(S * (i - 2.5) * 0.5, S * (r() - 0.5) * 0.8, S * (r() - 0.5) * 0.8));
    B.legg(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, S * 0.04, 5), M.aMork);
    B.legg(new THREE.BoxGeometry(S * 0.3, S * 0.3, S * 0.3), M.aSkrog2, { pos: [pts[0].x, pts[0].y, pts[0].z] });
  } else {
    B.legg(new THREE.BoxGeometry(S, S * 0.6, S * 0.8), skrog);
    B.legg(new THREE.BoxGeometry(S * 1.05, S * 0.08, S * 0.85), M.aMork, { pos: [0, S * 0.1, 0], blekk: false });
  }
  if (r() < 0.5) B.legg(new THREE.SphereGeometry(S * 0.06, 5, 3), M.bMotor, { pos: [S * 0.3, S * 0.1, 0], blekk: false });   // gløder i bruddet
  return B.ferdig();
}

// ---------------------------------------------------------------- slaget
let sisteSlag = null;                                              // kikkerten sikter mot det siste slaget som ble laget
export function lagRomslag(THREE, scene, { kamera = null } = {}) {
  const M = lagMaterialer(THREE);
  const rot = new THREE.Group(); rot.name = 'romslag'; scene.add(rot);
  const redusert = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const skip = lagFlaater(SEED);
  const vrak = vrakListe(SEED, 3 * 3600);
  const maler = {
    A: { moderskip: moderskip(THREE, M), slagskip: slagskip(THREE, M), baerer: baerer(THREE, M), fregatt: slagskip(THREE, M), jager: aJager(THREE, M) },
    B: { slagskip: fregatt(THREE, M), fregatt: fregatt(THREE, M), jager: bJager(THREE, M) },
  };
  const skipObj = new Map();
  for (const s of skip) {
    const mal = maler[s.flaate][s.klasse];
    const o = mal.clone();
    if (s.flaate === 'A' && s.klasse === 'fregatt') o.scale.setScalar(VIS_LENGDE.fregatt / VIS_LENGDE.slagskip);
    if (s.flaate === 'B' && s.klasse === 'slagskip') o.scale.setScalar(2.6);
    rot.add(o); skipObj.set(s.id, o);
  }
  // folk: på bærerens dekk og ute på et romtau ved moderskipet
  const folk = [];
  const baer = skip.find((s) => s.klasse === 'baerer'), mor = skip.find((s) => s.klasse === 'moderskip');
  for (let i = 0; i < 5; i++) { const m = marine(THREE, M, 'staar'); m.position.set(-2 + i * 0.9, 1.3, (i % 2) * 0.6 - 0.3); skipObj.get(baer.id).add(m); folk.push(m); }
  for (let i = 0; i < 3; i++) { const m = marine(THREE, M, 'rom'); m.position.set(4 + i * 1.6, 4.2 + i * 0.5, 3.4); m.rotation.set(0.4, i, 0.3); skipObj.get(mor.id).add(m); folk.push(m); }

  // våpen: faste lagre som gjenbrukes, ingenting nytt per bilde
  const straaler = Array.from({ length: 24 }, () => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 1, 8, 1, true), new THREE.MeshBasicMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    m.add(new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 1, 6, 1, true), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false })));
    m.visible = false; rot.add(m); return { m, slutt: 0, fra: 0, til: 0, varighet: 1 };
  });
  const salver = Array.from({ length: 16 }, () => {
    const n = 24, geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    const p = new THREE.Points(geo, new THREE.PointsMaterial({ color: FARGE.sporlys, size: 1.8, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    p.visible = false; p.frustumCulled = false; rot.add(p); return { p, start: 0, fra: 0, til: 0, n: 0, spred: new Float32Array(n * 4) };
  });
  const kuler = Array.from({ length: 16 }, () => {
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), new THREE.MeshBasicMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    m.visible = false; rot.add(m); return { m, start: 0, varighet: 1, maks: 1, farge: 0 };
  });
  const ringer = Array.from({ length: 3 }, () => {
    const m = new THREE.Mesh(new THREE.TorusGeometry(1, 0.03, 6, 64), new THREE.MeshBasicMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    m.visible = false; rot.add(m); return { m, start: 0, varighet: 1, maks: 1 };
  });
  const royk = Array.from({ length: 48 }, () => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0x2b2427, transparent: true, depthWrite: false, fog: true }));
    m.visible = false; rot.add(m); return { m, start: 0, varighet: 7, maks: 6 };
  });
  let roykNr = 0;
  const pust = (pos, t, maks = 5) => { const r = royk[roykNr++ % royk.length]; r.m.position.copy(pos); Object.assign(r, { start: t, varighet: 7, maks }); r.m.visible = true; };
  const ild = Array.from({ length: 4 }, () => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: FARGE.ild, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false }));
    m.visible = false; rot.add(m); return m;
  });
  // skjoldet rundt stedet: usynlig til det blir truffet
  const SKJOLD_R = 57;
  const skjold = new THREE.Mesh(new THREE.SphereGeometry(SKJOLD_R, 48, 24), new THREE.MeshBasicMaterial({ color: 0x8fe6ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false, wireframe: true }));
  rot.add(skjold);
  let skjoldPuls = -10;
  const treff = Array.from({ length: 16 }, () => {
    const m = new THREE.Mesh(new THREE.RingGeometry(0.25, 1, 6), new THREE.MeshBasicMaterial({ color: 0x6fe2ff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }));
    const s = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 1, 6, 1, true), new THREE.MeshBasicMaterial({ color: FARGE.straaleB, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    const g = new THREE.Mesh(new THREE.SphereGeometry(1.6, 10, 6), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
    m.add(g);
    m.visible = s.visible = false; rot.add(m); rot.add(s); return { m, s, start: 0, fra: 0, punkt: new THREE.Vector3() };
  });
  let treffNr = 0;
  const brann = new Map();          // skip-id -> tidspunkt det ble skutt ned
  let sistPust = 0;
  const vrakObj = new Map();
  const glimtTider = [];
  const lyttere = new Set();
  let sistT = null, overstyrt = null, naa = 0;
  const posAv = (id) => skipObj.get(id).position;
  const ledig = (liste, felt = 'slutt', t) => liste.find((x) => !x.m?.visible && !x.p?.visible) || liste.reduce((a, b) => (a[felt] < b[felt] ? a : b));

  function sett(h, t) {
    if (h.type === 'skjoldtreff') {
      const k = treff[treffNr++ % treff.length], a = posAv(h.fra);
      k.punkt.copy(a).normalize();
      k.punkt.x += h.avvik[0] * 0.25; k.punkt.y = Math.max(0.05, k.punkt.y + h.avvik[1] * 0.25);
      k.punkt.normalize().multiplyScalar(SKJOLD_R);
      Object.assign(k, { start: h.t, fra: h.fra });
      k.m.position.copy(k.punkt); k.m.lookAt(0, 0, 0);
      k.m.visible = k.s.visible = true;
      if (h.t - skjoldPuls > 0.5) skjoldPuls = h.t;                 // høyst to pulser i sekundet
      return;
    }
    if (h.type === 'straale') {
      const s = ledig(straaler, 'slutt', t); Object.assign(s, { slutt: h.t + h.varighet, fra: h.fra, til: h.til, varighet: h.varighet });
      s.m.material.color.set(skip[h.fra].flaate === 'A' ? FARGE.straaleA : FARGE.straaleB); s.m.visible = true;
    } else if (h.type === 'salve') {
      const s = ledig(salver, 'start', t); Object.assign(s, { start: h.t, fra: h.fra, til: h.til, n: Math.min(24, h.antall) });
      for (let i = 0; i < s.spred.length; i++) s.spred[i] = Math.random() - 0.5;
      s.p.geometry.setDrawRange(0, s.n); s.p.visible = true;
    } else {
      if (h.type === 'nedskutt') brann.set(h.skip, h.t);
      const stor = h.type === 'atombombe' || h.type === 'antimateriebombe';
      const k = ledig(kuler, 'start', t);
      const sted = stor ? new THREE.Vector3().copy(posAv(skip.find((x) => x.klasse !== 'jager' && x.flaate === 'B')?.id ?? 0)).multiplyScalar(0.92) : posAv(h.skip).clone();
      if (stor) sted.y += 8;
      k.m.position.copy(sted);
      Object.assign(k, { start: h.t, varighet: stor ? (redusert ? 6 : 3.5) : h.type === 'nedskutt' ? 2.2 : 1.3, maks: stor ? 26 : h.type === 'nedskutt' ? 9 : (h.styrke > 0.3 ? 6 : 3) });
      k.m.material.color.set(h.type === 'atombombe' ? FARGE.atom : h.type === 'antimateriebombe' ? FARGE.anti : FARGE.ild);
      k.m.visible = true;
      if (!stor) pust(sted, t, h.type === 'nedskutt' ? 10 : 4);
      if (stor) { const r = ledig(ringer, 'start', t); r.m.position.copy(sted); r.m.rotation.set(Math.PI / 2 + 0.3, 0, 0.2); Object.assign(r, { start: h.t, varighet: 5, maks: 60 }); r.m.material.color.set(k.m.material.color); r.m.visible = true; }
    }
  }
  function glimt(liste, t) {
    let ut = null;
    while (glimtTider.length && t - glimtTider[0] >= 1) glimtTider.shift();
    for (const h of liste) {
      const stor = h.type === 'atombombe' || h.type === 'antimateriebombe';
      if (!stor && h.type !== 'eksplosjon' && h.type !== 'nedskutt') continue;
      if (redusert && stor) continue;                              // ingen store glimt med redusert bevegelse
      if (glimtTider.length >= 3) break;                           // WCAG 2.3.1: høyst tre per sekund
      glimtTider.push(t);
      const b = { styrke: redusert ? Math.min(0.3, h.styrke) : h.styrke, farge: h.type === 'atombombe' ? FARGE.atom : h.type === 'antimateriebombe' ? FARGE.anti : FARGE.ild };
      if (!ut || b.styrke > ut.styrke) ut = b;
    }
    return ut;
  }
  const tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3(), opp = new THREE.Vector3(0, 1, 0);

  function oppdater(dt, tid) {
    const t = tid; naa = t;
    if (kamera && M.blekk.uniforms.hoyde.value !== (globalThis.innerHeight || 900)) M.blekk.uniforms.hoyde.value = globalThis.innerHeight || 900;
    for (const s of skip) {
      const { pos, dir } = skipVed(s, t);
      const o = skipObj.get(s.id);
      o.position.set(pos[0], pos[1], pos[2]);
      o.rotation.set(0, Math.atan2(-dir[2], dir[0]), s.klasse === 'jager' ? Math.sin(t * 0.7 + s.fase) * 0.5 : 0);
      const tb = brann.get(s.id);
      if (tb !== undefined) {                                      // skutt ned: krenger, faller, brenner, forsvinner i tåka
        const u = (t - tb) / NEDSKUTT_VARIGHET;
        if (u < 0 || u > 1.25) { brann.delete(s.id); o.scale.setScalar(o.userData.skala ?? 1); continue; }
        o.userData.skala ??= o.scale.x;
        if (u <= 1) {
          o.position.y -= u * u * 40; o.rotation.z += u * 1.4; o.rotation.x += u * 0.8;
          o.scale.setScalar(o.userData.skala * Math.max(0.02, 1 - Math.max(0, u - 0.8) * 5));
        } else o.scale.setScalar(o.userData.skala * Math.min(1, (u - 1) * 4));   // forsterkning dukker opp igjen
      }
    }
    // brann og røyk fra nedskutte skip
    let iNr = 0;
    for (const [id, tb] of brann) {
      const u = (t - tb) / NEDSKUTT_VARIGHET;
      if (u > 1 || iNr >= ild.length) continue;
      const o = skipObj.get(id), f = ild[iNr++];
      f.visible = true; f.position.copy(o.position); f.position.y += 1;
      f.scale.setScalar(2.2 + Math.sin(t * 9 + id) * 0.6);
      if (t - sistPust > 0.3) pust(o.position, t, 4 + Math.random() * 4);
    }
    if (t - sistPust > 0.3) sistPust = t;
    for (let i = iNr; i < ild.length; i++) ild[i].visible = false;
    for (const r of royk) if (r.m.visible) {
      const u = (t - r.start) / r.varighet;
      if (u > 1 || u < 0) { r.m.visible = false; continue; }
      r.m.scale.setScalar(1 + r.maks * Math.sqrt(u)); r.m.material.opacity = 0.55 * (1 - u); r.m.position.y += dt * 0.8;
    }
    let blink = null;
    if (sistT === null) sistT = t - 3;                           // første bilde: vis det som skjedde de siste sekundene
    if (t > sistT) {
      const t0 = Math.max(sistT, t - 2);                           // etter et hopp i tid: bare de siste to sekundene
      const nye = hendelser(SEED, skip, t0, t);
      for (const h of nye) sett(h, t);
      if (lyttere.size) for (const h of nye) {                     // hendelser for rommets lyd (romtråden eier lyden)
        if (h.type === 'straale' && Math.random() > 0.15) continue; // få stråler, ellers blir det støy
        const kilde = h.type === 'skjoldtreff' || h.type === 'straale' || h.type === 'salve' ? posAv(h.fra) : h.skip !== undefined ? posAv(h.skip) : null;
        const p = kilde ? kilde.clone() : new THREE.Vector3(0, 20, -120);
        const avstand = p.length();
        const info = { type: h.type, styrke: h.styrke ?? (h.type === 'salve' ? 0.4 : 0.25), avstand, retning: p.normalize().toArray(), tid: h.t };
        for (const fn of lyttere) { try { fn(info); } catch (e) { /* en feil i lyden skal ikke stoppe slaget */ } }
      }
      blink = glimt(nye, t);
    }
    sistT = t;
    for (const s of straaler) if (s.m.visible) {
      if (t > s.slutt) { s.m.visible = false; continue; }
      const a = posAv(s.fra), b = posAv(s.til);
      tmp.subVectors(b, a); const L = tmp.length();
      s.m.position.copy(a).addScaledVector(tmp, 0.5);
      s.m.quaternion.setFromUnitVectors(opp, tmp.normalize());
      s.m.scale.set(1, L, 1);
      s.m.material.opacity = Math.max(0, (s.slutt - t) / s.varighet) * 0.9;
    }
    for (const k of treff) if (k.m.visible) {
      const u = (t - k.start) / 1.2;
      if (u > 1 || u < 0) { k.m.visible = k.s.visible = false; continue; }
      k.m.scale.setScalar(2.5 + u * 14); k.m.material.opacity = (1 - u); k.m.children[0].material.opacity = Math.max(0, 1 - u * 3);
      if (u < 0.25) {                                              // skuddet fra angriperen til skjoldet
        const a = posAv(k.fra); tmp.subVectors(k.punkt, a); const L = tmp.length();
        k.s.position.copy(a).addScaledVector(tmp, 0.5); k.s.quaternion.setFromUnitVectors(opp, tmp.normalize()); k.s.scale.set(1, L, 1);
        k.s.material.opacity = (0.25 - u) * 3.2;
      } else k.s.visible = false;
    }
    skjold.visible = false;                                       // rutenettet leste som abstrakt mønster (simulert runde 3); bare treffene vises
    for (const s of salver) if (s.p.visible) {
      const u = (t - s.start) / 1.6;
      if (u > 1.15 || u < 0) { s.p.visible = false; continue; }
      const a = posAv(s.fra), b = posAv(s.til), arr = s.p.geometry.attributes.position.array;
      for (let i = 0; i < s.n; i++) {
        const ui = Math.min(1, Math.max(0, u - s.spred[i * 4] * 0.3));
        tmp2.lerpVectors(a, b, ui);
        arr[i * 3] = tmp2.x + s.spred[i * 4 + 1] * 4; arr[i * 3 + 1] = tmp2.y + s.spred[i * 4 + 2] * 3; arr[i * 3 + 2] = tmp2.z + s.spred[i * 4 + 3] * 4;
      }
      s.p.geometry.attributes.position.needsUpdate = true;
    }
    for (const k of kuler) if (k.m.visible) {
      const u = (t - k.start) / k.varighet;
      if (u > 1 || u < 0) { k.m.visible = false; continue; }
      k.m.scale.setScalar(0.2 + k.maks * Math.sqrt(u));
      k.m.material.opacity = (1 - u) * (redusert && k.maks > 10 ? 0.25 : 0.9);
    }
    for (const r of ringer) if (r.m.visible) {
      const u = (t - r.start) / r.varighet;
      if (u > 1 || u < 0) { r.m.visible = false; continue; }
      r.m.scale.setScalar(1 + r.maks * u); r.m.material.opacity = (1 - u) * 0.6;
    }
    // vrakrester: bygges når de dukker opp og fjernes når de har drevet forbi
    for (const v of vrak) {
      const p = vrakVed(v, t);
      let o = vrakObj.get(v.nr);
      if (p && !o) { o = vrakModell(THREE, M, v); rot.add(o); vrakObj.set(v.nr, o); }
      if (!p && o) { rot.remove(o); o.traverse((c) => c.geometry?.dispose()); vrakObj.delete(v.nr); continue; }
      if (p) { o.position.set(...p.pos); o.rotation.set(...p.rot); }
      if (v.start > t + 1) break;
    }
    return blink;
  }

  const api = {
    oppdater,
    lytt: (fn) => { lyttere.add(fn); return () => lyttere.delete(fn); },
    sikte: () => {
      let best = null, bestV = -Infinity;
      for (const s of skip) {
        if (s.klasse === 'jager') continue;
        const p = skipObj.get(s.id).position;
        const v = VIS_LENGDE[s.klasse] - Math.abs(Math.atan2(p.x, -p.z)) * 20;   // stort og nær nord
        if (v > bestV) { bestV = v; best = p; }
      }
      return best?.clone() ?? null;
    },
    naerhet: () => (overstyrt !== null ? overstyrt : simNaerhet(naa)),
    settNaerhet: (x) => { overstyrt = x === null || x === undefined ? null : Math.max(0, Math.min(1, x)); },
    get gruppe() { return rot; },
    dispose() {
      scene.remove(rot);
      rot.traverse((c) => { c.geometry?.dispose(); });
      for (const m of Object.values(M)) m?.dispose?.();
      for (const fl of Object.values(maler)) for (const g of Object.values(fl)) g.traverse((c) => c.geometry?.dispose());
      if (sisteSlag === api) sisteSlag = null;
    },
  };
  sisteSlag = api;
  return api;
}

// ---------------------------------------------------------------- kikkerten
export function lagKikkertModell(THREE) {
  const M = lagMaterialer(THREE);
  const B = new Bygg(THREE, M);
  B.legg(new THREE.CylinderGeometry(0.22, 0.3, 0.08, 20), M.mork, { pos: [0, 0.04, 0] });
  B.legg(new THREE.CylinderGeometry(0.05, 0.07, 1.05, 12), M.messing, { pos: [0, 0.6, 0] });
  B.legg(new THREE.TorusGeometry(0.07, 0.015, 6, 14), M.mork, { pos: [0, 0.35, 0], rot: [Math.PI / 2, 0, 0], blekk: false });
  B.legg(new THREE.BoxGeometry(0.34, 0.05, 0.08), M.messing, { pos: [0, 1.14, 0] });
  for (const x of [-0.1, 0.1]) {
    B.legg(new THREE.CylinderGeometry(0.075, 0.06, 0.42, 16), M.messing, { pos: [x, 1.24, -0.04], rot: [Math.PI / 2, 0, 0] });
    B.legg(new THREE.CylinderGeometry(0.085, 0.085, 0.04, 16), M.mork, { pos: [x, 1.24, -0.25], rot: [Math.PI / 2, 0, 0], blekk: false });
    B.legg(new THREE.CylinderGeometry(0.035, 0.04, 0.08, 12), M.mork, { pos: [x, 1.24, 0.2], rot: [Math.PI / 2, 0, 0] });
    for (let k = 0; k < 3; k++) B.legg(new THREE.TorusGeometry(0.072, 0.008, 4, 16), M.mork, { pos: [x, 1.24, -0.1 + k * 0.1], blekk: false });
  }
  B.legg(new THREE.SphereGeometry(0.06, 8, 6, 0, Math.PI * 2, 0, Math.PI / 2), M.kuppel, { pos: [0, 1.17, 0], blekk: false });
  const g = B.ferdig(); g.name = 'kikkert';
  return g;
}

export function kikkertVisning(kamera, retning) {
  const T = { yaw: 0, pitch: 0.12, fov: 9 };
  let lagret = null, maske = null, animU = 1, redusert = false, drar = null;
  const lyttere = [];
  const lytt = (mal, type, fn, o) => { mal.addEventListener(type, fn, o); lyttere.push([mal, type, fn, o]); };
  const yaw0 = Math.atan2(-retning.x, -retning.z);
  function lagMaske() {
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('aria-hidden', 'true');
    svg.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:2147483000';
    const tegn = () => {
      const w = innerWidth, h = innerHeight, r = Math.min(h * 0.47, w * 0.27), dx = r * 0.78;
      svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
      svg.innerHTML = `<defs><filter id="rsk-b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${r * 0.022}"/></filter>
        <mask id="rsk-m"><rect width="${w}" height="${h}" fill="#fff"/><g filter="url(#rsk-b)"><circle cx="${w / 2 - dx}" cy="${h / 2}" r="${r * 0.96}" fill="#000"/><circle cx="${w / 2 + dx}" cy="${h / 2}" r="${r * 0.96}" fill="#000"/></g></mask></defs>
        <rect width="${w}" height="${h}" fill="#07060a" mask="url(#rsk-m)"/>`;
    };
    tegn(); lytt(window, 'resize', tegn);
    document.body.appendChild(svg);
    return svg;
  }
  function sikt() {
    const fov = lagret.fov + (T.fov - lagret.fov) * (1 - Math.pow(1 - animU, 3));
    kamera.fov = fov; kamera.updateProjectionMatrix();
    kamera.rotation.set(T.pitch, yaw0 + T.yaw, 0, 'YXZ');
  }
  return {
    start({ redusert: r = false, posisjon = null } = {}) {
      redusert = r;
      lagret = { fov: kamera.fov, pos: kamera.position.clone(), rot: kamera.rotation.clone(), quat: kamera.quaternion.clone() };
      if (posisjon) kamera.position.copy(posisjon); else kamera.position.set(2.6, 1.7, -11.0);
      const mal = sisteSlag?.sikte?.();                            // sikt mot det største skipet i synsfeltet mot nord
      if (mal) {
        const d = mal.clone().sub(kamera.position);
        T.yaw = Math.max(-1.1, Math.min(1.1, Math.atan2(-d.x, -d.z) - yaw0));
        T.pitch = Math.max(-0.25, Math.min(0.6, Math.atan2(d.y, Math.hypot(d.x, d.z))));
      }
      animU = redusert ? 1 : 0;                                    // redusert bevegelse: kutt i stedet for zoom
      maske = lagMaske();
      lytt(window, 'keydown', (e) => {
        const steg = e.shiftKey ? 0.05 : 0.015;
        if (e.key === 'ArrowLeft') T.yaw += steg; else if (e.key === 'ArrowRight') T.yaw -= steg;
        else if (e.key === 'ArrowUp') T.pitch = Math.min(0.6, T.pitch + steg); else if (e.key === 'ArrowDown') T.pitch = Math.max(-0.25, T.pitch - steg);
        else if (e.key === '+' || e.key === '=') T.fov = Math.max(3, T.fov * 0.8); else if (e.key === '-') T.fov = Math.min(16, T.fov * 1.25);
        else return;
        e.preventDefault(); sikt();
      });
      lytt(window, 'pointerdown', (e) => { drar = { x: e.clientX, y: e.clientY, yaw: T.yaw, pitch: T.pitch }; });
      lytt(window, 'pointerup', () => { drar = null; });
      lytt(window, 'pointermove', (e) => {
        if (!drar) return;
        const k = (kamera.fov * Math.PI / 180) / innerHeight;
        T.yaw = Math.max(-1.1, Math.min(1.1, drar.yaw + (e.clientX - drar.x) * k));
        T.pitch = Math.max(-0.25, Math.min(0.6, drar.pitch + (e.clientY - drar.y) * k));
        sikt();
      });
      lytt(window, 'wheel', (e) => { T.fov = Math.max(3, Math.min(16, T.fov * (e.deltaY > 0 ? 1.12 : 0.89))); sikt(); }, { passive: true });
      sikt();
    },
    oppdater(dt) {
      if (!lagret) return;
      if (animU < 1) { animU = Math.min(1, animU + dt / 0.6); sikt(); }
    },
    stopp() {                                                      // straks tilbake, uendret kamera
      if (!lagret) return;
      for (const [mal, type, fn, o] of lyttere) mal.removeEventListener(type, fn, o);
      lyttere.length = 0;
      maske?.remove(); maske = null;
      kamera.fov = lagret.fov; kamera.position.copy(lagret.pos); kamera.quaternion.copy(lagret.quat);
      kamera.updateProjectionMatrix();
      lagret = null;
    },
  };
}
