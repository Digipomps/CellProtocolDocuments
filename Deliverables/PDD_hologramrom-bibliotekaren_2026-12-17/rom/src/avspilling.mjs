// Spiller av en kjent hendelsesrekke (data/hendelser.json) i ring.
// Samme hendelser skal senere komme fra Flow (skive 3); hologrammet merker ingen forskjell.
export class Avspiller {
  constructor(holo) { this.holo = holo; this.h = []; this.lengde = 60; this.t = 0; this.i = 0; this.teller = {}; }
  sett(data) { this.h = data.hendelser; this.lengde = data.lengde || 60; }
  nullstill() {
    this.t = 0; this.i = 0;
    // kanter som kobles til i rekken starter frakoblet
    for (const e of this.h) if (e.art === 'kobleTil') this.holo.frakoblet(e.fra, e.til);
  }
  oppdater(dt) {
    if (!this.h.length) return;
    this.t += dt;
    while (this.i < this.h.length && this.h[this.i].t <= this.t) this.utfør(this.h[this.i++]);
    if (this.t >= this.lengde) {
      for (const e of this.h) if (e.art === 'kobleTil') this.holo.kobleFra(e.fra, e.til);
      this.t -= this.lengde; this.i = 0;
    }
  }
  utfør(e) {
    this.teller[e.art] = (this.teller[e.art] || 0) + 1;
    const h = this.holo;
    if (e.art === 'kobleTil') h.kobleTil(e.fra, e.til);
    else if (e.art === 'kobleFra') h.kobleFra(e.fra, e.til);
    else if (e.art === 'flytStart') h.flytStart(e.fra, e.til);
    else if (e.art === 'flytStopp') h.flytStopp(e.fra, e.til);
    else if (e.art === 'rate') h.settRate(e.node, e.verdi);
  }
}
