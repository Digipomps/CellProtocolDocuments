// AP4–AP5: cellegrafen som hologram.
// Organiske, avlange celler med kjerne som gløder etter aktivitet; nervetråder med lyspakker;
// absorb/attach vokser buktende fram ved tilkobling og trekker seg tilbake ved frakobling.
// Identiteter er anonyme merker; navn vises bare for robotpersona med samtykke.
// Alt drives fra rommets requestAnimationFrame. Ingen tidtakere.
import * as THREE from 'three';

const FARGE = {
  instansiert: new THREE.Color(0x7ff3ff), persistert: new THREE.Color(0xc9b6ff),
  absorb: new THREE.Color(0x6fe8ff), attach: new THREE.Color(0xffc27a), ownsCell: new THREE.Color(0xf3efe6),
};
export const VEKSTTID = 0.75;      // sekunder fra flytstart til tråden når abonnenten (mål: < 1 s)
export const TILBAKETID = 0.6;

function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
function hash(str) { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; }

const STOY = `
  vec3 m289(vec3 x){return x-floor(x*(1./289.))*289.;} vec4 m289(vec4 x){return x-floor(x*(1./289.))*289.;}
  vec4 perm(vec4 x){return m289(((x*34.)+1.)*x);}
  float snoise(vec3 p){ vec3 a=floor(p); vec3 d=p-a; d=d*d*(3.-2.*d);
    vec4 b=a.xxyy+vec4(0.,1.,0.,1.); vec4 k1=perm(b.xyxy); vec4 k2=perm(k1.xyxy+b.zzww);
    vec4 c=k2+a.zzzz; vec4 k3=perm(c); vec4 k4=perm(c+1.);
    vec4 o1=fract(k3*(1./41.)); vec4 o2=fract(k4*(1./41.));
    vec4 o3=o2*d.z+o1*(1.-d.z); vec2 o4=o3.yw*d.x+o3.xz*(1.-d.x); return o4.y*d.y+o4.x*(1.-d.y); }`;

function membranMateriale(farge, fase) {
  return new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { tid: { value: 0 }, farge: { value: farge.clone() }, fase: { value: fase }, synlig: { value: 1 }, valgt: { value: 0 }, hul: { value: 0 } },
    vertexShader: STOY + `
      uniform float tid, fase; varying vec3 vN; varying vec3 vV; varying float vS;
      void main(){
        vec3 p = position;
        float s = snoise(p*2.2 + vec3(tid*0.35 + fase));
        p += normal * (s-0.5) * 0.09;                    // langsom, organisk pulsering
        p *= 1.0 + 0.03*sin(tid*1.3 + fase*3.);
        vec4 mv = modelViewMatrix*vec4(p,1.);
        vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); vS = s;
        gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `
      uniform vec3 farge; uniform float synlig, valgt, hul; varying vec3 vN; varying vec3 vV; varying float vS;
      void main(){
        float f = pow(1.-abs(dot(vN,vV)), 2.2);
        float a = (0.06 + 0.55*f) * synlig;
        vec3 c = farge*(0.5+0.8*f) + vec3(1.,0.9,0.7)*valgt*f*0.9;
        a *= 1. - hul*0.35;
        gl_FragColor = vec4(c*(0.85+0.3*vS), a); }`,
  });
}

function kjerneMateriale(farge) {
  return new THREE.MeshBasicMaterial({ color: farge.clone(), transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false });
}

function traadMateriale(farge, art) {
  return new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { tid: { value: 0 }, farge: { value: farge.clone() }, synlig: { value: 1 }, perler: { value: art === 'attach' ? 1 : 0 }, stiplet: { value: art === 'ownsCell' ? 1 : 0 } },
    vertexShader: `varying vec2 vU; varying vec3 vN; varying vec3 vV;
      void main(){ vU=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vN=normalize(normalMatrix*normal); vV=normalize(-mv.xyz); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: `uniform float tid, synlig, perler, stiplet; uniform vec3 farge; varying vec2 vU; varying vec3 vN; varying vec3 vV;
      void main(){
        float f = pow(1.-abs(dot(vN,vV)), 1.6);
        float puls = 0.75 + 0.25*sin(vU.x*40. - tid*3.);
        float a = (0.22 + 0.7*f) * puls;
        a *= mix(1., 0.35 + 0.65*step(0.5, fract(vU.x*28.)), perler);   // attach: perlerad
        a *= mix(1., step(0.45, fract(vU.x*16.)), stiplet);             // identitet: stiplet
        gl_FragColor = vec4(farge*(0.7+0.6*f), a*synlig); }`,
  });
}

