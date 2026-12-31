// Renders entitetsdata-v2.html in four states to ../entitetsdata-<state>-v2.png (HTML mockup, not Porthole).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  const page = await browser.newPage({ viewport: { width: 1240, height: 900 }, deviceScaleFactor: 2 });
  const file = 'file://' + path.resolve(__dirname, 'entitetsdata-v2.html');
  for (const s of ['navigere', 'endre', 'utilgjengelig', 'konflikt']) {
    await page.goto(file + '?s=' + s);
    const card = await page.$('.card');
    await card.screenshot({ path: path.resolve(__dirname, '..', `entitetsdata-${s}-v2.png`) });
    console.log('ok', s);
  }
  await browser.close();
})();
