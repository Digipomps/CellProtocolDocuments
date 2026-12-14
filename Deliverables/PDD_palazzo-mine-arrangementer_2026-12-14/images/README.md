# G1-GUI-bilder — Mine arrangementer på Min Palazzo-side

RENDERINGSERKLÆRING

- Bildene er ikke rendret fra skjelett-JSON. Min side (`/visitt`) tegnes av Palazzos egen tegner
  (`PalazzoScaffold/Public/js/palazzo-visitt.js`), ikke av Porthole.
- Metode: Playwright logget inn testgjest A (`pz-gjest-a-1205`) på staging, åpnet
  `https://palazzo-staging.digipomps.org/visitt` (PZ 77dc446 i prod; staging samme linje), satte inn et
  `<section class="visit-stack">` med sidens egne klasser foran «På menyen», og tok et utklipp av
  hele siden fra «Fra Sicilia» til avsnittet (PC 1280 bred, mobil 390 bred, skala 2).
- Skriptet: `/Volumes/HavenBygg/hd0545-e2e/mine-arr-bilder.cjs` (kopi: `render/mine-arr-bilder.cjs`).
- Eksempeldata: arrangementsnavn, dato, sted, personnavn, meldinger og tall er oppdiktet. De ekte
  verdiene kommer fra leseadressen i HAVEN (dato og sted slik verten skrev dem).
- Den stiplede rammen er bare markering i bildet.
- Hva skjelettet ikke kan i dag: et skjelett på Palazzo kan ikke hente data fra gjestens HAVEN-konto på
  en annen vert; se FORMAALSSPEC §6 spørsmål 2.
- Opptaksvei ved G3: samme skript uten innsetting, mot staging etter utsetting, testgjest B med et
  ekte arrangement.
