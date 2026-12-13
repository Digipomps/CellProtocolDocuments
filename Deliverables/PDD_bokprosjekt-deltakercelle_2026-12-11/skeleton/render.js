// G1-GUI images for PDD_bokprosjekt-deltakercelle, rendered with the real CellScaffold web renderer
// (Public/js/skeleton-runtime.js + Public/css/porthole-webo.css from origin/main f31b109be).
// Usage: NODE_PATH=<node_modules with playwright> node render.js <dir with js/ and css/> <out-dir> [chrome executable]
// All data below is synthetic. No participant data from the real spreadsheet.
const path = require('node:path');
const fs = require('node:fs');
const { chromium } = require('playwright');
const [publicDir, out, chrome] = process.argv.slice(2);

const ink = '#0F172A', secondary = '#475569', meta = '#64748B', accent = '#0F766E', danger = '#9A3412';
const body = { foregroundColor: ink, fontSize: 15 };
const subtle = { foregroundColor: secondary, fontSize: 14 };
const caption = { foregroundColor: meta, fontSize: 13 };
const h1 = { foregroundColor: ink, fontSize: 22, fontWeight: 'bold' };
const h2 = { foregroundColor: ink, fontSize: 16, fontWeight: 'semibold' };
const badge = { foregroundColor: accent, fontSize: 13, fontWeight: 'semibold' };
const primary = { background: accent, foregroundColor: '#FFFFFF', cornerRadius: 8 };
const secondaryBtn = { background: '#FFFFFF', foregroundColor: '#334155', borderColor: '#CBD5E1', borderWidth: 1, cornerRadius: 8 };
const dangerBtn = { background: '#FFFFFF', foregroundColor: danger, borderColor: '#FED7AA', borderWidth: 1, cornerRadius: 8 };
const card = { padding: 12, cornerRadius: 12, background: '#FFFFFF', borderColor: '#E2E8F0', borderWidth: 1 };
const warn = { padding: 12, cornerRadius: 12, background: '#FFF7ED', borderColor: '#FED7AA', borderWidth: 1 };
const info = { padding: 12, cornerRadius: 12, background: '#F0FDFA', borderColor: '#99F6E4', borderWidth: 1 };
const when = (keypath, equals = true, scope = 'root') => ({ visibility: { when: { scope, keypath, equals } } });
const T = (text, m = body) => ({ Text: { text, modifiers: m } });
const K = (keypath, m = body) => ({ Text: { keypath, modifiers: m } });
const B = (keypath, label, m = secondaryBtn) => ({ Button: { keypath, label, payload: {}, modifiers: m } });
const V = (elements, modifiers = {}, spacing = 8) => ({ VStack: { elements, spacing, modifiers } });
const H = (elements, spacing = 8, extra = {}) => ({ HStack: { elements, spacing, modifiers: { wrap: true, ...extra } } });
const L = (keypath, row) => ({ List: { keypath, elements: [], flowElementSkeleton: row.VStack ? row : V([row], {}, 0) } });
const butlerBtn = B('butler.open', 'Butler', secondaryBtn);
const top = (crumb) => H([K('title', h1), { Spacer: {} }, K('who', caption), butlerBtn], 8, { alignment: 'center' });
void top;

