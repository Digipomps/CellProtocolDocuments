// AP3: himmel, dybde, plattformen av svart marmor, rekkverk, portal og fremviser.
// Koordinater: meter, y opp. Plattform r=12 i origo, portal ved z=+12,2.
import * as THREE from 'three';

export const R = 12;
export const PORTAL_Z = 12.2;
export const HOLO_Y = 4.3;

function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// Verdiestøy på lerret for marmoråre (kjøres én gang ved lasting)
function marmorLerret(maske, str = 2048) {
  const c = document.createElement('canvas'); c.width = c.height = str;
  const g = c.getContext('2d');
  const r = rng(23);
  g.fillStyle = '#07080b'; g.fillRect(0, 0, str, str);
  // årer: myke kurver i to lag
  for (let lag = 0; lag < 2; lag++) {
    for (let i = 0; i < (lag ? 70 : 26); i++) {
      g.beginPath();
      let x = r() * str, y = r() * str, a = r() * Math.PI * 2;
      g.moveTo(x, y);
      for (let k = 0; k < 40; k++) {
        a += (r() - 0.5) * 0.5; x += Math.cos(a) * str / 60; y += Math.sin(a) * str / 60;
        g.lineTo(x, y);
      }
      g.strokeStyle = lag ? `rgba(120,130,150,${0.04 + r() * 0.05})` : `rgba(170,175,190,${0.07 + r() * 0.08})`;
      g.lineWidth = lag ? 0.6 + r() * 1.2 : 1.5 + r() * 3;
      g.stroke();
    }
  }
  // hvit marmor-innlegg der masken er lys
  if (maske) {
    const m = document.createElement('canvas'); m.width = m.height = str;
    const mg = m.getContext('2d'); mg.drawImage(maske, 0, 0, str, str);
    const md = mg.getImageData(0, 0, str, str).data;
    const od = g.getImageData(0, 0, str, str); const d = od.data;
    for (let i = 0; i < d.length; i += 4) {
      const v = md[i] / 255;
      if (v > 0.02) {
        const n = 228 + ((i * 2654435761) >>> 24) % 20;   // svak kornstruktur i den hvite marmoren
        d[i] = d[i] * (1 - v) + n * v; d[i + 1] = d[i + 1] * (1 - v) + (n - 4) * v; d[i + 2] = d[i + 2] * (1 - v) + (n - 12) * v;
      }
    }
    g.putImageData(od, 0, 0);
  }
  return c;
}

export function lagHimmel(scene) {
  const geo = new THREE.SphereGeometry(400, 48, 32);
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { tid: { value: 0 }, demp: { value: 0 } },
    vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `
      varying vec3 vP; uniform float tid; uniform float demp;
      float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
        return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
      void main(){
        float y = vP.y;
        vec3 zenit = vec3(0.02,0.05,0.10), midt = vec3(0.07,0.17,0.24), horisont = vec3(0.92,0.58,0.42), dyp = vec3(0.03,0.03,0.07);
        vec3 c = y > 0. ? mix(horisont, midt, smoothstep(0.,0.18,y)) : mix(horisont*0.45, dyp, smoothstep(0.,-0.4,y));
        c = y > 0.35 ? mix(midt, zenit, smoothstep(0.35,0.95,y)) : c;
        if (y < 0.02) {                       // skyhav under plattformen, lag på lag
          float a0 = atan(vP.z, vP.x);
          float sky = 0.;
          for (int i = 0; i < 3; i++) { float fi = float(i);
            sky += n(vec2(a0*(5.+fi*4.), y*(30.+fi*20.)) + vec2(tid*0.002*(fi+1.), fi*7.)) * (0.55 - fi*0.15); }
          vec3 skyfarge = mix(vec3(0.78,0.52,0.46), vec3(0.20,0.18,0.30), smoothstep(0.,-0.3,y));
          c = mix(c, skyfarge, smoothstep(0.35,0.8,sky) * smoothstep(-0.6,-0.02,y));
        }
        // flate skybånd i Moebius-stil
        float a = atan(vP.z, vP.x);
        float band = n(vec2(a*6., y*28.) + vec2(tid*0.004, 0.)) * smoothstep(0.02,0.12,y) * (1.-smoothstep(0.18,0.4,y));
        c = mix(c, vec3(1.0,0.78,0.60), band*0.30);
        // stjerner høyt oppe
        vec2 sp = vec2(a*180., y*180.); float s = step(0.997, h(floor(sp))) * smoothstep(0.35,0.8,y);
        c += s*0.8;
        c *= 1. - demp*0.35;
        gl_FragColor = vec4(c,1.);
      }`,
  });
  const himmel = new THREE.Mesh(geo, mat); himmel.renderOrder = -10; scene.add(himmel);
  return himmel;
}

