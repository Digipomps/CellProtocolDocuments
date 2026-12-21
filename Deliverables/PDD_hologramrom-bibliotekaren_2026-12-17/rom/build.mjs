// Bygger hologramrommet til én selvstendig index.html + data/ i en utmappe.
// Bruk: node build.mjs <ashen_arena-mappe> <utmappe>
// three og esbuild hentes fra <ashen_arena>/Tools/Web (three 0.180.0, samme som Rådssalen).
import { readFileSync, writeFileSync, mkdirSync, existsSync, cpSync, rmSync } from 'node:fs';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { join, dirname } from 'node:path';
import { createHash } from 'node:crypto';
const her = dirname(fileURLToPath(import.meta.url));
const [arena, ut] = process.argv.slice(2);
if (!arena || !ut) throw Error('Bruk: node build.mjs <ashen_arena> <utmappe>');
const web = join(arena, 'Tools/Web');
const { build } = createRequire(join(web, 'package.json'))('esbuild');
const slagFil = join(arena, 'Hologramrom/romslag/romslag.mjs');
const harSlag = existsSync(slagFil);
const b64 = f => 'data:image/png;base64,' + readFileSync(join(her, 'tex', f)).toString('base64');
const res = await build({
  entryPoints: [join(her, 'src/main.mjs')], bundle: true, format: 'esm', minify: true, write: false, target: 'es2022',
  nodePaths: [join(web, 'node_modules')], legalComments: 'none',
  plugins: [{
    name: 'virtuelle', setup(b) {
      b.onResolve({ filter: /^romslag$/ }, () => ({ path: harSlag ? slagFil : join(her, 'romslag-stub/romslag.mjs') }));
      b.onResolve({ filter: /teksturer\.mjs$/ }, () => ({ path: 'teksturer', namespace: 'v' }));
      b.onLoad({ filter: /.*/, namespace: 'v' }, () => ({ contents: `export default ${JSON.stringify({ gulv: b64('ornament_gulv.png'), frise: b64('ornament_frise.png') })};`, loader: 'js' }));
    },
  }],
});
const kode = res.outputFiles[0].text.replace(/<\/script/gi, '<\\/script');
const html = readFileSync(join(her, 'src/mal.html'), 'utf8').replace('href="./">← Bibliotekarens hus', 'href="../">← Bibliotekarens hus').replace('/*KODE*/', () => kode);
mkdirSync(ut, { recursive: true });
rmSync(join(ut, 'data'), { recursive: true, force: true });
writeFileSync(join(ut, 'index.html'), html);
mkdirSync(join(ut, 'data/figurer'), { recursive: true });
for (const f of ['graf.student.json', 'graf.gjest.json', 'graf.uvedkommende.json', 'graf.tilbakekalt.json', 'graf.student-uten-samtykke.json', 'hendelser.json', 'book23.json', 'figurer.json', 'flater.json'])
  cpSync(join(her, 'data', f), join(ut, 'data', f));
cpSync(join(her, 'data/figurer'), join(ut, 'data/figurer'), { recursive: true });
cpSync(join(her, 'data/flater'), join(ut, 'data/flater'), { recursive: true });
// Hver flate en celle viser til, skal ha en forhåndsvisning (Kjetil 21.12.2026). Mangler ett bilde, stopper bygget.
const flateliste = JSON.parse(readFileSync(join(her, 'data/flater.json'), 'utf8')).flater;
const brukt = new Set(JSON.parse(readFileSync(join(her, 'data/graf.student.json'), 'utf8')).noder.flatMap(c => c.flater || []));
const mangler = [...brukt].filter(n => !flateliste[n]?.bilde || !existsSync(join(her, flateliste[n].bilde)));
if (mangler.length) throw Error('Flater uten forhåndsvisning: ' + mangler.join(', '));
const sha = createHash('sha256').update(html).digest('hex');
console.log(`index.html ${(html.length / 1024).toFixed(0)} KiB sha256 ${sha.slice(0, 16)} romslag=${harSlag ? 'med' : 'uten'}`);