export class Hologram {
  constructor(THREEScene, { y = 4.3, skala = 1 } = {}) {
    this.rot = new THREE.Group(); this.rot.position.y = y; this.rot.scale.setScalar(skala);
    THREEScene.add(this.rot);
    this.celler = new Map(); this.kanter = []; this.grupper = new Map();
    this.plukkbare = []; this.tema = null; this.tid = 0; this.aktivitet = new Map();
    this.pakkeGeo = new THREE.SphereGeometry(0.035, 8, 6);
  }

  fjern() {
    for (const c of [...this.rot.children]) { this.rot.remove(c); c.traverse?.(o => { if (o.isCSS2DObject) o.element.remove(); o.geometry?.dispose(); o.material?.dispose?.(); }); }
    this.celler.clear(); this.kanter = []; this.grupper.clear(); this.plukkbare = [];
  }

  // ---- utlegg: tjener → tjeneste → celler, deterministisk ----
  last(data) {
    this.fjern(); this.data = data;
    const g = new Map(data.grupper.map(x => [x.id, x]));
    const tjenester = data.grupper.filter(x => x.niva === 'tjeneste' && data.noder.some(n => n.gruppe === x.id));
    const tjenerAv = s => { let k = g.get(s.forelder); return k ? g.get(k.forelder) : null; };
    const tjenere = [...new Set(tjenester.map(s => tjenerAv(s)?.id))];
    const sentrum = new Map();
    tjenere.forEach((tid, ti) => {
      const mine = tjenester.filter(s => tjenerAv(s)?.id === tid);
      const tx = tjenere.length === 1 ? 0 : (ti === 0 ? -0.9 : 2.0);
      mine.forEach((s, si) => {
        const a = (si / Math.max(1, mine.length)) * Math.PI * 2 + ti;
        const rr = mine.length === 1 ? 0 : 1.25;
        sentrum.set(s.id, new THREE.Vector3(tx + Math.cos(a) * rr * 0.8, Math.sin(a) * rr * 0.9, Math.sin(a + 1.3) * rr * 0.6));
      });
    });
    // midtstill hele grafen i hologrammet
    const midt = [...sentrum.values()].reduce((a, b) => a.add(b), new THREE.Vector3()).multiplyScalar(1 / Math.max(1, sentrum.size));
    for (const v of sentrum.values()) v.sub(midt);
    tjenere.forEach((tid, ti) => {
      const mine = tjenester.filter(s => tjenerAv(s)?.id === tid);
      const pts = mine.map(s => sentrum.get(s.id));
      const c = pts.reduce((a, b) => a.add(b), new THREE.Vector3()).multiplyScalar(1 / pts.length);
      const radius = Math.max(1.0, ...pts.map(p => p.distanceTo(c) + 0.95));
      const boble = new THREE.Mesh(new THREE.SphereGeometry(radius, 40, 24), membranMateriale(new THREE.Color(0x335c66), ti));
      boble.material.uniforms.synlig.value = 0.35; boble.position.copy(c);
      boble.userData = { art: 'tjener', id: tid, navn: g.get(tid)?.navn };
      this.rot.add(boble); this.grupper.set(tid, boble);
    });
    for (const s of tjenester) {
      const ring = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.008, 6, 64), new THREE.MeshBasicMaterial({ color: 0x9fe6ee, transparent: true, opacity: 0.25 }));
      ring.position.copy(sentrum.get(s.id)); ring.rotation.x = Math.PI / 2;
      ring.userData = { art: 'tjeneste', id: s.id, navn: s.navn, kontainer: g.get(s.forelder)?.navn };
      this.rot.add(ring); this.grupper.set(s.id, ring);
    }

    const celler = data.noder.filter(n => n.art === 'cell');
    for (const s of tjenester) {
      const mine = celler.filter(n => n.gruppe === s.id);
      mine.forEach((n, i) => {
        // fibonacci-kule rundt tjenestesenteret
        const k = mine.length, yy = 1 - (i + 0.5) / k * 2, rr = Math.sqrt(1 - yy * yy), th = i * 2.399963;
        const rad = 0.35 + 0.09 * k ** 0.5;
        const p = sentrum.get(s.id).clone().add(new THREE.Vector3(Math.cos(th) * rr * rad, yy * rad, Math.sin(th) * rr * rad));
        this.lagCelle(n, p);
      });
    }
    // identiteter utenfor cellene de eier
    for (const n of data.noder.filter(n => n.art === 'identity')) {
      const eid = data.kanter.filter(k => k.fra === n.id).map(k => this.celler.get(k.til)).filter(Boolean);
      if (!eid.length) continue;
      const c = eid.reduce((a, b) => a.add(b.hjem), new THREE.Vector3()).multiplyScalar(1 / eid.length);
      const p = c.clone().add(c.clone().normalize().multiplyScalar(0.9)).add(new THREE.Vector3(0, 0.35, 0));
      this.lagIdentitet(n, p);
    }
    for (const k of data.kanter) this.lagKant(k);
  }

  lagCelle(n, p) {
    const r = rng(hash(n.id)), aktiv = n.tilstand !== 'persistert';
    const farge = aktiv ? FARGE.instansiert : FARGE.persistert;
    const g = new THREE.Group(); g.position.copy(p);
    const geo = new THREE.SphereGeometry(0.13, 28, 18); geo.scale(1, 1.9, 1);
    const hud = new THREE.Mesh(geo, membranMateriale(farge, r() * 10));
    hud.rotation.set(r() * 3, r() * 3, r() * 3);
    hud.material.uniforms.hul.value = aktiv ? 0 : 1;
    g.add(hud);
    // kjerne: lysende for instansiert, hul ring for persistert
    let kjerne;
    if (aktiv) kjerne = new THREE.Mesh(new THREE.SphereGeometry(0.045, 12, 8), kjerneMateriale(new THREE.Color(0xfff2c8)));
    else { kjerne = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.012, 6, 24), kjerneMateriale(new THREE.Color(0x9e90c8))); kjerne.material.opacity = 0.55; }
    hud.add(kjerne);
    hud.userData = { art: 'celle', id: n.id };
    g.userData = { node: n };
    this.rot.add(g); this.plukkbare.push(hud);
    const grunnrate = n.rate ? n.rate.flytInn + n.rate.flytUt : (aktiv ? 4 : 0);
    this.celler.set(n.id, { node: n, gruppe: g, hud, kjerne, hjem: p.clone(), maal: p.clone(), aktiv, grunnrate, rate: grunnrate, blink: 0 });
  }

  lagIdentitet(n, p) {
    const g = new THREE.Group(); g.position.copy(p);
    const merke = new THREE.Mesh(new THREE.OctahedronGeometry(0.09, 0),
      new THREE.MeshBasicMaterial({ color: n.persona ? 0xffd9a0 : 0xe9e4da, wireframe: true, transparent: true, opacity: 0.8 }));
    g.add(merke); merke.userData = { art: 'identitet', id: n.id };
    g.userData = { node: n };
    this.rot.add(g); this.plukkbare.push(merke);
    this.celler.set(n.id, { node: n, gruppe: g, hud: merke, kjerne: null, hjem: p.clone(), maal: p.clone(), aktiv: false, grunnrate: 0, rate: 0, blink: 0, identitet: true });
  }

  lagKant(k) {
    const a = this.celler.get(k.fra), b = this.celler.get(k.til);
    if (!a || !b) return;
    const farge = FARGE[k.art] || FARGE.absorb;
    const mat = traadMateriale(farge, k.art);
    const mesh = new THREE.Mesh(new THREE.BufferGeometry(), mat);
    this.rot.add(mesh);
    const r = rng(hash(k.fra + k.til));
    const e = {
      k, a, b, mesh, mat, r: k.art === 'ownsCell' ? 0.008 : (k.art === 'attach' ? 0.016 : 0.022),
      buk: new THREE.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).normalize(), fase: r() * 6,
      fremdrift: 1, retning: 0, alder: 99, flyt: k.art !== 'ownsCell', rate: k.rate ?? 2, pakker: [],
    };
    this.kanter.push(e);
    this.byggKant(e, true);
  }

  // Kurve fra a til b. Under vekst bukter den seg med en svingning som dempes ut.
  kurve(e) {
    const p0 = e.a.gruppe.position, p3 = e.b.gruppe.position;
    const d = p0.distanceTo(p3);
    const midt = p0.clone().lerp(p3, 0.5);
    const ut = midt.clone().normalize().multiplyScalar(0.18 * d);
    const vekst = e.retning !== 0 ? Math.exp(-e.alder * 4) : 0;
    const svai = e.buk.clone().multiplyScalar(0.06 * d + 0.25 * d * vekst);
    const pts = [];
    const N = 6;
    for (let i = 0; i <= N; i++) {
      const u = i / N;
      const p = p0.clone().lerp(p3, u);
      const bue = Math.sin(Math.PI * u);
      p.add(ut.clone().multiplyScalar(bue));
      const slang = Math.sin(u * Math.PI * 3 + this.tid * 2.2 + e.fase) * bue;
      p.add(svai.clone().multiplyScalar(slang));
      pts.push(p);
    }
    return new THREE.CatmullRomCurve3(pts);
  }

  byggKant(e) {
    e.kurven = this.kurve(e);
    const ny = new THREE.TubeGeometry(e.kurven, 64, e.r, 6, false);
    e.mesh.geometry.dispose(); e.mesh.geometry = ny;
    const per = 6 * 6;              // indekser per lengdesegment (radialSegments * 6)
    e.mesh.geometry.setDrawRange(0, Math.round(64 * e.fremdrift) * per);
    e.mesh.visible = e.fremdrift > 0.001;
  }

  // ---- hendelser fra avspillingen (og senere Flow) ----
  kobleTil(fra, til) {
    const e = this.finnKant(fra, til); if (!e) return;
    e.retning = 1; e.alder = 0; e.flyt = false; if (e.fremdrift >= 1) e.fremdrift = 0;
  }
  kobleFra(fra, til) { const e = this.finnKant(fra, til); if (!e) return; e.retning = -1; e.alder = 0; e.flyt = false; }
  flytStart(fra, til) {
    const e = this.finnKant(fra, til); if (!e) return;
    e.flyt = true;
    if (e.fremdrift < 1 && e.retning !== 1) { e.retning = 1; e.alder = 0; }
  }
  flytStopp(fra, til) { const e = this.finnKant(fra, til); if (e) e.flyt = false; }
  settRate(node, v) { const c = this.celler.get(node); if (c) c.rate = v; }
  frakoblet(fra, til) { const e = this.finnKant(fra, til); if (e) { e.fremdrift = 0; e.retning = 0; e.flyt = false; this.byggKant(e); } }
  finnKant(fra, til) { return this.kanter.find(e => e.k.fra === fra && e.k.til === til && e.k.art !== 'ownsCell'); }

  // ---- tema: medlemmene samles midt i hologrammet, resten dempes ----
  settTema(navn) {
    this.tema = navn;
    const med = [...this.celler.values()].filter(c => !navn || (c.node.tema || []).includes(navn));
    med.forEach((c, i) => {
      if (!navn) { c.maal.copy(c.hjem); return; }
      const k = med.length, yy = 1 - (i + 0.5) / k * 2, rr = Math.sqrt(1 - yy * yy), th = i * 2.399963;
      c.maal.set(Math.cos(th) * rr * 0.75, yy * 0.75, Math.sin(th) * rr * 0.75);
    });
    for (const c of this.celler.values()) if (!med.includes(c)) c.maal.copy(c.hjem);
  }

  velg(id) {
    for (const [cid, c] of this.celler) if (c.hud.material.uniforms) c.hud.material.uniforms.valgt.value = cid === id ? 1 : 0;
    this.valgt = id;
  }

  antallPakker() { return this.kanter.reduce((s, e) => s + e.pakker.filter(p => p.visible).length, 0); }

  oppdater(dt, t) {
    this.tid = t;
    this.rot.rotation.y += dt * 0.03;
    const temaAktiv = !!this.tema;
    for (const c of this.celler.values()) {
      c.gruppe.position.lerp(c.maal, 1 - Math.exp(-dt * 3));
      const iTema = !temaAktiv || (c.node.tema || []).includes(this.tema);
      const synlig = iTema ? 1 : 0.15;
      const u = c.hud.material.uniforms;
      if (u) { u.tid.value = t; u.synlig.value += (synlig - u.synlig.value) * Math.min(1, dt * 4); }
      else c.hud.material.opacity = 0.8 * synlig;
      if (c.kjerne && c.aktiv) {
        // gløden følger raten: tre nivåer gir målbart ulik lysstyrke (test.hologram.glod-niva)
        const niva = Math.min(1, Math.log1p(c.rate) / Math.log1p(60));
        c.blink = Math.max(0, c.blink - dt * 2.5);
        const lys = 0.25 + 0.75 * niva + 0.6 * c.blink;
        c.kjerne.material.color.setRGB(1.0 * lys, 0.93 * lys, 0.75 * lys);
        c.kjerne.scale.setScalar(0.8 + 0.6 * niva + 0.3 * Math.sin(t * (2 + niva * 6)) * niva);
        c.kjerne.material.opacity = 0.9 * synlig;
      }
      c.gruppe.rotation.y = Math.sin(t * 0.3 + c.hjem.x) * 0.2;
    }
    for (const e of this.kanter) {
      e.alder += dt;
      if (e.retning === 1) { e.fremdrift = Math.min(1, e.fremdrift + dt / VEKSTTID); if (e.fremdrift >= 1 && e.alder > 1.2) e.retning = 0; }
      else if (e.retning === -1) { e.fremdrift = Math.max(0, e.fremdrift - dt / TILBAKETID); if (e.fremdrift <= 0) e.retning = 0; }
      const beveger = e.retning !== 0 || e.a.gruppe.position.distanceToSquared(e.a.maal) > 1e-5 || e.b.gruppe.position.distanceToSquared(e.b.maal) > 1e-5;
      if (beveger || (Math.floor(t * 15) !== e.sist)) { e.sist = Math.floor(t * 15); this.byggKant(e); }   // tråden svaier også i ro, 15 nye former i sekundet
      const iTema = !temaAktiv || ((e.a.node.tema || []).includes(this.tema) && (e.b.node.tema || []).includes(this.tema));
      e.mat.uniforms.tid.value = t;
      e.mat.uniforms.synlig.value += ((iTema ? 1 : 0.1) - e.mat.uniforms.synlig.value) * Math.min(1, dt * 4);
      // lyspakker: antall og fart etter raten, bare når flyt går og tråden er hel
      const vil = e.flyt && e.fremdrift >= 1 && e.k.art !== 'ownsCell' ? Math.min(6, Math.ceil(e.rate / 1.2)) : 0;
      while (e.pakker.length < vil) {
        const p = new THREE.Mesh(this.pakkeGeo, new THREE.MeshBasicMaterial({ color: e.mat.uniforms.farge.value.clone().lerp(new THREE.Color(1, 1, 1), 0.5), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
        p.userData.u = e.pakker.length / Math.max(1, vil); this.rot.add(p); e.pakker.push(p);
      }
      e.pakker.forEach((p, i) => {
        p.visible = i < vil;
        if (!p.visible) return;
        p.userData.u = (p.userData.u + dt * (0.18 + e.rate * 0.04)) % 1;
        p.position.copy(e.kurven.getPointAt(p.userData.u));
        p.material.opacity = Math.sin(Math.PI * p.userData.u) * 0.9 * e.mat.uniforms.synlig.value;
        if (p.userData.u > 0.97) e.b.blink = Math.min(1, e.b.blink + 0.15);
      });
    }
  }
}
