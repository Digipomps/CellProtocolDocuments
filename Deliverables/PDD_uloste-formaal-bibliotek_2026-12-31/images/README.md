# Bildene

v2-bildene er godkjent av Kjetil 2027-01-01 og er fasit for `test.gui.parity`.

v3 finnes bare der flaten er endret etter godkjenningen:

| Tilstand | Endring |
|---|---|
| `bli-med`, `feil-sending`, `ingen-treff` | Linjen «Fra: deg, med navnet ditt» er lagt til over det som sendes. |
| `forslag-sendt` | Ny tilstand: kvittering på et eget forslag. |

De åtte andre bildene er like v2, piksel for piksel.

v4 (2027-01-02) finnes der flaten er synlig endret etter prøven i HAVEN-appen:

| Tilstand | Endring |
|---|---|
| `bli-med`, `feil-sending`, `ingen-treff` | Det som sendes, har alltid linjen «Tillegg: det du eventuelt skriver over». Teksten gjentas ikke mens noen skriver. |
| `feil-lasting` | Bare avstand: boksen ligger litt høyere eller lavere, fordi den tomme plassen til nivåknappene er en liste og ikke et rutenett. |

De åtte andre bildene er rendret på nytt fra det endrede skjelettet. Forskjellen fra de godkjente er høyst én piksel i kanter.

## `haven-<tilstand>-<pc|mobil>-v2.png`: rendret fra skeleton

Tatt med CellScaffolds egen web-renderer i Chromium, 1180×820 og 390×844, fra `../skeleton/dette-kan-haven-bli.cellconfiguration.json` og `../skeleton/state-*.json`. Filene er fra CellScaffold `origin/main` `64f57e41`:

| Fil | md5 |
|---|---|
| `Public/js/skeleton-runtime.js` | `a93b5c750b0bc93e17e59b8b81f3cc8b` |
| `Public/js/haven-localization.js` | `ce346f7e9e9c13cca89a48988ebdef98` |
| `Public/css/porthole-webo.css` | `19cf9a06c9769515618d77785f526235` |
| `Public/css/admin-skeleton.css` | `d9db46c40a11beb6e68b20dc7196ede6` |

Tilstander: `fylt`, `apen`, `bli-med`, `kvittering`, `ingen-treff`, `forslag-sendt`, `feil-sending`, `feil-lasting`.

Cellen er bygd med Swift 6.2.4 på Linux. Tilstanden den gir fra seg er lik `state-*.json` felt for felt for de seks første (`testDumpStatesForRendering`). De to feiltilstandene er dekket av egne tester, ikke sammenlignet felt for felt.

**Målt** (`render-report.json`): ingen feil i konsollen, ingen element rendereren ikke kjenner, ingen vannrett rulling og ingen knapp uten navn i de 16 bildene. 20 prøver viser hva hver knapp og hvert felt sender.

**Ikke vist av bildene:**
- HAVEN-appen (SwiftUI). `mobil` er web-rendereren i mobilbredde.
- Hele HAVEN. Cellen er prøvd i et lite bygg med Meld feil, ikke i en kjørende tjener.

**Funnet underveis:**
- Web-rendereren fyller lister i høyst tre nivåer. Den fjerde blir stående tom. Flaten holder seg til tre, og en test må passe på det.
- Skrevet tekst sendes til cellen 240 ms etter siste tastetrykk. Verten sender ventende tekst før en knapp utføres, så teksten kommer med.
- Skrivefeltet mister markøren hvis teksten ligger i en rad. Derfor ligger den på roten.
- Veggen med ruter er skjult på mobil, fordi rutene blir for små å treffe. Temavelgeren og listen dekker det samme.
- Den som trykker på en rute, får formålet øverst i listen. Det avgjør cellen.
- Ønskekanalen kan ta med formålet i `purposeTree.nodes`. Prøvd mot den ekte innboksen i testen.

Rendre på nytt: `python3 ../skeleton/gen_skeleton.py && WEB_SRC=<mappe med de fire filene> node render.js`

## `bibliotek-*-v1.png`: tidlige skisser i HTML

Tatt fra `side/index.html`. Brukt ved G1. Erstattet av v2, bortsett fra Butlers svar nederst i `bibliotek-fylt-desktop-v1.png`.