export function lagDybde(scene) {
  // Svevende steinøyer på avstand (parallakse og målestokk) og støv rundt plattformen.
  const g = new THREE.Group(); const r = rng(5);
  const stein = new THREE.MeshStandardMaterial({ color: 0x8a7464, roughness: 0.95, flatShading: true });
  const topp = new THREE.MeshStandardMaterial({ color: 0x6f8a7a, roughness: 1, flatShading: true });
  for (let i = 0; i < 14; i++) {
    const s = 1.2 + r() * 3.5;
    const geo = new THREE.IcosahedronGeometry(s, 1);
    const p = geo.attributes.position;
    for (let k = 0; k < p.count; k++) { const y = p.getY(k); p.setY(k, y > 0 ? y * 0.35 : y * (1.4 + r())); p.setX(k, p.getX(k) * (0.9 + r() * 0.3)); }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, stein);
    const lokk = new THREE.Mesh(new THREE.CylinderGeometry(s * 0.95, s * 0.98, 0.25, 9), topp); lokk.position.y = s * 0.33;
    m.add(lokk);
    const a = r() * Math.PI * 2, d = 52 + r() * 8;
    m.position.set(Math.cos(a) * d, -14 + r() * 20, Math.sin(a) * d);
    m.userData.svev = { fase: r() * 6.28, amp: 0.3 + r() * 0.6 };
    g.add(m);
  }
  const N = 900, pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    const a = r() * Math.PI * 2, d = 3 + r() * 34;
    pos.set([Math.cos(a) * d, -4 + r() * 18, Math.sin(a) * d], i * 3);
  }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const st = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffe2c2, size: 0.05, transparent: true, opacity: 0.55, depthWrite: false }));
  g.add(st);
  scene.add(g);
  return {
    oppdater(t) {
      for (const m of g.children) if (m.userData.svev) m.position.y += Math.sin(t * 0.25 + m.userData.svev.fase) * 0.002 * m.userData.svev.amp;
      st.rotation.y = t * 0.004;
    },
  };
}

