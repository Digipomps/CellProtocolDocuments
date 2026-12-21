// AP9 + AP10: Butler og Bibliotekaren (Kallimachos er en undersamtale i Butler).
// Samme mønster som Palazzo (HD-0580): HAVENs egen Butler-komponent lastes fra kontoverten og
// snakker med studentens egen Butler med studentens egen HAVEN-økt. Panelet virker bare når
// denne siden står i HAVEN_BUTLER_PANEL_ORIGINS på kontoverten; ellers åpnes Min Butler i ny fane.
const KONTO = 'https://haven.digipomps.org';
// Opprinnelser som står i HAVEN_BUTLER_PANEL_ORIGINS på kontoverten. librarian.haven.nexus står ikke der ennå
// (17.12: panelet kom ikke opp for Kjetil), så der brukes ny fane til Min Butler til Deploy har lagt den inn.
const PANEL_GODKJENT = new Set(['https://haven.digipomps.org', 'https://staging.haven.digipomps.org']); // samme nettsted som Butler: påloggingen følger med
const panelTillatt = () => PANEL_GODKJENT.has(location.origin) || new URLSearchParams(location.search).get('butlerpanel') === '1';
// PDD butler-myk-integrering (G2 18.12): på andre nettsteder vises Butler i en ramme fra Butler-opprinnelsen.
// Siden får bare et lite kontrollobjekt; den ser aldri samtalen eller innloggingen. SRI låser filen til
// den godkjente versjonen (CellScaffold a8194ca24). Finnes ikke rammen ennå, faller vi tilbake til ny fane.
const RAMME = { src: 'https://butler.digipomps.org/embed/v1.js', sri: 'sha384-NZPbkB7s/ymRlulQrX7MQANZ3udUI0TnTlbTg0+0sbEMKvDO+hdBTIq5eox+bqXG' };
const rammeTillatt = () => !PANEL_GODKJENT.has(location.origin) && new URLSearchParams(location.search).get('butlerramme') !== '0';
export class Samtale {
  constructor(el) {
    this.el = el; this.kontekst = null;
    this.lenke = el.querySelector('#btn-butler');
    this.lenke.href = KONTO + '/min-butler.html'; this.lenke.target = '_blank'; this.lenke.rel = 'noopener';
    this.forslag = el.querySelector('#forslag');
    this.el.querySelector('#btn-kopier').onclick = () => navigator.clipboard?.writeText(this.forslag.textContent).then(() => this.melding('Spørsmålet er kopiert. Lim det inn hos Kallimachos i Butler.'));
    if (rammeTillatt()) { this.monterRamme(); this.settKontekst(null); return; }
    if (!panelTillatt()) { document.documentElement.dataset.butlerPanel = 'ny-fane'; this.settKontekst(null); return; }
    const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = KONTO + '/css/butler-widget.css?v=5'; document.head.append(css);
    const js = document.createElement('script'); js.src = KONTO + '/js/butler-widget.js?v=6';
    js.onload = () => {
      if (!window.HavenButler) return;
      this.lenke.dataset.butlerLaunch = ''; this.lenke.removeAttribute('target');
      this.lenke.setAttribute('aria-haspopup', 'dialog');
      document.documentElement.dataset.butlerPanel = 'ready';
    };
    document.head.append(js);
    this.settKontekst(null);
  }
  monterRamme() {
    document.documentElement.dataset.butlerPanel = 'ny-fane';
    const js = document.createElement('script');
    js.src = RAMME.src; js.integrity = RAMME.sri; js.crossOrigin = 'anonymous'; js.referrerPolicy = 'no-referrer';
    js.onload = () => {
      if (!window.HavenButlerEmbedHost) return;
      const boks = document.createElement('div');
      boks.id = 'min-butler'; boks.hidden = true; boks.setAttribute('role', 'dialog'); boks.setAttribute('aria-label', 'Min Butler');
      const lukk = document.createElement('button'); lukk.type = 'button'; lukk.className = 'lukk-butler'; lukk.textContent = '×';
      lukk.setAttribute('aria-label', 'Lukk Min Butler');
      const plass = document.createElement('div'); plass.className = 'ramme';
      boks.append(lukk, plass); document.body.append(boks);
      const butler = window.HavenButlerEmbedHost.mount(plass, { title: 'Min Butler' });
      // Kontrollobjektet skjuler plass-elementet; boksen rundt følger det.
      butler.on('open', () => { boks.hidden = false; plass.hidden = false; this.lenke.setAttribute('aria-expanded', 'true'); });
      butler.on('close', () => { boks.hidden = true; this.lenke.setAttribute('aria-expanded', 'false'); this.lenke.focus(); });
      lukk.onclick = () => butler.close();
      boks.addEventListener('keydown', e => { if (e.key === 'Escape') butler.close(); });
      this.lenke.removeAttribute('target'); this.lenke.setAttribute('aria-haspopup', 'dialog'); this.lenke.setAttribute('aria-expanded', 'false');
      this.lenke.onclick = e => { e.preventDefault(); butler.isOpen() && !boks.hidden ? butler.close() : butler.open(); };
      this.butler = butler;
      document.documentElement.dataset.butlerPanel = 'ramme';
    };
    document.head.append(js);
  }
  melding(t) { const m = this.el.querySelector('#samtale-melding'); m.textContent = t; }
  settKontekst(k) {
    this.kontekst = k;
    let q = 'Hva er en celle i HAVEN, og hva betyr det at en celle absorberer en annen?';
    if (k?.art === 'celle') q = `Forklar ${k.type}: hva er formålet (${(k.formaal || []).join(', ')}), og hva brukes nøkkelstiene til?`;
    if (k?.art === 'formaal') q = `Forklar formålet «${k.tittel}» (${k.ref}) og hvilke celler som tjener det.`;
    if (k?.art === 'figur') q = `Forklar figuren «${k.tittel}» fra HAVENs nettsted.`;
    this.forslag.textContent = q;
  }
}
