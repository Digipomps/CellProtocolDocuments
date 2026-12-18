// AP10: én ny dør i Bibliotekarens hus. Legger én knapp i husets index.html og rører ikke resten.
// Bruk: node hus.mjs <husets index.html inn> <index.html ut>. Samme mønster som Council/house.mjs.
// Bygges huset på nytt fra Kiosk/index.html, må denne kjøres på resultatet igjen (står i KOORDINERING).
import { readFileSync, writeFileSync } from 'node:fs';
const html = readFileSync(process.argv[2], 'utf8');
const anker = '<button id="btn-friend"';
if (html.split(anker).length !== 2) throw Error('Fant ikke husets navigasjon (btn-friend) nøyaktig én gang');
if (html.includes('btn-hologram')) throw Error('Døren finnes allerede');
const knapp = `<button id="btn-hologram" style="border-color:#7ff3ff;color:#c9fbff" title="Rund plattform med et hologram av cellene Bibliotekaren kjenner">Hologramrommet →</button>
    `;
const skript = `<script>
  document.getElementById('btn-hologram').onclick = () => location.assign(new URL('./Hologramrom/', location.href));
</script>`;
writeFileSync(process.argv[3], html.replace(anker, knapp + anker).replace('</body>', skript + '\n</body>'));
