# STATUS — formaal skrivemaate

- surfaces: cell, python, scaffold
- tags: normalization, purpose, taxonomy

## Porter
- G1: godkjent 2026-12-04        (Kjetil kl. 22:08: «G1 godkjent»; anbefalingene i §6 gjelder)
- G1-GUI: ikke relevant        (rendret bilde godkjent — bare for GUI-oppgaver)
- G2: godkjent 2026-12-05        (Kjetil kl. 17:11: «G2 godkjent»)
- G3: godkjent 2026-12-07        (Kjetil kl. 16:49: «G3 godkjent»)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-12-06 — Swift-porten skulle lande alene; Kjetil valgte «Land sammen med Agreement».
- 2026-12-07 — Tråden «Gjøre purposeRef påkrevd overalt» trengte porten på main for sin PR 125. PR 126 ble åpnet med `[skip ci]` og flettet av Kjetil samme dag, før Agreement. Agreement-grenen fletter main inn.
- 2026-12-07 — WP5 skulle måles av kartleggingstråden. Den var opptatt med annet, så målingen ble kjørt her med matcheren som ligger i repoet.

## Logg
- 2026-12-04: opprettet
- 2026-12-04 22:08: G1 godkjent av Kjetil. PLAN.md til G2.
- 2026-12-05 17:11: G2 godkjent av Kjetil.
- 2026-12-05: Swift-testen grønn på Macen (HD-0553): 4 av 4, hele suiten 2 167 og 0 feil.
- 2026-12-06: PR 74 flettet (regel, verktøy, migrert Book 23 med 745 noder).
- 2026-12-07: PR 126 flettet i CellProtocol (`43efa05`). T2 målt på Book-registeret. ACCEPT.md skrevet og lest uavhengig; avvikene er rettet eller ført opp. G3 venter på Kjetil.
- 2026-12-07 16:49: G3 godkjent av Kjetil. Punktene under «Det som ikke er oppfylt eller ikke bekreftet» i ACCEPT.md står åpne og følges i de trådene som eier dem.
