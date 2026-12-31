// Lyd i hologramrommet (Kjetil 17.12 21:32Z): diskré lav sci-fi-musikk, og fjerne drønn og skudd
// når slaget blinker. Alt lages med Web Audio i nettleseren (ingen lydfiler, ingen lisens).
// Ingen tidtakere: musikken er faste oscillatorer med langsomme LFO-er, og drønnene utløses av
// slagets blink-hendelser og planlegges på lydklokka.
const NØKKEL = 'hologramrom.lyd';
export class Lyd {
  constructor() {
    const s = (() => { try { return JSON.parse(localStorage.getItem(NØKKEL)) || {}; } catch { return {}; } })();
    this.musikk = s.musikk !== false; this.effekter = s.effekter !== false; this.ctx = null;
  }
  lagre() { try { localStorage.setItem(NØKKEL, JSON.stringify({ musikk: this.musikk, effekter: this.effekter })); } catch {} }
  // Nettleseren tillater lyd først etter en handling fra brukeren.
  start() {
    if (this.ctx) { if (this.ctx.state === 'suspended') this.ctx.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    const c = this.ctx = new AC();
    this.ut = c.createDynamicsCompressor(); this.ut.connect(c.destination);
    this.mBuss = c.createGain(); this.mBuss.gain.value = this.musikk ? 0.11 : 0; this.mBuss.connect(this.ut);
    this.eBuss = c.createGain(); this.eBuss.gain.value = this.effekter ? 0.5 : 0; this.eBuss.connect(this.ut);
    // klang: kort støyimpuls som etterklang for drønnene
    const len = c.sampleRate * 3.5, ir = c.createBuffer(2, len, c.sampleRate);
    for (let k = 0; k < 2; k++) { const d = ir.getChannelData(k); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3); }
    this.klang = c.createConvolver(); this.klang.buffer = ir; this.klang.connect(this.eBuss);
    this.støy = c.createBuffer(1, c.sampleRate * 2, c.sampleRate); const n = this.støy.getChannelData(0); for (let i = 0; i < n.length; i++) n[i] = Math.random() * 2 - 1;
    this.lagMusikk();
  }
  lagMusikk() {
    const c = this.ctx, filt = c.createBiquadFilter(); filt.type = 'lowpass'; filt.frequency.value = 520; filt.Q.value = 0.7; filt.connect(this.mBuss);
    const lfoF = c.createOscillator(), lfoFg = c.createGain(); lfoF.frequency.value = 0.023; lfoFg.gain.value = 260; lfoF.connect(lfoFg).connect(filt.frequency); lfoF.start();
    // D-moll-aktig klang: D2, A2, D3, F3, C4, med svak detuning og hver sin langsomme svell
    [[73.42, 0.9], [110, 0.6], [146.83, 0.45], [174.61, 0.3], [261.63, 0.16]].forEach(([f, v], i) => {
      for (const d of [-4, 5]) {
        const o = c.createOscillator(); o.type = i < 2 ? 'sawtooth' : 'triangle'; o.frequency.value = f; o.detune.value = d;
        const g = c.createGain(); g.gain.value = v * 0.25;
        const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = 0.031 + i * 0.017 + (d > 0 ? 0.004 : 0); lg.gain.value = v * 0.22;
        l.connect(lg).connect(g.gain); o.connect(g).connect(filt); o.start(); l.start();
      }
    });
    // dyp sub-tone som puster
    const sub = c.createOscillator(), sg = c.createGain(), sl = c.createOscillator(), slg = c.createGain();
    sub.frequency.value = 36.7; sg.gain.value = 0.35; sl.frequency.value = 0.05; slg.gain.value = 0.25; sl.connect(slg).connect(sg.gain); sub.connect(sg).connect(this.mBuss); sub.start(); sl.start();
  }
  settMusikk(v) { this.musikk = v; this.lagre(); if (this.ctx) this.mBuss.gain.setTargetAtTime(v ? 0.11 : 0, this.ctx.currentTime, 0.6); }
  settEffekter(v) { this.effekter = v; this.lagre(); if (this.ctx) this.eBuss.gain.setTargetAtTime(v ? 0.5 : 0, this.ctx.currentTime, 0.2); }
  // Kalles når slaget blinker. styrke 0..1; nær 0..1 (hvor nær slaget er). Lyden kommer forsinket, som fra langt unna.
  blink(styrke, nær = 0) {
    if (!this.ctx || !this.effekter || this.ctx.state !== 'running') return;
    const c = this.ctx, t = c.currentTime + 0.6 + (1 - nær) * 1.6 + Math.random() * 0.4;
    if (styrke > 0.45) this.drønn(t, Math.min(1, styrke)); else this.skudd(t, styrke);
  }
  // Hendelser fra slaget (slag.lytt): type, styrke, avstand (60–180 m), retning (enhetsvektor fra plattformen).
  hendelse(h) {
    if (!this.ctx || !this.effekter || this.ctx.state !== 'running' || this.redusert) return;
    const c = this.ctx, t = c.currentTime + Math.min(0.6, (h.avstand || 120) / 340);
    const s = Math.max(0, Math.min(1, (h.styrke ?? 0.5) * (1 - (h.avstand || 120) / 200)));
    if (s <= 0.01) return;
    // «innimellom»: bare en del av de små skuddene høres, alle store drønn
    if ((h.type === 'salve' || h.type === 'straale' || h.type === 'skjoldtreff') && Math.random() > 0.3) return;
    const pan = c.createStereoPanner ? c.createStereoPanner() : null; if (pan) pan.pan.value = Math.max(-1, Math.min(1, (h.retning?.[0] || 0)));
    const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 400 + 3200 * (1 - ((h.avstand || 120) - 60) / 120);
    const inn = c.createGain(); inn.connect(lp); if (pan) { lp.connect(pan); pan.connect(this.eBuss); pan.connect(this.klang); } else { lp.connect(this.eBuss); lp.connect(this.klang); }
    const ut = this.dest; this.dest = inn;
    switch (h.type) {
      case 'atombombe': case 'antimateriebombe': this.drønn(t, 1, 5); break;
      case 'eksplosjon': case 'nedskutt': this.drønn(t, Math.max(0.5, s * 1.6), 2.6); break;
      case 'straale': this.stråle(t, s); break;
      case 'skjoldtreff': this.skudd(t, s, 300); break;
      default: this.skudd(t, s);
    }
    this.dest = ut;
  }
  stråle(t, s) {
    const c = this.ctx, o = c.createOscillator(), g = c.createGain(); o.type = 'sawtooth';
    o.frequency.setValueAtTime(220, t); o.frequency.linearRampToValueAtTime(180, t + 0.8);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.04 + 0.06 * s, t + 0.08); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.9);
    o.connect(g).connect(this.dest); o.start(t); o.stop(t + 1);
  }
  drønn(t, s, varighet = 2.6) {
    const c = this.ctx, src = c.createBufferSource(); src.buffer = this.støy;
    const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(260, t); lp.frequency.exponentialRampToValueAtTime(45, t + 2.2);
    const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.5 * s, t + 0.05); g.gain.exponentialRampToValueAtTime(0.0001, t + varighet);
    src.connect(lp).connect(g); this.kobl(g); src.start(t); src.stop(t + varighet + 0.2);
    const o = c.createOscillator(), og = c.createGain(); o.frequency.setValueAtTime(58, t); o.frequency.exponentialRampToValueAtTime(28, t + 1.5);
    og.gain.setValueAtTime(0.0001, t); og.gain.exponentialRampToValueAtTime(0.4 * s, t + 0.03); og.gain.exponentialRampToValueAtTime(0.0001, t + 1.8);
    og.connect(this.dest || this.eBuss); o.connect(og); o.start(t); o.stop(t + 2);
  }
  kobl(g) { if (this.dest) g.connect(this.dest); else { g.connect(this.eBuss); g.connect(this.klang); } }
  skudd(t, s, f0 = 900) {
    const c = this.ctx, o = c.createOscillator(), g = c.createGain(), bp = c.createBiquadFilter();
    o.type = 'square'; o.frequency.setValueAtTime(f0 + Math.random() * f0 * 0.5, t); o.frequency.exponentialRampToValueAtTime(140, t + 0.22);
    bp.type = 'bandpass'; bp.frequency.value = 700; bp.Q.value = 1.2;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.05 + 0.1 * s, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.3);
    o.connect(bp).connect(g); this.kobl(g); o.start(t); o.stop(t + 0.35);
  }
}
