# G1-GUI-bilder v1 — palazzo innlegg etter arrangement, skive 1 (2026-12-11)

Rendret med CellScaffolds egen web-renderer uten server (Playwright, Google Chrome), fra skjelett-JSON i `../skeleton/`
og Palazzo-temaet `../theme/Palazzo Sosial.css` (samme som de godkjente arrangementsflatene 08.12).
Web 1050 px (pekeenhet), app 390 px (berøring). Alle navn, retter og viner er oppdiktet (eksempel); «Eksempelprodusent» er plassholder.
Tallene «6 gjester» og «2 gjester» er eksempeldata, ikke tall fra Torsdagsklubben 10.12.

Renderer fra CellScaffold origin/main 208aa91ec (md5):
- skeleton-runtime.js c67415883d06828660eaa921317d8a98
- porthole-webo.css f34b29e9b375030c69cfa259367cf24a
- haven-localization.js e424e58703fc8b1514a29bf9ab045259

Bygg: `PDD_ARRCHAT=<PDD_palazzo-arrangementschat_2026-12-08> python3 gen_skeleton.py && WEB_SRC=<eksport> NODE_PATH=<playwright> node render.js`.
Klikk på hver synlige knapp er logget i `render-report.json` (handlingene cellen må ta imot).

| Flate | Tilstander (hver i -web og -app) |
|---|---|
| vert-innlegg (vertens utkast) | vert-innlegg-tom, vert-innlegg-fylt (omtalt person har ikke svart, kan ikke publisere), vert-innlegg-klar, vert-innlegg-publisert |
| arrangement-kanal-med-kort (gjest) | gjest-kort |
| gjest-innlegg (gjest) | gjest-innlegg |
| omtale (den som nevnes) | omtale-spoersmaal, omtale-ja, omtale-nei |

Sett av Claude før sending: vert-innlegg-fylt-web, vert-innlegg-tom-app, vert-innlegg-publisert-web, gjest-kort-web, gjest-innlegg-app, omtale-spoersmaal-web (i første rendring; to plassholdere er kortet ned etterpå). De andre tolv er ikke åpnet; rapporten viser 0 feil, 0 ustøttede elementer og 0 sideveis overløp for alle 18.

## RENDERINGSERKLÆRING
- Bildene er rendret fra kandidat-skjeletter; ingen av flatene finnes i prod. `PalazzoEventRecapCell` finnes ikke; dataene er formen cellen skal levere.
- Det festede kortet i kanalen er en ny rad (`pinnedRows`) i Samtaler-skjelettet. Om dagens kanalflate i prod kan vise den uten endring i CS, er ikke målt (§2).
- Feltet «Det faglige» er en `TextArea` med fast høyde; lang tekst ruller inne i feltet (se vert-innlegg-fylt).
- «Hent fra kveldens meny» forutsetter at kveldens meny finnes som data; det er ikke lest (§2). Uten det faller knappen bort og rader skrives inn.
- Bilder i innlegget støttes ikke i denne skiven.
- Webfontene (Playfair Display, Jost) lastes fra temaet der de finnes; ellers systemfonter.
- Skive 2 (samtykke til opptak via lenke) har ingen bilder ennå.
- Motstykket ved G3 tas med samme Playwright-vei mot staging, innlogget som syntetisk testpar, i 1050 og 390 px.
