const { chromium, devices } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ channel: 'chrome' }); const ut = path.resolve(__dirname, '..');
  const f = 'file://' + path.resolve(__dirname, 'mock.html');
  for (const [s, navn] of [['utlogget', 'panel-utlogget'], ['samtykke', 'samtykke'], ['innlogget', 'panel-innlogget'], ['oversikt', 'oversikt']]) {
    const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 }); await p.goto(f + '?s=' + s); await p.waitForTimeout(300);
    await p.screenshot({ path: `${ut}/${navn}-v1.png` }); await p.close();
  }
  const m = await (await b.newContext({ ...devices['iPhone 15'] })).newPage(); await m.goto(f + '?s=innlogget'); await m.waitForTimeout(300); await m.screenshot({ path: `${ut}/panel-innlogget-mobil-v1.png` });
  await b.close();
})();
