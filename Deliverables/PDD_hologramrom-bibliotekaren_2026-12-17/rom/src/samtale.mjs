// AP9 + AP10: Butler og Bibliotekaren (Kallimachos er en undersamtale i Butler).
// Samme mønster som Palazzo (HD-0580): HAVENs egen Butler-komponent lastes fra kontoverten og
// snakker med studentens egen Butler med studentens egen HAVEN-økt. Panelet virker bare når
// denne siden står i HAVEN_BUTLER_PANEL_ORIGINS på kontoverten; ellers åpnes Min Butler i ny fane.
const KONTO = 'https://haven.digipomps.org';
// Opprinnelser som står i HAVEN_BUTLER_PANEL_ORIGINS på kontoverten. librarian.haven.nexus står ikke der ennå
// (17.12: panelet kom ikke opp for Kjetil), så der brukes ny fane til Min Butler til Deploy har lagt den inn.
const PANEL_GODKJENT = new Set(['https://haven.digipomps.org', 'https://staging.haven.digipomps.org']); // samme nettsted som Butler: påloggingen følger med
const panelTillatt = () => PANEL_GODKJENT.has(location.origin) || new URLSearchParams(location.search).get('butlerpanel') === '1';
export class Samtale {
  constructor(el) {
    this.el = el; this.kontekst = null;
    this.lenke = el.querySelector('#btn-butler');
    this.lenke.href = KONTO + '/min-butler.html'; this.lenke.target = '_blank'; this.lenke.rel = 'noopener';
    this.forslag = el.querySelector('#forslag');
    this.el.querySelector('#btn-kopier').onclick = () => navigator.clipboard?.writeText(this.forslag.textContent).then(() => this.melding('Spørsmålet er kopiert. Lim det inn hos Kallimachos i Butler.'));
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
