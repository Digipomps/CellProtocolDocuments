// Renders G1-GUI images from the skeleton JSON files in this folder (not from inline data like render.js).
// Same page, CSS, viewports (1280 and 390, height 900) and deviceScaleFactor 2 as render.js.
// Usage: node render-files.js <cellscaffold> <out-images> <skeleton-dir> <version> [slug ...]
//   reads  <skeleton-dir>/<slug>.<version>.json and <slug>-tilstander.<version>.json
//   writes <out-images>/<state>-{laptop,iphone}-<version>.png
// Optional <skeleton-dir>/sjekk.<version>.json: { "<state>": { "must": [...], "mustRegex": [...], "mustNot": [...] }, "*": { "mustNot": [...], "mustNotRegex": [...] } }
// The run also fails when the selected text of a <select> or the value of an <input> is wider than the
// visible box (a label cut on screen), measured with the element's own font, and when any visible text
// node reaches outside the box of an element it is in (horizontally; vertically too where that element
// clips with overflow other than visible), or sits in an element whose content is wider than it while
// it clips (ellipsis, overflow hidden), or reaches past the right edge of the page.
// At laptop width it also warns (without failing) when a time stamp («03.12 09:11», a journal «when»)
// renders on more than one line: v2 never wraps one there (ACCEPT.md §3, trenger ditt ja).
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
    // Every visible text node must lie inside every element box it is in.
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const pageRight = document.documentElement.clientWidth;
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const text = n.nodeValue.replace(/\s+/g, ' ').trim();
      const el = n.parentElement;
      if (!text || !el || el.closest('select, option, script, style, template')) continue;
      const own = getComputedStyle(el);
      if (own.display === 'none' || own.visibility === 'hidden' || !el.getClientRects().length) continue;
      // Word by word, so a space the line hangs past its edge does not count.
      const rects = [];
      for (const m of n.nodeValue.matchAll(/\S+/g)) {
        const range = document.createRange();
        range.setStart(n, m.index);
        range.setEnd(n, m.index + m[0].length);
        rects.push(...[...range.getClientRects()].filter((r) => r.width > 0 && r.height > 0));
      }
      const label = text.length > 60 ? `${text.slice(0, 57)}…` : text;
      let bad = '';
      for (const r of rects) {
        if (r.right > pageRight + 1 || r.left < -1) { bad = `past the page edge (${Math.ceil(r.right)} > ${pageRight} px)`; break; }
        for (let a = el; a; a = a.parentElement) {
          const b = a.getBoundingClientRect();
          const cs = getComputedStyle(a);
          const clips = cs.overflowX !== 'visible' || cs.overflowY !== 'visible' || cs.textOverflow === 'ellipsis';
          if (r.left < b.left - 1 || r.right > b.right + 1) { bad = `outside <${a.tagName.toLowerCase()}${a.className ? '.' + String(a.className).split(' ')[0] : ''}> (${Math.ceil(r.right - r.left)} px text, box ${Math.floor(b.left)}–${Math.floor(b.right)}, text ${Math.floor(r.left)}–${Math.ceil(r.right)})`; break; }
          if (clips && (r.top < b.top - 1 || r.bottom > b.bottom + 1)) { bad = `clipped vertically by <${a.tagName.toLowerCase()}>`; break; }
          if (a === root) break;
        }
        if (bad) break;
      }
      const ecs = own;
      if (!bad && (ecs.overflowX !== 'visible' || ecs.textOverflow === 'ellipsis') && el.scrollWidth > el.clientWidth + 1)
        bad = `wider than its clipping box (${el.scrollWidth} > ${el.clientWidth} px)`;
      if (bad) cut.push(`text «${label}» ${bad}`);
    }
    // A time stamp on more than one line (its words on different line tops).
    const wrapped = [];
    const times = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = times.nextNode(); n; n = times.nextNode()) {
      const text = n.nodeValue.replace(/\s+/g, ' ').trim();
      if (!/^\d{2}\.\d{2}(\.\d{4})? \d{2}:\d{2}$/.test(text)) continue;
      const tops = new Set();
      for (const m of n.nodeValue.matchAll(/\S+/g)) {
        const range = document.createRange();
        range.setStart(n, m.index);
        range.setEnd(n, m.index + m[0].length);
        for (const r of range.getClientRects()) if (r.width > 0 && r.height > 0) tops.add(Math.round(r.top));
      }
      if (tops.size > 1) wrapped.push(`time «${text}» wraps onto ${tops.size} lines`);
    }
    return { text: [root.innerText, ...sel, ...inputs].join('\n'), cut, wrapped };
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
        const { text: t, cut, wrapped } = await shot(w, file, skeleton, st);
        if (cut.length) throw new Error(`${file}: cut on screen: ${cut.join('; ')}`);
        if (dev === 'laptop') for (const m of wrapped) console.log('warn', `${file}: ${m}`);
        const c = checks[name] || {}, all = checks['*'] || {};
        for (const m of c.must || []) if (!t.includes(m)) throw new Error(`${file}: missing «${m}»`);
        for (const r of c.mustRegex || []) if (!new RegExp(r).test(t)) throw new Error(`${file}: nothing matches /${r}/`);
        for (const m of [...(c.mustNot || []), ...(all.mustNot || [])]) if (t.includes(m)) throw new Error(`${file}: «${m}» must not appear`);
        for (const r of [...(c.mustNotRegex || []), ...(all.mustNotRegex || [])]) { const hit = t.match(new RegExp(r)); if (hit) throw new Error(`${file}: «${hit[0]}» matches /${r}/ and must not appear`); }
        console.log('ok', file);
      }
  }
})().catch((e) => { console.error(e); process.exit(1); });
