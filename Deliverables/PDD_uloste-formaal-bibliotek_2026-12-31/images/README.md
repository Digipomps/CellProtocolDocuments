# Bildene

v2-bildene er godkjent av Kjetil 2027-01-01 og er fasit for `test.gui.parity`.

## `haven-<tilstand>-<pc|mobil>-v2.png`: rendret fra skeleton

Tatt med CellScaffolds egen web-renderer i Chromium, 1180×820 og 390×844, fra `../skeleton/dette-kan-haven-bli.cellconfiguration.json` og `../skeleton/state-*.json`. Filene er fra CellScaffold `origin/main` `64f57e41`:

| Fil | md5 |
|---|---|
| `Public/js/skeleton-runtime.js` | `a93b5c750b0bc93e17e59b8b81f3cc8b` |
| `Public/js/haven-localization.js` | `ce346f7e9e9c13cca89a48988ebdef98` |
| `Public/css/porthole-webo.css` | `19cf9a06c9769515618d77785f526235` |
| `Public/css/admin-skeleton.css` | `d9db46c40a11beb6e68b20dc7196ede6` |

Tilstander: `fylt`, `apen`, `bli-med`, `kvittering`, `ingen-treff`, `feil-sending`, `feil-lasting`.

**Målt** (`render-report.json`): ingen feil i konsollen, ingen element rendereren ikke kjenner, ingen vannrett rulling og ingen knapp uten navn i de 14 bildene. 20 prøver viser hva hver knapp og hvert felt sender.

**Ikke vist av bildene:**
- HAVEN-appen (SwiftUI). `mobil` er web-rendereren i mobilbredde.
- Cellen `cell:///UnsolvedPurposes`. Den finnes ikke. Tilstandene er kontrakten den skal levere, og kvitteringen MF-0001 er et eksempel.
- Explore-validering og `SkeletonReachabilityAudit`: ikke kjørt, fordi cellen mangler og revisjonen krever Swift-bygg.

**Til G2:**
- Web-rendereren fyller lister i høyst tre nivåer. Den fjerde blir stående tom. Flaten holder seg til tre, og en test må passe på det.
- Skrevet tekst sendes til cellen 240 ms etter siste tastetrykk. Test at tekst kommer med når noen skriver og straks trykker «Bli med på dette».
- Veggen med ruter er skjult på mobil, fordi rutene blir for små å treffe. Temavelgeren og listen dekker det samme.
- Den som trykker på en rute, får formålet øverst i listen. Det avgjør cellen.
- Ønskekanalen kan ta med formålet i `purposeTree.nodes`. Det er lest i koden, ikke prøvd.

Rendre på nytt: `python3 ../skeleton/gen_skeleton.py && WEB_SRC=<mappe med de fire filene> node render.js`

## `bibliotek-*-v1.png`: tidlige skisser i HTML

Tatt fra `side/index.html`. Brukt ved G1. Erstattet av v2, bortsett fra Butlers svar nederst i `bibliotek-fylt-desktop-v1.png`.
