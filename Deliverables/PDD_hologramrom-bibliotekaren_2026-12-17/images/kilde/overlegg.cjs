// Legger etiketter, forklaring og paneler oppå Blender-renderene og tar skjermbilde (Playwright, Chrome).
// Bruk: NODE_PATH=<node_modules med playwright> node overlegg.cjs <render-mappe> <utmappe>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [, , RDIR, OUT] = process.argv;

const css = `
*{box-sizing:border-box;margin:0}
body{width:1600px;height:900px;position:relative;overflow:hidden;font-family:"Avenir Next","Helvetica Neue",sans-serif;color:#f4ead8}
.bg{position:absolute;inset:0;width:1600px;height:900px}
.lab{position:absolute;transform:translate(-50%,-100%);font-size:13px;letter-spacing:.04em;white-space:nowrap;padding:2px 7px;border-radius:2px;
  background:rgba(12,22,30,.55);border:1px solid rgba(160,230,240,.45);color:#dff8fb}
.lab.server{font-size:15px;font-weight:600;border-color:rgba(160,230,240,.8);text-transform:uppercase;letter-spacing:.12em}
.lab.container{color:#ffe2b6;border-color:rgba(255,205,140,.6)}
.lab.identity{color:#ffd88a;border-color:rgba(255,200,110,.7);font-style:italic}
.lab.cell-dim{color:#c3c6f2;border-color:rgba(170,175,240,.6)}
.lab.cell-hi{color:#2a1c06;background:rgba(255,214,140,.92);border-color:#fff1cf;font-weight:600}
.badge{position:absolute;top:18px;right:20px;font-size:12px;letter-spacing:.18em;padding:5px 10px;border:1px solid #ffd27a;color:#ffd27a;background:rgba(20,16,10,.55)}
.title{position:absolute;top:18px;left:22px;font-family:"Didot","Bodoni 72",serif;font-size:26px;letter-spacing:.06em;color:#fff5e2;text-shadow:0 1px 8px rgba(0,0,0,.5)}
.title small{display:inline-block;background:rgba(10,18,26,.55);padding:2px 6px;font-family:"Avenir Next",sans-serif;font-size:12px;letter-spacing:.2em;color:#d9cdb6;text-transform:uppercase;margin-top:2px}
.legend{position:absolute;left:22px;bottom:20px;background:rgba(10,18,26,.72);border:1px solid rgba(200,170,110,.7);padding:12px 14px;font-size:13px;line-height:1.75;min-width:290px}
.legend h4{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#e8c98f;margin-bottom:4px;font-weight:600}
.sw{display:inline-block;width:26px;height:10px;vertical-align:middle;margin-right:9px;border-radius:6px}
.hint{position:absolute;right:22px;bottom:20px;background:rgba(10,18,26,.72);border:1px solid rgba(200,170,110,.7);padding:10px 14px;font-size:12.5px;line-height:1.7;color:#e6dccb}
.hint b{color:#ffd88a;font-weight:600}
.themes{position:absolute;top:70px;left:22px;display:flex;gap:8px}
.chip{font-size:12.5px;padding:5px 11px;border:1px solid rgba(200,170,110,.8);background:rgba(12,18,24,.6);border-radius:14px;color:#f1e3c6}
.chip.on{background:#e9c27a;color:#22170a;border-color:#fff0cf}
.panel{position:absolute;top:70px;width:370px;background:rgba(14,20,28,.86);border:1px solid #d9b46e;box-shadow:0 8px 30px rgba(0,0,0,.45);padding:16px 18px;font-size:13px;line-height:1.5}
.panel h3{font-family:"Didot","Bodoni 72",serif;font-size:22px;color:#fff1d6;letter-spacing:.03em}
.panel .role{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#9fe3ee;margin:2px 0 10px}
.panel h5{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#e8c98f;margin:10px 0 3px;font-weight:600}
.panel code{font-family:"SF Mono",Menlo,monospace;font-size:12px;color:#bff4fb}
.panel .row{display:flex;justify-content:space-between;border-bottom:1px solid rgba(255,255,255,.07);padding:2px 0}
.panel .no{color:#9a9488;font-style:italic}
.panel .ask{margin-top:12px;border:1px solid rgba(160,230,240,.5);padding:7px 9px;color:#9bb7bd;font-size:12.5px}
.ctl{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:0;background:rgba(40,28,12,.85);border:1px solid #e3bd74;padding:6px;border-radius:4px}
.ctl div{padding:8px 16px;font-size:13px;letter-spacing:.06em;color:#f3e2bf;border-right:1px solid rgba(227,189,116,.35)}
.ctl div:last-child{border-right:0}
.ctl div.on{background:#e9c27a;color:#24180a;font-weight:600}
.cap{position:absolute;left:22px;bottom:20px;font-size:13px;background:rgba(10,18,26,.65);padding:6px 10px;border-left:3px solid #e3bd74;color:#efe4cf}
`;

