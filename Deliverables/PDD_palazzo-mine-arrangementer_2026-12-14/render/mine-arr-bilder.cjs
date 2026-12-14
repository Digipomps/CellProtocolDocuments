// G1-GUI-skisse: «Mine arrangementer og samtaler» satt inn i dagens Min Palazzo-side på staging
// (sidens egen HTML/CSS, testgjest A). Data er oppdiktet eksempeldata; ingenting lagres.
const { chromium } = require('playwright'); const fs = require('fs');
const db = JSON.parse(fs.readFileSync(process.env.HOME + '/.haven/testpar/staging-pz-20261205.json'));
const user='pz-gjest-a-1205'; const PZ = 'https://palazzo-staging.digipomps.org';
const OUT = process.argv[2];
const states = {
  fylt: `<h2>Mine arrangementer</h2>
   <p>Arrangementene du er med i hos Palazzo. Chatten åpner i Butler, her på siden.</p>
   <ul>
    <li><div class="visit-stack"><p><strong>Torsdagsklubben — vin fra Etna</strong></p><p>Torsdag 18. desember kl. 19 · Chambre, Brenneriveien 11</p><p>3 nye meldinger · sist 08:12</p></div><button type="button">Åpne chatten</button></li>
    <li><div class="visit-stack"><p><strong>Vinbordet (gruppe fra Torsdagsklubben)</strong></p><p>Du og 3 andre</p><p>Ingen nye · sist i går</p></div><button type="button">Åpne chatten</button></li>
   </ul>
   <h2>Samtaler</h2>
   <ul>
    <li><div class="visit-stack"><p><strong>Kari N.</strong></p><p>Kari: Ses vi på torsdag?</p><p>1 ny · sist 07:40</p></div><button type="button">Åpne</button></li>
    <li><div class="visit-stack"><p><strong>Huset</strong></p><p>Du: Takk for sist!</p><p>Ingen nye · sist 11. des</p></div><button type="button">Åpne</button></li>
   </ul>
   <div class="visit-row"><button type="button">Alle samtaler</button></div>`,
  tom: `<h2>Mine arrangementer</h2>
   <p>Du er ikke med i noe arrangement ennå. Når huset inviterer deg, kommer arrangementet hit, og chatten med de andre gjestene åpner herfra.</p>
   <h2>Samtaler</h2><p>Ingen samtaler ennå.</p>
   <div class="visit-row"><button type="button">Alle samtaler</button></div>`,
  utlogget: `<h2>Mine arrangementer</h2>
   <p>Arrangementene og samtalene dine ligger i HAVEN-kontoen din. Logg inn med HAVEN for å se dem her.</p>
   <div class="visit-row"><button type="button">Fortsett med HAVEN</button></div>`,
  feil: `<h2>Mine arrangementer</h2>
   <p>Fikk ikke hentet arrangementene fra HAVEN-kontoen din akkurat nå. Ingenting er borte.</p>
   <div class="visit-row"><button type="button">Prøv igjen</button><button type="button">Åpne Butler</button></div>`
};
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  await p.goto(db.miljoe + '/login', { waitUntil: 'networkidle' }); await p.click('#tab-password'); await p.fill('#password-username-input', user); await p.fill('#password-input', db.kontoer[user].passord); await p.click('#password-submit-btn'); await p.waitForTimeout(5000);
  for (const [vp, w, h] of [['desktop',1280,900],['mobil',390,844]]) {
   await p.setViewportSize({ width: w, height: h });
   for (const [name, html] of Object.entries(states)) {
    if (vp==='mobil' && name!=='fylt') continue;
    await p.goto(PZ + '/visitt', { waitUntil: 'networkidle' }); await p.waitForTimeout(2500);
    const box = await p.evaluate(html => {
      const hs=[...document.querySelectorAll('main h2')]; const meny=hs.find(x=>/På menyen/.test(x.textContent)).closest('section');
      const s=document.createElement('section'); s.className='visit-stack'; s.id='mine-arrangementer-skisse'; s.innerHTML=html;
      meny.parentElement.insertBefore(s, meny);
      // Merk skissen tydelig (fjernes ikke av siden; bare i bildet)
      s.style.outline='2px dashed #b5651d'; s.style.outlineOffset='8px';
      document.activeElement && document.activeElement.blur();
      const top = hs.find(x=>/Fra Sicilia/.test(x.textContent)).closest('section').getBoundingClientRect();
      const r = s.getBoundingClientRect();
      return { x: 0, y: Math.max(0, top.top + scrollY - 20), width: innerWidth, height: (r.bottom - top.top) + 60 };
    }, html);
    const file = `${OUT}/minside-arrangementer-${name}-${vp}-v1.png`;
    await p.screenshot({ path: file, fullPage: true, clip: box }); console.log('skrev', file);
   }
  }
  await b.close(); })();