export async function lagPlattform(scene, teks) {
  const g = new THREE.Group();
  const lastBilde = src => new Promise((ok, feil) => { const i = new Image(); i.onload = () => ok(i); i.onerror = feil; i.src = src; });
  const maske = await lastBilde(teks.gulv);
  const marmor = new THREE.CanvasTexture(marmorLerret(maske)); marmor.colorSpace = THREE.SRGBColorSpace; marmor.anisotropy = 8;
  const sortMarmor = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: marmor, roughness: 0.32, clearcoat: 0.6, clearcoatRoughness: 0.25 });
  const kant = new THREE.MeshStandardMaterial({ color: 0x0b0c10, roughness: 0.45 });
  const hvit = new THREE.MeshStandardMaterial({ color: 0xece6da, roughness: 0.4 });
  const messing = new THREE.MeshStandardMaterial({ color: 0xc89b52, metalness: 0.9, roughness: 0.3 });

  // gulv: skive med UV i planet
  const gulv = new THREE.Mesh(new THREE.CircleGeometry(R, 128), sortMarmor);
  gulv.rotation.x = -Math.PI / 2; gulv.receiveShadow = true; g.add(gulv);
  // kant og omvendt kjegle under (plattformen svever)
  const sarg = new THREE.Mesh(new THREE.CylinderGeometry(R, R, 0.6, 128, 1, true), kant); sarg.position.y = -0.3; g.add(sarg);
  const fot = new THREE.Mesh(new THREE.ConeGeometry(R, 9, 64, 1, true), kant); fot.rotation.x = Math.PI; fot.position.y = -0.6 - 4.5; g.add(fot);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(R, 0.06, 8, 160), hvit); ring.rotation.x = Math.PI / 2; ring.position.y = 0.01; g.add(ring);

  // rekkverk med åpning mot portalen (z+)
  const frise = await lastBilde(teks.frise);
  const fc = document.createElement('canvas'); fc.width = frise.width; fc.height = frise.height;
  const fg = fc.getContext('2d'); fg.fillStyle = '#0a0b0e'; fg.fillRect(0, 0, fc.width, fc.height);
  fg.globalCompositeOperation = 'lighter'; fg.drawImage(frise, 0, 0);
  const ft = new THREE.CanvasTexture(fc); ft.wrapS = THREE.RepeatWrapping; ft.repeat.set(6, 1); ft.colorSpace = THREE.SRGBColorSpace;
  const aapning = 0.42;                    // radianer på hver side av z+
  const start = aapning, lengde = Math.PI * 2 - 2 * aapning;   // vinkel fra +z mot +x, som CylinderGeometry
  const r2 = R - 0.35;
  const band = new THREE.Mesh(new THREE.CylinderGeometry(r2, r2, 0.42, 160, 1, true, start, lengde),
    new THREE.MeshStandardMaterial({ map: ft, roughness: 0.5, side: THREE.DoubleSide }));
  band.position.y = 0.72; g.add(band);
  const bue = new THREE.CatmullRomCurve3(Array.from({ length: 97 }, (_, i) => {
    const a = start + lengde * i / 96; return new THREE.Vector3(Math.sin(a) * r2, 1.0, Math.cos(a) * r2);
  }));
  const topp = new THREE.Mesh(new THREE.TubeGeometry(bue, 300, 0.07, 10, false), messing);
  g.add(topp);
  const stolper = 36;
  for (let i = 0; i <= stolper; i++) {
    const a = start + lengde * i / stolper;
    const s = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, 1.0, 8), i % 3 ? kant : messing);
    s.position.set(Math.sin(a) * r2, 0.5, Math.cos(a) * r2); g.add(s);
  }

  // portal: ring og virvlende flate
  const portal = new THREE.Group(); portal.position.set(0, 0, PORTAL_Z);
  const pr = new THREE.Mesh(new THREE.TorusGeometry(2.1, 0.16, 16, 96), messing); pr.position.y = 2.3; portal.add(pr);
  const pr2 = new THREE.Mesh(new THREE.TorusGeometry(2.35, 0.05, 8, 96), hvit); pr2.position.y = 2.3; portal.add(pr2);
  const virvel = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
    uniforms: { tid: { value: 0 }, styrke: { value: 1 } },
    vertexShader: `varying vec2 vU; void main(){ vU=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `varying vec2 vU; uniform float tid, styrke;
      void main(){ vec2 p=vU*2.-1.; float r=length(p), a=atan(p.y,p.x);
        float s = sin(a*5. + r*14. - tid*1.6)*0.5+0.5;
        float m = smoothstep(1.,0.85,r);
        vec3 c = mix(vec3(0.95,0.62,0.40), vec3(0.35,0.85,0.9), s);
        gl_FragColor = vec4(c, m*(0.05+0.10*s)*styrke); }`,
  });
  const flate = new THREE.Mesh(new THREE.CircleGeometry(2.05, 64), virvel); flate.position.y = 2.3; portal.add(flate);
  for (const x of [-2.1, 2.1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.3, 0.5, 10), kant); p.position.set(x, 0.25, 0); portal.add(p); }
  g.add(portal);

  // fremviser i midten: sokkel, messingringer, lyskjegle
  const sokkel = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.5, 1.1, 48), kant); sokkel.position.y = 0.55; g.add(sokkel);
  for (const [y, r] of [[1.12, 1.12], [0.3, 1.42]]) { const t = new THREE.Mesh(new THREE.TorusGeometry(r, 0.05, 8, 96), messing); t.rotation.x = Math.PI / 2; t.position.y = y; g.add(t); }
  const linse = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.6, 0.18, 32),
    new THREE.MeshStandardMaterial({ color: 0x9ff4ff, emissive: 0x3fd0e0, emissiveIntensity: 1.2 })); linse.position.y = 1.2; g.add(linse);
  const kjegle = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 0.5, HOLO_Y - 1.2 + 1.2, 48, 1, true),
    new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      uniforms: { tid: { value: 0 } },
      vertexShader: `varying vec2 vU; void main(){ vU=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
      fragmentShader: `varying vec2 vU; uniform float tid;
        void main(){ float a = (1.-vU.y)*0.05 + 0.008; float s = 0.75+0.25*sin(vU.x*60.+tid*0.8);
          gl_FragColor = vec4(vec3(0.45,0.92,1.0)*s, a*(1.-smoothstep(0.85,1.,vU.y))); }`,
    }));
  kjegle.position.y = 1.2 + (HOLO_Y - 1.2 + 1.2) / 2; g.add(kjegle);

  // liten skrå messingpult mot portalen
  const pult = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.08, 0.6), messing); pult.position.set(0, 1.05, 2.4); pult.rotation.x = -0.45; g.add(pult);
  const pfot = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.14, 1.0, 10), kant); pfot.position.set(0, 0.5, 2.4); g.add(pfot);

  scene.add(g);
  return {
    gruppe: g, portal, virvel, kjegle,
    oppdater(t) { virvel.uniforms.tid.value = t; kjegle.material.uniforms.tid.value = t; },
  };
}