// ---------- 1–3 Admin: Deltakere (import) ----------
const mappingRow = H([K('field', h2), T('←', subtle), K('column', body), K('note', caption)], 8);
const previewRow = H([K('n', caption), K('name', body), K('email', subtle), K('role', subtle), K('status', badge)], 10);
const errorRow = V([H([K('n', caption), K('name', body)], 8), K('problem', { foregroundColor: danger, fontSize: 13 })], warn, 2);
const adminImport = V([
  H([T('Admin', caption), T('›', caption), T('Bokprosjekt: Innovasjonsledelse', caption), T('›', caption), T('Deltakere', caption), { Spacer: {} }, K('who', caption), butlerBtn], 6),
  T('Last inn deltakerlista', h1),
  T('Regnearket leses her og lagres kryptert i din entitet. Ingenting blir lagret før du bekrefter, og bare kolonnene du velger blir tatt vare på.', subtle),
  { FileUpload: { keypath: 'import.file', title: 'Velg regneark (.xlsx eller .csv)', subtitle: 'Første rad må være kolonneoverskrifter. Maks 2 000 rader.', acceptedContentTypes: ['text/csv', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'], allowsMultiple: false, modifiers: when('step.empty') } },
  V([
    H([K('file.name', h2), K('file.facts', caption)], 8),
    T('Kolonner', h2), L('mapping', mappingRow),
    H([K('counts.new', badge), K('counts.dup', subtle), K('counts.err', { foregroundColor: danger, fontSize: 14, fontWeight: 'semibold' })], 16),
    T('Forhåndsvisning (første rader)', h2), L('preview', previewRow),
    H([B('import.confirm', 'Bekreft og lagre', primary), B('import.cancel', 'Avbryt')]),
  ], { ...card, ...when('step.preview') }, 10),
  V([
    K('error.title', { foregroundColor: danger, fontSize: 16, fontWeight: 'semibold' }),
    K('error.message', body),
    L('errors', errorRow),
    H([B('import.confirm', 'Lagre de gyldige radene', primary), B('import.downloadErrors', 'Last ned feilradene'), B('import.cancel', 'Avbryt')]),
  ], { ...card, ...when('step.error') }, 10),
], { padding: 4 }, 12);

// ---------- 4 Admin: Register ----------
const registerRow = H([
  { Toggle: { keypath: 'register.select', label: '', isOn: false } },
  V([K('name', h2), K('facts', caption)], {}, 2), { Spacer: {} }, K('status', badge),
  B('register.openLog', 'Logg'), B('register.deletePerson', 'Slett', dangerBtn),
], 8, { alignment: 'center' });
const adminRegister = V([
  H([T('Admin', caption), T('›', caption), T('Bokprosjekt: Innovasjonsledelse', caption), T('›', caption), T('Register', caption), { Spacer: {} }, K('who', caption), butlerBtn], 6),
  T('Deltakerregister', h1),
  K('summary', subtle),
  H([K('filter.all', badge), K('filter.notInvited', subtle), K('filter.invited', subtle), K('filter.joined', subtle), K('filter.never', subtle)], 14),
  V([L('people', registerRow)], card, 6),
  H([B('register.inviteSelected', 'Inviter valgte (3)', primary), B('register.inviteAll', 'Inviter alle som ikke er invitert'), { Spacer: {} }, B('register.deleteImport', 'Slett hele importen', dangerBtn)]),
  K('batch', caption),
], { padding: 4 }, 12);

// ---------- 5 Invitation ----------
const invitation = V([
  T('HAVEN', { foregroundColor: accent, fontSize: 14, fontWeight: 'bold' }),
  T('Du er invitert til bokprosjektet «Innovasjonsledelse»', h1),
  K('greeting', body),
  T('Her kan du lese og kommentere utkast, prøve dokumentanalysen, skrive sammen med andre og diskutere i grupper.', body),
  V([
    T('Hvorfor vi har opplysninger om deg', h2),
    K('inform.who', body), K('inform.what', body), K('inform.why', body), K('inform.rights', body),
  ], info, 6),
  H([B('invite.accept', 'Ja, bli med', primary), B('invite.later', 'Ikke nå'), B('invite.never', 'Aldri: slett meg', dangerBtn)]),
  T('Bli med lager en konto med passkey på denne enheten. Du trenger ikke passord.', caption),
], { ...card, padding: 20 }, 12);

// ---------- 6 Room ----------
const toolCard = V([K('name', h2), K('facts', subtle), K('meta', caption), { Button: { keypath: 'room.open', labelKeypath: 'action', label: 'Åpne', payload: {}, modifiers: primary } }], card, 6);
const room = V([
  H([T('Bokprosjekt: Innovasjonsledelse', h1), { Spacer: {} }, K('who', caption), butlerBtn], 8, { alignment: 'center' }),
  K('welcome', subtle),
  { Grid: { columns: [{ type: 'adaptive', min: 260 }], spacing: 12, elements: [], keypath: 'tools', itemSkeleton: toolCard } },
  V([T('Siste aktivitet', h2), L('activity', H([K('when', caption), K('text', body)], 8))], card, 6),
  K('quota', caption),
], { padding: 4 }, 12);

// ---------- 7 Groups ----------
const groupRow = H([V([K('name', h2), K('facts', caption)], {}, 2), { Spacer: {} }, K('unread', badge), B('chat.openGroup', 'Åpne')], 8, { alignment: 'center' });
const memberRow = H([{ Toggle: { keypath: 'group.member', label: '', isOn: false } }, K('name', body), K('role', caption)], 8, { alignment: 'center' });
const groups = V([
  H([T('Samtaler', h1), K('crumb', { foregroundColor: secondary, fontSize: 18, fontWeight: 'semibold' }), { Spacer: {} }, butlerBtn], 6, { alignment: 'center' }),
  V([L('groups', groupRow)], card, 6),
  H([B('chat.newGroup', 'Ny gruppe', primary)], 8, when('step.list')),
  V([
    T('Ny gruppe', h2),
    { TextField: { keypath: 'group.name', placeholder: 'Navn på gruppen' } },
    T('Velg medlemmer', subtle), L('members', memberRow),
    T('Bare de du velger, ser gruppen og meldingene i den.', caption),
    H([B('chat.createGroup', 'Lag gruppen', primary), B('chat.cancel', 'Avbryt')]),
  ], { ...card, ...when('step.new') }, 8),
], { padding: 4 }, 12);

// ---------- 8 Log ----------
const logRow = H([K('when', caption), K('what', body), K('where', subtle)], 10);
const log = V([
  H([K('crumbs', caption), { Spacer: {} }, butlerBtn], 6),
  K('title', h1),
  K('lead', subtle),
  V([L('events', logRow)], card, 6),
  K('note', caption),
  H([B('log.export', 'Last ned som CSV'), B('log.deleteMine', 'Be om sletting', { ...dangerBtn, ...when('own') })]),
], { padding: 4 }, 12);

// ---------- states (synthetic) ----------
const who = 'Innlogget som kjetil2';
const names = ['Testdeltaker A', 'Testdeltaker B', 'Testdeltaker C', 'Testdeltaker D', 'Testdeltaker E', 'Testdeltaker F'];
const surfaces = {
  'admin-deltakere-tom': [adminImport, { who, step: { empty: true } }],
  'admin-deltakere-forhandsvisning': [adminImport, { who, step: { preview: true },
    file: { name: 'deltakere-syntetisk.xlsx', facts: '40 rader · 6 kolonner · ark «Deltakere»' },
    mapping: [
      { field: 'Navn', column: 'Kolonne A «Navn»', note: 'påkrevd' },
      { field: 'E-post', column: 'Kolonne B «E-post»', note: 'påkrevd, brukes til invitasjonen' },
      { field: 'Rolle', column: 'Kolonne D «Rolle»', note: 'valgfri' },
      { field: 'Gruppe', column: 'Kolonne E «Kapittel»', note: 'valgfri, lager grupper' },
      { field: '(ikke lagret)', column: 'Kolonne C «Telefon», F «Merknad»', note: 'forkastes' },
    ],
    counts: { new: '35 nye', dup: '3 finnes fra før (hoppes over)', err: '2 med feil' },
    preview: names.slice(0, 5).map((n, i) => ({ n: `${i + 2}`, name: n, email: `deltaker.${'abcde'[i]}@eksempel.no`, role: i === 0 ? 'Redaktør' : 'Forfatter', status: i === 3 ? 'finnes' : 'ny' })) }],
  'admin-deltakere-feil': [adminImport, { who, step: { error: true },
    error: { title: '2 rader kan ikke lagres', message: 'De 35 gyldige radene kan lagres nå. Rett feilradene i regnearket og last det opp igjen, så hopper vi over dem som allerede finnes.' },
    errors: [{ n: 'Rad 17', name: 'Testdeltaker Q', problem: 'E-post mangler.' }, { n: 'Rad 31', name: '(tomt navn)', problem: 'Navn mangler, og e-posten «deltaker.r@» er ikke gyldig.' }] }],
  'admin-register': [adminRegister, { who,
    summary: '38 deltakere fra import 11.12.2026 (deltakere-syntetisk.xlsx). Lagret kryptert i din entitet.',
    filter: { all: 'Alle 38', notInvited: 'Ikke invitert 30', invited: 'Invitert 5', joined: 'Med 2', never: 'Sa aldri 1' },
    people: [
      { name: 'Testdeltaker A', facts: 'Redaktør · Kapittel 1 · med siden 12.12', status: 'Med' },
      { name: 'Testdeltaker B', facts: 'Forfatter · Kapittel 3 · åpnet 12.12 09:14', status: 'Åpnet' },
      { name: 'Testdeltaker C', facts: 'Forfatter · Kapittel 3 · sendt 12.12', status: 'Invitert' },
      { name: 'Testdeltaker D', facts: 'Forfatter · Kapittel 5', status: 'Ikke invitert' },
      { name: 'Testdeltaker E', facts: 'Fagfelle · Kapittel 5', status: 'Ikke nå' },
    ],
    batch: 'En person som svarer «Aldri», slettes fra registeret og kan ikke inviteres igjen. 1 slettet slik.' }],
  'invitasjon': [invitation, {
    greeting: 'Hei Testdeltaker C. Kjetil inviterer deg inn i arbeidsrommet for bokprosjektet.',
    inform: {
      who: 'Behandlingsansvarlig: Kjetil, redaktør for bokprosjektet. Kilde: deltakerlista for bokprosjektet.',
      what: 'Vi har navnet ditt, e-postadressen din, rollen din (forfatter) og kapittelet ditt (3). Ingenting annet.',
      why: 'Formålet er å invitere deg inn og samle prosjektets arbeid ett sted. Når du er med, føres det hva du gjør i arbeidsrommet (ikke hva du skriver), så du og redaktøren kan se det.',
      rights: 'Du kan se, rette og slette opplysningene når som helst under «Min logg». Svarer du «Aldri», slettes du med en gang og får ikke flere invitasjoner.',
    } }],
  'rommet': [room, { who: 'Testdeltaker C · forfatter',
    welcome: 'Velkommen. Her er verktøyene for bokprosjektet. Alt du legger inn, deles bare med medlemmene.',
    tools: [
      { name: 'Dokumentanalyse', facts: 'Lim inn eller last opp et utkast og se argumentkartet: påstander, belegg og hull.', meta: 'txt og md nå · docx kommer', action: 'Åpne analysen' },
      { name: 'Skriv sammen', facts: 'Delte dokumenter med skrivehjelp. Modellen foreslår, du bestemmer.', meta: '3 dokumenter · sist endret i dag', action: 'Åpne dokumentene' },
      { name: 'Samtaler', facts: 'Hele bokprosjektet og mindre grupper.', meta: '2 uleste i «Kapittel 3»', action: 'Åpne samtalene' },
    ],
    activity: [{ when: '09:40', text: 'Testdeltaker A kommenterte avsnitt A12 i «Kapittel 3 utkast 2»' }, { when: '09:14', text: 'Ny melding i «Kapittel 3»' }],
    quota: 'Modellhjelp denne måneden: 7 av 10 kjøringer igjen. DiMy betaler i piloten.' }],
  'samtaler-grupper': [groups, { crumb: '› Bokprosjekt', step: { list: true },
    groups: [
      { name: 'Hele bokprosjektet', facts: '38 medlemmer · alle i registeret som er med', unread: '' },
      { name: 'Kapittel 3', facts: '4 medlemmer · laget fra kolonnen «Kapittel»', unread: '2 uleste' },
      { name: 'Redaksjonen', facts: '3 medlemmer · laget av kjetil2', unread: '' },
    ] }],
  'samtaler-ny-gruppe': [groups, { crumb: '› Bokprosjekt', step: { new: true },
    groups: [{ name: 'Hele bokprosjektet', facts: '38 medlemmer', unread: '' }, { name: 'Kapittel 3', facts: '4 medlemmer', unread: '2 uleste' }],
    members: names.slice(0, 5).map((n, i) => ({ name: n, role: ['Redaktør', 'Forfatter', 'Forfatter', 'Forfatter', 'Fagfelle'][i] })) }],
  'logg-admin': [log, { crumbs: 'Admin › Bokprosjekt › Register › Testdeltaker B',
    title: 'Logg: Testdeltaker B', lead: 'Handlinger i arbeidsrommet. Innholdet ligger i dokumentet eller samtalen, ikke her.',
    events: [
      { when: '12.12 09:31', what: 'Sendte melding', where: 'Samtaler › Kapittel 3' },
      { when: '12.12 09:25', what: 'Kjørte analyse (modell, 1 av 10)', where: 'Dokumentanalyse' },
      { when: '12.12 09:20', what: 'Kommenterte avsnitt A7', where: 'Kapittel 3 utkast 2' },
      { when: '12.12 09:16', what: 'Åpnet arbeidsrommet', where: 'Bokprosjekt' },
      { when: '12.12 09:15', what: 'Ble med (passkey laget)', where: 'Invitasjon' },
      { when: '12.12 09:14', what: 'Åpnet invitasjonen', where: 'E-post' },
      { when: '11.12 14:02', what: 'Importert fra regneark', where: 'deltakere-syntetisk.xlsx' },
    ], note: 'Testdeltaker B ser den samme loggen under «Min logg».', own: false }],
  'logg-egen': [log, { crumbs: 'Bokprosjekt › Min logg',
    title: 'Min logg', lead: 'Dette er det som er ført om deg i bokprosjektet. Bare du og redaktøren ser det.',
    events: [
      { when: '12.12 09:31', what: 'Sendte melding', where: 'Samtaler › Kapittel 3' },
      { when: '12.12 09:25', what: 'Kjørte analyse (modell, 1 av 10)', where: 'Dokumentanalyse' },
      { when: '12.12 09:15', what: 'Ble med', where: 'Invitasjon' },
      { when: '11.12 14:02', what: 'Lagt inn fra deltakerlista: navn, e-post, rolle, kapittel', where: 'Kjetil (redaktør)' },
    ], note: 'Ber du om sletting, fjernes opplysningene og loggen, og du meldes ut av arbeidsrommet.', own: true }],
};

async function shot(width, height, name, skeleton, state) {
  const browser = await chromium.launch(chrome ? { executablePath: chrome } : {});
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
  await page.route('https://bok.test/**', route => {
    const p = new URL(route.request().url()).pathname;
    if (p === '/') return route.fulfill({ contentType: 'text/html; charset=utf-8', body: '<!doctype html><html lang="nb"><head><link rel="stylesheet" href="/css/porthole-webo.css"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="background:#F8FAFC"><main id="root" class="canvas view-mode" style="padding:16px;max-width:980px;margin:0 auto"></main><script src="/js/skeleton-runtime.js"></script></body></html>' });
    return route.fulfill({ path: path.join(publicDir, p), contentType: p.endsWith('.css') ? 'text/css' : 'application/javascript; charset=utf-8' });
  });
  await page.goto('https://bok.test/');
  await page.evaluate(({ skeleton, state }) => {
    const root = document.getElementById('root');
    window.renderer = HavenSkeletonRuntime.createRenderer({ rootElement: root, skeleton, layoutContext: { availableWidth: root.clientWidth }, onAction: async () => ({ ok: true }) });
    window.renderer.update(state);
  }, { skeleton, state });
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(out, name), fullPage: true });
  await browser.close();
}

(async () => {
  const skel = path.join(out, '..', 'skeleton');
  const all = {}; const st = {};
  for (const [n, [s, state]] of Object.entries(surfaces)) { all[n] = s; st[n] = state; }
  fs.writeFileSync(path.join(skel, 'flater.v1.json'), JSON.stringify(all, null, 2));
  fs.writeFileSync(path.join(skel, 'tilstander.v1.json'), JSON.stringify(st, null, 2));
  const memberSurfaces = new Set(['invitasjon', 'rommet', 'samtaler-grupper', 'samtaler-ny-gruppe', 'logg-egen']);
  for (const [n, [s, state]] of Object.entries(surfaces)) {
    await shot(1280, 900, `${n}-laptop-v1.png`, s, state);
    if (memberSurfaces.has(n)) await shot(390, 844, `${n}-iphone-v1.png`, s, state);
  }
})();
