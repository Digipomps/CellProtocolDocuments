// Tar bilde av admin-mockup.html (håndtegnet HTML, IKKE rendring av SwiftUI) i installert Google Chrome.
// Kjør: NODE_PATH=<node_modules med playwright> node shot-admin.js
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch({ channel: "chrome" });
  for (const s of ["fylt", "ikke-koblet"]) {
    const p = await b.newPage({ viewport: { width: 988, height: 676 }, deviceScaleFactor: 2, colorScheme: "light" });
    await p.goto("file://" + __dirname + "/admin-mockup.html#" + s);
    await p.waitForTimeout(200);
    await p.screenshot({ path: `${__dirname}/admin-${s}-${process.env.VERSION || "v1"}.png`, fullPage: true });
    const o = await p.evaluate(() => {
      const m = document.querySelector(".main");
      return { overflowX: document.documentElement.scrollWidth - innerWidth, mainOverflowY: m.scrollHeight - m.clientHeight };
    });
    console.log(s, JSON.stringify(o));
    await p.close();
  }
  await b.close();
})().catch((e) => { console.error(e); process.exit(1); });
