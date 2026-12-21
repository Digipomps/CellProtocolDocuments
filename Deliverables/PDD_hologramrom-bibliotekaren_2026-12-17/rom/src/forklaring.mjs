// Forklaring av det studenten ser på: tittel, kort tekst som kan utdypes, og forhåndsvisning av flater.
// Den korte teksten kollapses etter fem visninger eller når studenten har pekt, snudd og valgt tema.
// Alt lagres bare i nettleseren (localStorage). Kikkerten får bare nøytral tittel og betjening.
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const NØKKEL = 'hologramrom.forklaring';
export const TEKST = {
  graf: { tittel: 'Cellegrafen', kort: 'Hver gjennomsiktig form er en celle Bibliotekaren vet om. Trådene viser hvordan cellene henger sammen, og lyset som går langs dem er meldinger.',
    mer: 'En celle med kule inni kjører nå (instansiert); en celle med ring er lagret (persistert). Blå tråd: absorb, cellen abonnerer på den andres meldinger. Gul perlet tråd: attach. Stiplet tråd: identitet, der eieren er skjult. Kjernen gløder sterkere jo flere meldinger cellen håndterer. Cellene er gruppert etter maskin og tjeneste.' },
  celle: { tittel: n => n, kort: 'Til høyre står det du har tilgang til å se om denne cellen. Felt du ikke har tilgang til står som «ikke tilgang».',
    mer: 'Grensesnittet er nøkkelstiene cellen svarer på. Kontraktmalen viser hvilke av dem andre kan lese (r) og skrive (w). «Brukes i flatene» er sidene der cellen vises; trykk en for å se den.' },
  tema: { tittel: t => `Tema: ${t}`, kort: 'Cellene i temaet er samlet i midten. De andre er dempet.', mer: 'Trykk «Alle» for å se hele grafen igjen.' },
  bok: { tittel: 'Book 23: formålstreet', kort: 'Hvert punkt er et formål i HAVEN. Trykk et punkt for tittel, mål og forelder.', mer: 'Treet er Book 23 (haven_purpose_knowledge_base_v0.json). Du ser roten og to nivåer under.' },
  figur: { tittel: 'Figurer', kort: 'Kjernebegrepene i HAVEN og CellProtocol, i den rekkefølgen de er lettest å lære. Trykk en figur for forklaringen.', mer: 'Rad for rad: hva HAVEN er, cellen, identitet, avtale og kontrakt, resolveren, hendelser, broen, skjelettet, formål og egne data. Til slutt tillit, verdistrøm og samarbeid. Hver figur sier hvilket Book-kapittel den bygger på. Du kan be Bibliotekaren forklare figuren med Butler-knappen.' },
  kikkert: { tittel: 'Kikkert', kort: 'Piltastene flytter, + og − zoomer. Esc går tilbake.', mer: '' }
};
export class Forklaring {
  constructor(el, flateEl, flater) {
    this.el = el; this.fl = flateEl; this.flater = flater || { flater: {} };
    try { this.t = JSON.parse(localStorage.getItem(NØKKEL)) || {}; } catch { this.t = {}; }
    this.t.visninger ??= 0; this.t.gjort ??= {};
    this.åpen = null;   // brukerens eget valg i denne økten, ellers regelen
  }
  lagre() { try { localStorage.setItem(NØKKEL, JSON.stringify(this.t)); } catch {} }
  kollapset() { if (this.åpen !== null) return !this.åpen; const g = this.t.gjort; return this.t.visninger > 5 || (g.pek && g.snu && g.tema); }
  gjort(hva) { if (!this.t.gjort[hva]) { this.t.gjort[hva] = true; this.lagre(); } }
  vis(nøkkel, arg) {
    this.t.visninger++; this.lagre(); this.nøkkel = nøkkel; this.arg = arg; this.tegn();
  }
  tegn() {
    const x = TEKST[this.nøkkel]; if (!x) return;
    const tittel = typeof x.tittel === 'function' ? x.tittel(this.arg) : x.tittel;
    const kol = this.kollapset();
    this.el.dataset.kollapset = kol ? '1' : '0';
    this.el.innerHTML = `<header><h2>${esc(tittel)}</h2><button class="vis" aria-expanded="${!kol}" title="${kol ? 'Vis forklaringen' : 'Skjul forklaringen'}">${kol ? 'Hva er dette?' : 'Skjul'}</button></header>`
      + (kol ? '' : `<p class="kort">${esc(x.kort)}</p>${x.mer ? `<details><summary>Mer</summary><p>${esc(x.mer)}</p></details>` : ''}`);
    this.el.querySelector('.vis').onclick = () => { this.åpen = kol; this.tegn(); };
    this.el.hidden = false;
  }
  visFlate(navn) {
    const f = this.flater.flater[navn] || { beskrivelse: '', adresse: null, bilde: null, tilgang: 'Ukjent flate.' };
    this.fl.innerHTML = `<header><h2>${esc(navn)}</h2><button class="lukk" aria-label="Lukk forhåndsvisningen">×</button></header>`
      + (f.bilde ? `<img src="${esc(f.bilde)}" alt="Forhåndsbilde av ${esc(navn)}">` : `<div class="ingen-bilde">Ingen forhåndsvisning ennå</div>`)
      + `<p>${esc(f.beskrivelse)}</p><p class="merknad">${esc(f.tilgang)}${f.bilde && f.bildetekst ? ' ' + esc(f.bildetekst) : ''}</p>`
      + (f.adresse ? `<a class="knapp" href="${esc(f.adresse)}" target="_blank" rel="noopener">Åpne i ny fane ↗</a>` : '');
    this.fl.querySelector('.lukk').onclick = () => { this.fl.hidden = true; };
    this.fl.hidden = false;
  }
}
