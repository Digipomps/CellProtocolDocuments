// Collects every sjekk.v2.json failure (render-files.js stops at the first) and the visible text.
// Usage: node check-text.js <cellscaffold> <skeleton-dir> <ver> <sjekk.json> <out.json> slug...
const fs = require('node:fs'); const path = require('node:path');
const { chromium } = require(require.resolve('playwright', { paths: [process.env.PWDIR] }));
const [scaffold, skDir, ver, sjekk, out, ...slugs] = process.argv.slice(2);
const pub = path.join(scaffold, 'Public');
const checks = JSON.parse(fs.readFileSync(sjekk, 'utf8'));
(async () => {
  const res = {};
  const browser = await chromium.launch();
  for (const slug of slugs) {
    const sk = JSON.parse(fs.readFileSync(path.join(skDir, `${slug}.${ver}.json`), 'utf8'));
    const states = JSON.parse(fs.readFileSync(path.join(skDir, `${slug}-tilstander.${ver}.json`), 'utf8'));
    for (const [name, st] of Object.entries(states)) for (const width of [1280, 390]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route('**/*', async (route) => {
        const p = new URL(route.request().url()).pathname;
        const files = { '/js/skeleton-runtime.js': 'js/skeleton-runtime.js', '/css/porthole-webo.css': 'css/porthole-webo.css', '/css/admin-skeleton.css': 'css/admin-skeleton.css' };
        if (p === '/') return route.fulfill({ contentType: 'text/html', body: '<!doctype html><html lang="no"><head><meta charset="utf-8"><link rel="stylesheet" href="/css/porthole-webo.css"><link rel="stylesheet" href="/css/admin-skeleton.css"></head><body><main id="root" class="canvas view-mode"></main><script src="/js/skeleton-runtime.js"></script></body></html>' });
        if (files[p]) return route.fulfill({ path: path.join(pub, files[p]) });
        return route.abort();
      });
      await page.goto('http://group.test/');
      await page.waitForFunction(() => Boolean(window.HavenSkeletonRuntime?.createRenderer));
      await page.evaluate(([sk, st]) => { const root = document.getElementById('root'); window.HavenSkeletonRuntime.createRenderer({ rootElement: root, skeleton: sk, layoutContext: { availableWidth: root.clientWidth } }).update(st); }, [sk, st]);
      await page.waitForTimeout(200);
      const t = await page.evaluate(() => { const r = document.getElementById('root'); return [r.innerText, ...[...r.querySelectorAll('select')].map((s) => s.options[s.selectedIndex]?.text || ''), ...[...r.querySelectorAll('input')].map((i) => i.value)].join('\n'); });
      await page.close();
      const c = checks[name] || {}, all = checks['*'] || {}; const fail = [];
      for (const m of c.must || []) if (!t.includes(m)) fail.push(`mangler «${m}»`);
      for (const r of c.mustRegex || []) if (!new RegExp(r).test(t)) fail.push(`ingen treff på /${r}/`);
      for (const m of [...(c.mustNot || []), ...(all.mustNot || [])]) if (t.includes(m)) fail.push(`har «${m}»`);
      for (const r of [...(c.mustNotRegex || []), ...(all.mustNotRegex || [])]) { const h = t.match(new RegExp(r, 'g')); if (h) fail.push(`treff /${r}/: ${[...new Set(h)].join(', ')}`); }
      res[`${name}@${width}`] = { fail, text: t };
    }
  }
  await browser.close();
  fs.writeFileSync(out, JSON.stringify(res, null, 2));
  for (const [k, v] of Object.entries(res)) console.log(k, v.fail.length ? v.fail.join(' | ') : 'ok');
})().catch((e) => { console.error(e); process.exit(1); });
