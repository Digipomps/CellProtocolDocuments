// Romslaget: simuleringen uten grafikk (AP2).
// Alt er bestemt av frøet og tiden alene, slik at grafikken kan spørre om hvilket som helst
// tidspunkt og testene kan kjøre med falsk klokke. Ingen tidtakere, ingen løkker som venter:
// rommets requestAnimationFrame spør, simuleringen svarer.
//
// Koordinater som i rommet (three): meter, plattformen i origo, y opp, nord = -z.

export const VARIGHET_TIL_NAERMEST = 720;   // 12 minutter (Kjetil, valg 2)
export const AVSTAND_FJERN = 150;   // runde 2: synlig kamp fra første minutt (G3-simulering 17.12: 0 av 4)
export const AVSTAND_NAER = 90;
export const ROMSONE = 60;                  // ingenting fra slaget innenfor 60 m
export const YTTERGRENSE = 180;             // og ingenting utenfor 180 m (himmelkuppelen har radius ca. 200)
export const STOR_BOMBE_MIN_AVSTAND = 90;   // høyst én stor bombe per 90 s

// ---------- frøstyrt tilfeldighet ----------
export function rng(seed) {
  let a = seed >>> 0;
  return function () {                       // mulberry32
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const hash = (...n) => n.reduce((h, x) => Math.imul(h ^ (x | 0), 2654435761) >>> 0, 2166136261);
const lerp = (a, b, u) => a + (b - a) * u;
const smooth = (u) => u * u * (3 - 2 * u);

// ---------- nærhet og avstand ----------
export function naerhet(t, varighet = VARIGHET_TIL_NAERMEST) {
  const u = Math.min(1, Math.max(0, t / varighet));
  return smooth(u);
}
export function avstand(n) {
  return lerp(AVSTAND_FJERN, AVSTAND_NAER, n);
}

// ---------- flåtene ----------
const KLASSER = {
  moderskip: { lengde: [90, 120], fart: 0.4 },
  slagskip: { lengde: [50, 75], fart: 0.7 },
  baerer: { lengde: [55, 70], fart: 0.6 },
  fregatt: { lengde: [8, 15], fart: 2.5 },
  jager: { lengde: [1, 2], fart: 18 },
};

export function lagFlaater(seed = 1) {
  const r = rng(seed);
  const skip = [];
  let id = 0;
  const legg = (flaate, klasse, antall) => {
    for (let i = 0; i < antall; i++) {
      const k = KLASSER[klasse];
      skip.push({
        id: id++, flaate, klasse,
        lengde: lerp(k.lengde[0], k.lengde[1], r()),
        sektor: flaate === 'A' ? lerp(-1.6, 1.6, r()) : (r() < 0.5 ? -1 : 1) * lerp(0.3, 2.8, r()),   // B kommer fra mange kanter, A forsvarer nordsiden
        hoyde: lerp(12, 60, r()),
        radiusAvvik: flaate === 'A' ? lerp(-30, 0, r()) : lerp(0, 25, r()),   // A ligger mellom angriperne og stedet
        fase: r() * Math.PI * 2,
        fart: k.fart * lerp(0.7, 1.3, r()),
      });
    }
  };
  legg('A', 'moderskip', 1); legg('A', 'slagskip', 2); legg('A', 'baerer', 1); legg('A', 'fregatt', 3); legg('A', 'jager', 16);
  legg('B', 'slagskip', 1); legg('B', 'fregatt', 8); legg('B', 'jager', 30);
  return skip;
}

// Posisjon og retning for ett skip ved tid t. Store skip holder stilling i sin sektor og presser
// inn mot plattformen; jagere flyr løkker som går mot plattformen og ut igjen.
export function skipVed(s, t) {
  const n = naerhet(t);
  const R0 = avstand(n) + s.radiusAvvik * (s.klasse === 'jager' ? 1.6 : 1);
  let vinkel, R, y;
  if (s.klasse === 'jager') {
    const p = s.fase + t * s.fart / 60;
    vinkel = s.sektor * 0.9 + Math.sin(p) * 0.35;
    R = R0 + Math.cos(p * 1.3) * 30;
    y = s.hoyde + Math.sin(p * 0.7) * 15;
  } else {
    vinkel = s.sektor + Math.sin(s.fase + t * 0.01 * s.fart) * 0.06;
    R = R0 + Math.sin(s.fase + t * 0.02) * 6;
    y = s.hoyde + Math.sin(s.fase + t * 0.015) * 3;
  }
  R = Math.min(Math.max(R, ROMSONE + s.lengde * 0.5 + 2), YTTERGRENSE - s.lengde * 0.5);
  const pos = [Math.sin(vinkel) * R, y, -Math.cos(vinkel) * R];
  // retning: mot plattformen, med et sidesteg; jagere har mer sidebevegelse
  const mot = [-pos[0], 0, -pos[2]];
  const L = Math.hypot(mot[0], mot[2]) || 1;
  const side = s.klasse === 'jager' ? Math.sin(s.fase + t * s.fart / 40) * 0.55 : Math.sin(s.fase) * 0.25;
  const dir = [mot[0] / L + (-mot[2] / L) * side, 0, mot[2] / L + (mot[0] / L) * side];
  const D = Math.hypot(dir[0], dir[2]) || 1;
  return { pos, dir: [dir[0] / D, 0, dir[2] / D] };
}

// Vinkel (grader) mellom skipets retning og retningen mot plattformen.
export function vinkelMotStedet(s, t) {
  const { pos, dir } = skipVed(s, t);
  const mot = [-pos[0], -pos[2]];
  const L = Math.hypot(...mot) || 1;
  const c = (dir[0] * mot[0] + dir[2] * mot[1]) / L;
  return Math.acos(Math.max(-1, Math.min(1, c))) * 180 / Math.PI;
}

// ---------- våpenhendelser ----------
// Hendelser er knyttet til hele sekunder, så samme sekund gir alltid samme hendelser.
function storeBomber(seed, tMax) {
  const r = rng(hash(seed, 777));
  const ut = [];
  let t = lerp(40, 60, r());                    // første store bombe i første minutt
  while (t < tMax) {
    ut.push({ t, type: r() < 0.5 ? 'atombombe' : 'antimateriebombe' });
    t += STOR_BOMBE_MIN_AVSTAND + lerp(10, 80, r());
  }
  return ut;
}

// Et skip skytes ned omtrent hvert 70. sekund, første gang etter ca. 25 s. Det brenner, faller og
// erstattes av forsterkninger langt ute (grafikken flytter det ut igjen).
export const NEDSKUTT_VARIGHET = 18;
export function nedskutte(seed, skip, tMax) {
  const r = rng(hash(seed, 31337));
  const kandidater = skip.filter((s) => s.klasse === 'fregatt' || (s.klasse === 'slagskip' && s.flaate === 'B'));
  const ut = [];
  let t = lerp(22, 30, r());
  while (t < tMax) { ut.push({ t, type: 'nedskutt', skip: kandidater[Math.floor(r() * kandidater.length)].id, styrke: 0.6 }); t += lerp(55, 85, r()); }
  return ut;
}

export function hendelser(seed, skip, t0, t1) {
  const ut = [];
  for (const h of nedskutte(seed, skip, t1 + 1)) if (h.t >= t0 && h.t < t1) ut.push(h);
  const store = storeBomber(seed, t1 + 1);
  for (const b of store) if (b.t >= t0 && b.t < t1) ut.push({ ...b, styrke: 1 });
  const s0 = Math.floor(t0), s1 = Math.ceil(t1);
  const A = skip.filter((s) => s.flaate === 'A' && s.klasse !== 'jager');
  const B = skip.filter((s) => s.flaate === 'B' && s.klasse !== 'jager');
  for (let sek = s0; sek < s1; sek++) {
    const r = rng(hash(seed, sek));
    const n = naerhet(sek);
    const antStraaler = Math.floor(lerp(3, 6, n) + r() * 2);
    for (let i = 0; i < antStraaler; i++) {
      const fraListe = r() < 0.5 ? A : B;
      const fra = fraListe[Math.floor(r() * fraListe.length)];
      const motFlaate = fra.flaate === 'A' ? B : A;
      const til = motFlaate[Math.floor(r() * motFlaate.length)];
      const t = sek + r();
      if (t >= t0 && t < t1) ut.push({ t, type: 'straale', fra: fra.id, til: til.id, varighet: lerp(0.3, 1.2, r()) });
    }
    const antSalver = Math.floor(lerp(2, 4, n) + r() * 1.5);
    for (let i = 0; i < antSalver; i++) {
      const fraListe = r() < 0.5 ? A : B;
      const fra = fraListe[Math.floor(r() * fraListe.length)];
      const motFlaate = fra.flaate === 'A' ? B : A;
      const til = motFlaate[Math.floor(r() * motFlaate.length)];
      const t = sek + r();
      if (t >= t0 && t < t1) ut.push({ t, type: 'salve', fra: fra.id, til: til.id, antall: 8 + Math.floor(r() * 16) });
    }
    // angriperne skyter mot stedet; treffene stopper i et skjold rundt plattformen
    if (sek >= 12) {
      const antSkjold = Math.floor(lerp(0.6, 2.2, n) + r());
      for (let i = 0; i < antSkjold; i++) {
        const fra = B[Math.floor(r() * B.length)];
        const t = sek + r();
        if (t >= t0 && t < t1) ut.push({ t, type: 'skjoldtreff', fra: fra.id, avvik: [r() - 0.5, r() - 0.5] });
      }
    }
    if (r() < lerp(0.18, 0.32, n)) {
      const t = sek + r();
      const offer = skip[Math.floor(r() * skip.length)];
      if (t >= t0 && t < t1) ut.push({ t, type: 'eksplosjon', skip: offer.id, styrke: offer.klasse === 'jager' ? 0.2 : 0.5 });
    }
  }
  return ut.sort((a, b) => a.t - b.t);
}

// ---------- vrakrester ----------
export const VRAKFORMER = ['plate', 'ribbe', 'motorring', 'antenne', 'finne', 'kabel', 'kasse'];

export function vrakListe(seed, tMax) {
  const r = rng(hash(seed, 4242));
  const ut = [];
  let t = lerp(15, 35, r());
  let nr = 0;
  while (t < tMax) {
    const n = naerhet(t);
    const vinkel = lerp(-1.2, 1.2, r());
    const R = lerp(ROMSONE + 8, 140, r());
    ut.push({
      nr: nr++, start: t, varighet: lerp(18, 40, r()),
      form: VRAKFORMER[Math.floor(r() * VRAKFORMER.length)],
      formFro: hash(seed, nr, 99),                       // gir unik geometri per vrak
      storrelse: lerp(1.5, 14, r() * r()),
      vinkel, R, hoyde: lerp(4, 40, r()),
      drift: [lerp(-6, 6, r()), lerp(-1.5, 1.5, r()), lerp(-3, 3, r())],
      spinn: [lerp(-0.8, 0.8, r()) || 0.2, lerp(-0.8, 0.8, r()) || 0.2, lerp(-0.8, 0.8, r()) || 0.2],
    });
    t += lerp(60, 20, n) * lerp(0.7, 1.3, r());          // oftere jo nærmere slaget er
  }
  return ut;
}

export function vrakVed(v, t) {
  const u = t - v.start;
  if (u < 0 || u > v.varighet) return null;
  let x = Math.sin(v.vinkel) * v.R + v.drift[0] * u;
  let z = -Math.cos(v.vinkel) * v.R + v.drift[2] * u;
  const rh = Math.hypot(x, z);
  if (rh < ROMSONE + v.storrelse) { const f = (ROMSONE + v.storrelse) / rh; x *= f; z *= f; }
  if (rh > YTTERGRENSE - v.storrelse) { const f = (YTTERGRENSE - v.storrelse) / rh; x *= f; z *= f; }
  return {
    pos: [x, v.hoyde + v.drift[1] * u, z],
    rot: v.spinn.map((w) => w * u),
  };
}

// ---------- glimt ----------
// Høyst tre glimt per sekund (WCAG 2.3.1). Med redusert bevegelse: ingen store glimt.
export function begrensGlimt(liste, { maksPerSekund = 3, redusertBevegelse = false } = {}) {
  const ut = [];
  for (const h of liste) {
    const stor = h.type === 'atombombe' || h.type === 'antimateriebombe';
    if (!(stor || h.type === 'eksplosjon' || h.type === 'nedskutt')) continue;
    if (redusertBevegelse && stor) continue;
    const ettSekund = ut.filter((g) => h.t - g.t < 1);
    if (ettSekund.length >= maksPerSekund) continue;
    ut.push({ t: h.t, styrke: redusertBevegelse ? Math.min(0.3, h.styrke) : h.styrke, stor });
  }
  return ut;
}
