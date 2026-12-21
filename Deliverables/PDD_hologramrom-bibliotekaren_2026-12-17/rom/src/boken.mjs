// AP8: kontrollpanelets andre visninger. Book 23 som radialt formålstre, og figurer Bibliotekaren kan forklare.
import * as THREE from 'three';
import { CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';

export class Boken {
  constructor(scene, { y }) {
    this.rot = new THREE.Group(); this.rot.position.y = y; this.rot.visible = false; scene.add(this.rot);
    this.plukkbare = []; this.cache = {};
  }
  tøm() {
    for (const c of [...this.rot.children]) { this.rot.remove(c); c.traverse(o => { if (o.isCSS2DObject) o.element.remove(); o.geometry?.dispose(); }); }
    this.plukkbare = [];
  }
  skjul() { this.rot.visible = false; this.tøm(); }
  async hent(url) { return this.cache[url] ??= await (await fetch(url)).json(); }

  async visBok(url) {
    const d = await this.hent(url); this.tøm(); this.rot.visible = true; this.figurModus = false;
    const valgt = d.valgt, barn = new Map();
    for (const n of valgt) { if (!barn.has(n.parent)) barn.set(n.parent, []); barn.get(n.parent).push(n); }
    const pos = new Map(); const rot = valgt.find(n => n.depth === 0);
    pos.set(rot.ref, new THREE.Vector3(0, 0, 0));
    const nivå1 = barn.get(rot.ref) || [];
    nivå1.forEach((c, i) => {
      const a = i / nivå1.length * Math.PI * 2;
      pos.set(c.ref, new THREE.Vector3(Math.cos(a) * 1.4, Math.sin(i * 1.7) * 0.35, Math.sin(a) * 1.4));
      const bb = barn.get(c.ref) || [];
      bb.forEach((g, j) => {
        const b = a + (j - (bb.length - 1) / 2) * (0.9 / Math.max(1, nivå1.length / 4)) / Math.max(1, bb.length / 3);
        const r = 2.5 + (j % 2) * 0.35;
        pos.set(g.ref, new THREE.Vector3(Math.cos(b) * r, (j / Math.max(1, bb.length - 1) - 0.5) * 1.6, Math.sin(b) * r));
      });
    });
    const linjer = [];
    for (const n of valgt) {
      const p = pos.get(n.ref); if (!p) continue;
      const m = new THREE.Mesh(new THREE.SphereGeometry([0.14, 0.08, 0.04][n.depth], 14, 10),
        new THREE.MeshBasicMaterial({ color: [0xfff2c8, 0x7ff3ff, 0xc9b6ff][n.depth], transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false }));
      m.position.copy(p); m.userData = { formaal: n }; this.rot.add(m); this.plukkbare.push(m);
      if (n.depth < 2) {
        const el = document.createElement('div'); el.className = 'merke ' + (n.depth ? 'tjeneste' : 'tjener'); el.textContent = n.title;
        const o = new CSS2DObject(el); o.position.set(0, 0.18, 0); m.add(o);
      }
      const fp = pos.get(n.parent); if (fp) linjer.push(fp, p);
    }
    const lg = new THREE.BufferGeometry().setFromPoints(linjer);
    this.rot.add(new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color: 0x9fe6ee, transparent: true, opacity: 0.35 })));
    this.antall = { vist: valgt.length, totalt: d.noderTotalt };
  }

  async visFigurer(url, vedValg) {
    const d = await this.hent(url); this.tøm(); this.rot.visible = true; this.figurModus = true; this.vedValg = vedValg;
    const last = new THREE.TextureLoader();
    d.figurer.forEach((f, i) => {
      const kol = Math.min(5, d.figurer.length), rader = Math.ceil(d.figurer.length / kol);
      const c = i % kol, r = Math.floor(i / kol), iRad = Math.min(kol, d.figurer.length - r * kol);
      const a = (c - (iRad - 1) / 2) * 0.5;
      const tx = last.load(f.fil); tx.colorSpace = THREE.SRGBColorSpace;
      const plan = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.0), new THREE.MeshBasicMaterial({ map: tx, color: 0xb8b8b8, side: THREE.DoubleSide }) /* under glødterskelen, ellers blir hvite figurer utvasket */);
      plan.position.set((c - (iRad - 1) / 2) * 1.72, ((rader - 1) / 2 - r) * 1.18, Math.abs(a) * -0.6); plan.lookAt(0, 0, 9);
      const ramme = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(1.56, 1.06)), new THREE.LineBasicMaterial({ color: 0x7ff3ff }));
      const bak = new THREE.Mesh(new THREE.PlaneGeometry(1.56, 1.06), new THREE.MeshBasicMaterial({ color: 0x9a948c, side: THREE.DoubleSide }));
      bak.position.z = -0.01; plan.add(bak);
      plan.add(ramme); plan.userData = { figur: f };
      this.rot.add(plan); this.plukkbare.push(plan);
    });
  }

  plukk(stråle) {
    const t = stråle.intersectObjects(this.plukkbare, false)[0];
    if (!t) return null;
    if (t.object.userData.figur) { this.vedValg?.(t.object.userData.figur); return null; }
    return t.object.userData.formaal;
  }
  oppdater(dt, t, kamera) {
    if (!this.rot.visible) return;
    if (!this.figurModus) this.rot.rotation.y += dt * 0.04;
    else if (kamera) for (const p of this.plukkbare) p.lookAt(kamera.position);    // figurene vender seg mot den som ser
  }
}
