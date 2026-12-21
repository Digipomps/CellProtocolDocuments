// AP7: flaten for én celle (eller ett formål / én figur). Viser bare det rollens datafil inneholder;
// felt rollen får vite finnes står som «ikke tilgang».
const NAVN = { type: 'Type', tilstand: 'Tilstand', gruppe: 'Tjeneste', formaal: 'Formål', grensesnitt: 'Grensesnitt (nøkkelstier)',
  kontraktmal: 'Kontraktmal', flater: 'Brukes i flatene', rate: 'Statistikk', tema: 'Tema' };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export class Celleflate {
  constructor(el) { this.el = el; this.vedLukk = null; this.vedFlate = null; }
  settData(d) { this.d = d; this.n = new Map(d.noder.map(n => [n.id, n])); this.g = new Map(d.grupper.map(g => [g.id, g])); }
  lukk() { this.el.hidden = true; this.el.innerHTML = ''; this.aktuell = null; this.vedLukk?.(); }
  kontekst() { return this.aktuell; }
  ramme(tittel, kropp) {
    this.el.innerHTML = `<header><h2>${esc(tittel)}</h2><button class="lukk" aria-label="Lukk">×</button></header>${kropp}`;
    this.el.querySelector('.lukk').onclick = () => this.lukk();
    for (const b of this.el.querySelectorAll('.flateknapp')) b.onclick = () => this.vedFlate?.(b.dataset.flate);
    this.el.hidden = false;
  }
  verdi(k, v) {
    if (k === 'gruppe') { const s = this.g.get(v); const kont = s && this.g.get(s.forelder); return esc(s ? `${s.navn} · ${kont?.navn ?? ''}` : v); }
    if (k === 'rate') return `<table><tr><td>Flowmeldinger inn</td><td>${v.flytInn}/s</td></tr><tr><td>Flowmeldinger ut</td><td>${v.flytUt}/s</td></tr><tr><td>get</td><td>${v.get}/min</td></tr><tr><td>set</td><td>${v.set}/min</td></tr></table>`;
    if (k === 'flater' && Array.isArray(v)) return v.length ? `<ul>${v.map(x => `<li><button class="flateknapp" data-flate="${esc(x)}">${esc(x)}</button></li>`).join('')}</ul>` : '<span class="tom">ingen</span>';
    if (Array.isArray(v)) return v.length ? `<ul>${v.map(x => `<li><code>${esc(x)}</code></li>`).join('')}</ul>` : '<span class="tom">ingen</span>';
    return esc(v);
  }
  vis(id) {
    const n = this.n.get(id); if (!n) return;
    if (n.art === 'identity') {
      this.aktuell = { art: 'identitet', id };
      return this.ramme(n.persona || 'Identitet', `<p>${n.persona ? `Robotpersonaen ${esc(n.persona)} har sagt ja til å vises.` : 'Entiteten bak denne identiteten er skjult. Du ser bare at cellene har en eier.'}</p>`);
    }
    const felt = ['type', 'tilstand', 'gruppe', 'formaal', 'grensesnitt', 'kontraktmal', 'flater', 'rate', 'tema'];
    let kropp = '<dl>';
    for (const k of felt) {
      if (k in n) kropp += `<dt>${NAVN[k]}</dt><dd data-felt="${k}">${this.verdi(k, n[k])}</dd>`;
      else if ((n.ikkeTilgang || []).includes(k)) kropp += `<dt>${NAVN[k]}</dt><dd data-felt="${k}" class="nei">ikke tilgang</dd>`;
    }
    kropp += '</dl>';
    if (n.grensesnittKilde === 'syntetisk') kropp += '<p class="merknad">Nøkkelstiene og tallene er syntetiske i denne versjonen.</p>';
    if (this.d.skjulte) kropp += `<p class="merknad">Noe kan være skjult for deg.</p>`;
    this.aktuell = { art: 'celle', id, type: n.type, formaal: n.formaal };
    this.ramme(n.type || id, kropp);
  }
  visFormaal(f) {
    this.aktuell = { art: 'formaal', ref: f.ref, tittel: f.title };
    this.ramme(f.title, `<dl><dt>Referanse</dt><dd><code>${esc(f.ref)}</code></dd><dt>Forelder</dt><dd><code>${esc(f.parent ?? '—')}</code></dd>${f.goal ? `<dt>Mål</dt><dd>${esc(f.goal)}</dd>` : ''}</dl><p class="merknad">Kilde: Book 23, haven_purpose_knowledge_base_v0.json</p>`);
  }
  visFigur(f) {
    this.aktuell = { art: 'figur', id: f.id, tittel: f.tittel };
    this.ramme(f.tittel, `<p>${esc(f.forklaring)}</p><p class="merknad">Kilde: <code>${esc(f.kilde)}</code></p>`);
  }
}