function labels(view) {
  const f = path.join(RDIR, `${view}-merker.json`);
  if (!fs.existsSync(f)) return '';
  return JSON.parse(fs.readFileSync(f, 'utf8'))
    .map(m => `<div class="lab ${m.kind}" style="left:${m.x}px;top:${m.y}px">${m.text}</div>`).join('');
}
const legend = `<div class="legend"><h4>Forklaring</h4>
<div><span class="sw" style="background:radial-gradient(circle,#fff4d6 0 30%,#7fe9f5 60%,transparent 70%)"></span>Instansiert celle, kjernen gløder (sterkere = flere meldinger/s)</div>
<div><span class="sw" style="border:2px solid #b7bcf2"></span>Persistert, ikke instansiert (hul kjerne)</div>
<div><span class="sw" style="background:#5fe6f6"></span>absorb (med lyspakker)</div>
<div><span class="sw" style="background:#d79bff"></span>attach</div>
<div><span class="sw" style="background:#ffcf7a;height:4px"></span>kobling til en identitet (entiteten er skjult)</div>
<div><span class="sw" style="border:1px solid #9fe3ee;background:rgba(159,227,238,.15)"></span>klynge: server › kontainer · tjeneste</div></div>`;
const hint = `<div class="hint"><b>Dra</b> for å snu · <b>rull</b> for å zoome · <b>pek</b> på en celle eller et formål for detaljer<br><b>Tema</b> tenner en klynge · <b>Butler</b> øverst til høyre</div>`;
const themes = (on) => `<div class="themes">${['Alle celler', 'Korrespondanse', 'Formål og perspektiv', 'Modeller'].map(t => `<div class="chip ${t === on ? 'on' : ''}">${t}</div>`).join('')}</div>`;
const ctl = (on) => `<div class="ctl">${['Celler', 'Book 23 · Formål', 'Kapitler i korpuset', 'Figurer og tegninger'].map(t => `<div class="${t === on ? 'on' : ''}">${t}</div>`).join('')}</div>`;
const badge = `<div class="badge">SYNTETISKE DATA</div>`;

function panel(role, left, full) {
  const v = (x) => full ? x : `<span class="no">ikke tilgang</span>`;
  return `<div class="panel" style="left:${left}px">
<h3>ConversationCell</h3><div class="role">Sett som ${role}</div>
<h5>Formål</h5><div>${v('Samtale mellom deltakere, med historikk via state og nye meldinger over Flow')}</div>
<h5>Interfaces (keypaths)</h5>
<div class="row"><code>state</code><span>get</span></div>
<div class="row"><code>preview</code><span>get</span></div>
<div class="row"><code>messages.since</code><span>${full ? 'get' : '<span class="no">ikke tilgang</span>'}</span></div>
<div class="row"><code>messages.send</code><span>${full ? 'set' : '<span class="no">ikke tilgang</span>'}</span></div>
<div class="row"><code>read.mark</code><span>${full ? 'set' : '<span class="no">ikke tilgang</span>'}</span></div>
<h5>Kontraktmal</h5><div>${v('<code>r--- state, preview · rw-- messages.*</code> for deltakere')}</div>
<h5>Statistikk (syntetisk)</h5>
<div class="row"><span>Flow inn / ut</span><span>${v('12,4 / 9,8 per s')}</span></div>
<div class="row"><span>get / set</span><span>${v('84 / 17 per min')}</span></div>
<h5>Brukt i flater</h5><div>${v('Samtaler · Butler-chat · Arrangementschat')}</div>
<div class="ask">Spør Bibliotekaren om denne cellen …</div></div>`;
}

const views = {
  ankomst: () => `<div class="title">Hologramrommet<small>Gjennom portalen fra Bibliotekarens hus</small></div>${badge}<div class="cap">Plattform av svart marmor med flettebånd i hvit marmor · hologrammet tennes når du kommer</div>`,
  ornament: () => `<div class="title">Plattformen nær<small>Svart marmor · hvit marmor · flettebånd etter blyanttegningen</small></div>`,
  hologram: () => `${labels('hologram')}<div class="title">Cellene Bibliotekaren kjenner<small>Gruppert etter server, kontainer og tjeneste</small></div>${badge}${themes('Alle celler')}${legend}${hint}`,
  celleflate: () => `${labels('celleflate')}${badge}${panel('student (deltaker)', 22, true)}${panel('gjest', 1208, false)}`,
  book23: () => `${labels('book23')}<div class="title">Book 23 · Formålstreet<small>Rot og to nivåer av 911 formål (ekte data)</small></div>${ctl('Book 23 · Formål')}`,
};

(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  for (const [view, body] of Object.entries(views)) {
    const bg = path.join(RDIR, `${view}-render.png`);
    if (!fs.existsSync(bg)) { console.log('mangler', bg); continue; }
    const data = fs.readFileSync(bg).toString('base64');
    await page.setContent(`<html><head><style>${css}</style></head><body><img class="bg" src="data:image/png;base64,${data}">${body()}</body></html>`);
    await page.evaluate(() => {
      const ls = [...document.querySelectorAll('.lab')];
      const placed = [];
      const hit = (a, b) => !(a.right + 4 < b.left || b.right + 4 < a.left || a.bottom + 2 < b.top || b.bottom + 2 < a.top);
      for (const el of ls) {
        let tries = 0, dir = 1, base = parseFloat(el.style.top);
        while (tries < 40) {
          const r = el.getBoundingClientRect();
          if (!placed.some(p => hit(r, p))) break;
          tries++; const step = Math.ceil(tries / 2) * (r.height + 3) * (tries % 2 ? 1 : -1);
          el.style.top = (base + step) + 'px';
        }
        placed.push(el.getBoundingClientRect());
      }
    });
    await page.screenshot({ path: path.join(OUT, `${view}-v1.png`) });
    console.log('skrev', view);
  }
  await browser.close();
})();
