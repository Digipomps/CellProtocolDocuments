// Rendrer tre tilstander av agentmenyen som HTML-mockup i samme mål som skjermbildet 17.12.
// Kjør: NODE_PATH=<sti til node_modules med playwright> node render.js
const { chromium } = require('playwright');
const path = require('path');

const felles = [
  'Jobb feilet: Test audit 001: source-bound inventory and exact test selection',
  'Jobb feilet: d2-selftest-ios-r24-1',
];
const post = ['Post fra Vegar venter på svar', 'Post fra Vegar venter på svar', 'Post fra Vegar venter på svar'];

const tilstander = {
  'meny-utsetting-i-dag-v1': {
    saker: [...felles, 'Får ikke lest correspondence', ...post],
    status: ['Varsler: gitt'],
  },
  'meny-tjeneren-oppdateres-v1': {
    saker: [...felles, ...post],
    status: ['Post: tjeneren oppdateres (fra 09:32, ventet oppe 09:35)', 'Varsler: gitt'],
  },
  'meny-oppdatering-overskredet-v1': {
    saker: [...felles, 'Får ikke lest correspondence', ...post],
    status: ['Post: tjeneren meldte omstart 09:32, ikke oppe igjen kl. 09:40', 'Varsler: gitt'],
  },
};

function html(t) {
  const rad = (s, pil) => `<div class="rad"><span>${s}</span>${pil ? '<span class="pil">›</span>' : ''}</div>`;
  const kort = (s, tast) => `<div class="rad"><span>${s}</span><span class="tast">${tast || ''}</span></div>`;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
  body{margin:0;background:#fff;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",sans-serif}
  #meny{position:absolute;left:24px;top:20px;width:535px;background:#8a8a8a;border-radius:12px;
        box-shadow:0 8px 28px rgba(0,0,0,.28);border:1px solid #b5b5b5;padding:6px 0;color:#111;font-size:13px}
  .rad{display:flex;justify-content:space-between;align-items:center;height:24px;padding:0 16px}
  .grå{color:#5d5d5d}.pil{font-size:15px;color:#222}.tast{color:#5d5d5d}
  .skille{height:1px;background:#737373;margin:5px 16px}
  </style></head><body><div id="meny">
  <div class="rad grå">${t.saker.length} venter på deg</div><div class="skille"></div>
  ${t.saker.map(s => rad(s, true)).join('')}
  <div class="skille"></div>
  ${kort('Utvid min entitet …')}${kort('Åpne adminflate…', '⌘A')}${kort('Oppdater nå', '⌘R')}
  ${t.status.map(s => `<div class="rad grå">${s}</div>`).join('')}
  ${kort('Varselinnstillinger…')}
  <div class="skille"></div>${kort('Avslutt', '⌘Q')}
  </div></body></html>`;
}

(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  const page = await browser.newPage({ viewport: { width: 600, height: 460 }, deviceScaleFactor: 2 });
  for (const [navn, t] of Object.entries(tilstander)) {
    await page.setContent(html(t));
    const el = await page.$('#meny');
    const b = await el.boundingBox();
    await page.screenshot({ path: path.join(__dirname, '..', navn + '.png'),
      clip: { x: b.x - 16, y: b.y - 12, width: b.width + 32, height: b.height + 28 } });
    console.log('skrev', navn);
  }
  await browser.close();
})();
