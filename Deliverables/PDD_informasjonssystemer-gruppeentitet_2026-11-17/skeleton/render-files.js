// Renders G1-GUI images from the skeleton JSON files in this folder (not from inline data like render.js).
// Same page, CSS, viewports (1280 and 390, height 900) and deviceScaleFactor 2 as render.js.
// Usage: node render-files.js <cellscaffold> <out-images> <skeleton-dir> <version> [slug ...]
//   reads  <skeleton-dir>/<slug>.<version>.json and <slug>-tilstander.<version>.json
//   writes <out-images>/<state>-{laptop,iphone}-<version>.png
// Optional <skeleton-dir>/sjekk.<version>.json: { "<state>": { "must": [...], "mustNot": [...] }, "*": { "mustNot": [...], "mustNotRegex": [...] } }
// The run also fails when the selected text of a <select> or the value of an <input> is wider than the
// visible box (a label cut on screen), measured with the element's own font.
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const [scaffold, outImages, skDir, ver, ...only] = process.argv.slice(2);
const pub = path.join(scaffold, 'Public');
const slugs = only.length ? only : ['gruppe', 'gi-rolle', 'min-rolle'];
const checkFile = path.join(skDir, `sjekk.${ver}.json`);
const checks = fs.existsSync(checkFile) ? JSON.parse(fs.readFileSync(checkFile, 'utf8')) : {};

async function shot(width, file, skeleton, state) {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 2 });
  await page.route('**/*', async (route) => {
    const p = new URL(route.request().url()).pathname;
    const files = { '/js/skeleton-runtime.js': [path.join(pub, 'js/skeleton-runtime.js'), 'application/javascript'],
      '/css/porthole-webo.css': [path.join(pub, 'css/porthole-webo.css'), 'text/css'],
      '/css/admin-skeleton.css': [path.join(pub, 'css/admin-skeleton.css'), 'text/css'] };
    if (p === '/') return route.fulfill({ contentType: 'text/html', body: '<!doctype html><html lang="no"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/css/porthole-webo.css"><link rel="stylesheet" href="/css/admin-skeleton.css"><style>body{margin:0;background:#f4f7fb;font-family:system-ui,sans-serif}#root{max-width:820px;margin:0 auto;padding:16px}</style></head><body><main id="root" class="canvas view-mode"></main><script src="/js/skeleton-runtime.js"></script></body></html>' });
    if (files[p]) return route.fulfill({ path: files[p][0], contentType: files[p][1] });
    return route.abort();
  });
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  await page.goto('http://group.test/');
  await page.waitForFunction(() => Boolean(window.HavenSkeletonRuntime?.createRenderer));
  await page.evaluate(([sk, st]) => {
    const root = document.getElementById('root');
    const r = window.HavenSkeletonRuntime.createRenderer({ rootElement: root, skeleton: sk, layoutContext: { availableWidth: root.clientWidth } });
    r.update(st);
  }, [skeleton, state]);
  await page.waitForTimeout(300);
  if (errors.length) throw new Error(`${file}: ${errors.join('; ')}`);
  // Visible text plus the selected option of every <select> (innerText of a select lists all options).
  const t = await page.evaluate(() => {
    const root = document.getElementById('root');
    const sel = [...root.querySelectorAll('select')].map((s) => s.options[s.selectedIndex]?.text || '');
    const inputs = [...root.querySelectorAll('input')].map((i) => i.value);
    // Visible width: text width in the element's font compared with the room inside padding and arrow.
    const ctx = document.createElement('canvas').getContext('2d');
    const cut = [...root.querySelectorAll('select, input')].flatMap((el) => {
      const text = el.tagName === 'SELECT' ? (el.options[el.selectedIndex]?.text || '') : el.value;
      const cs = getComputedStyle(el);
      ctx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
      const arrow = el.tagName === 'SELECT' && cs.appearance !== 'none' ? 20 : 0;
      const room = el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - arrow;
      const need = ctx.measureText(text).width;
      return need > room || el.scrollWidth > el.clientWidth ? [`«${text}» (${Math.ceil(need)} > ${Math.floor(room)} px)`] : [];
    });
    return { text: [root.innerText, ...sel, ...inputs].join('\n'), cut };
  });
  await page.locator('#root').screenshot({ path: path.join(outImages, file) });
  await browser.close();
  return t;
}

(async () => {
  fs.mkdirSync(outImages, { recursive: true });
  for (const slug of slugs) {
    const skeleton = JSON.parse(fs.readFileSync(path.join(skDir, `${slug}.${ver}.json`), 'utf8'));
    const states = JSON.parse(fs.readFileSync(path.join(skDir, `${slug}-tilstander.${ver}.json`), 'utf8'));
    for (const [w, dev] of [[1280, 'laptop'], [390, 'iphone']])
      for (const [name, st] of Object.entries(states)) {
        const file = `${name}-${dev}-${ver}.png`;
        const { text: t, cut } = await shot(w, file, skeleton, st);
        if (cut.length) throw new Error(`${file}: cut on screen: ${cut.join('; ')}`);
        const c = checks[name] || {}, all = checks['*'] || {};
        for (const m of c.must || []) if (!t.includes(m)) throw new Error(`${file}: missing «${m}»`);
        for (const m of [...(c.mustNot || []), ...(all.mustNot || [])]) if (t.includes(m)) throw new Error(`${file}: «${m}» must not appear`);
        for (const r of [...(c.mustNotRegex || []), ...(all.mustNotRegex || [])]) { const hit = t.match(new RegExp(r)); if (hit) throw new Error(`${file}: «${hit[0]}» matches /${r}/ and must not appear`); }
        console.log('ok', file);
      }
  }
})().catch((e) => { console.error(e); process.exit(1); });
