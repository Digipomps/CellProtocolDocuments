# Bilder til G1-GUI — Romslaget rundt Hologramrommet

Tre bilder, versjon 1, rendret 2026-12-17 på Kjetils Mac (Blender 5.1.1, hodeløs, Cycles, 64 samples).
Samme kamera fra plattformen i alle tre, så det eneste som endrer seg er slaget.

| Bilde | Viser | Formål |
|---|---|---|
| `romslag-fjernt-v1.png` | Ved ankomst: slaget langt unna over horisonten, små skip, tynne stråler | naermere, skip, vaapen |
| `romslag-naermere-v1.png` | Etter noen minutter: nærmere, flere skip, en antimateriebombe bak slaget | naermere, vaapen |
| `romslag-naert-v1.png` | Nærmest: store skip over rekkverket, et skip som brekker, en atombombe ved horisonten | naermere, om-stedet, vaapen |
| `romslag-kikkert-v1.png` | Kikkerten av messing ved rekkverket, slaget bak | kikkert |
| `romslag-kikkert-utsikt-v1.png` | Gjennom kikkerten (ca. 135 m, 95 mm-objektiv): helteskip med tårn, opplyst hangar, fem marinesoldater på dekk og tre ute med livliner | folk, stil, kikkert |

## Hvordan de er laget

`kilde/romslag_scene.py` leser rommets egen Blender-scene (`PDD_hologramrom-bibliotekaren_2026-12-17/images/kilde/scene.py`) fram til «hologrammet», slik at plattform, portal, fremviser og himmel er nøyaktig de godkjente. Den filen endres ikke. Deretter bygges slaget i «tilsynelatende» avstand og skaleres inn i sonen 60–180 m som rommet gir plass til. Blekklinjer (Freestyle) bare på skipene. Arbeidsfiler: `/Volumes/HavenBygg2/romslaget-20261217/`.

    Blender --background --factory-startup --python kilde/romslag_scene.py -- <rom-scene.py> <tex-mappe> <utmappe> fjernt|naermere|naert 64

## RENDERINGSERKLÆRING

Dette er en 3D-scene, ikke en skjelettflate. Bildene er et designforslag for stemning og opptrapping; slaget bygges i three.js som en modul rommet laster (`romslag.mjs`). Det dagens skjelettformat ikke kan rendre:

- 3D-scener, kamera, glød, blekklinjer og animasjon finnes ikke i Skeleton.
- Slaget har ingen tekst og ingen knapper, så det finnes ingen skjelett-JSON å vise.

## Hva bildene ikke viser, og hva som vil endre seg

- **Skipene er grove skisser av enkle former.** I rommet skal de være glTF-modeller fra Blender med mye mer detalj (lagdelte skrog, rør, luker, Giménez-stil), laget med `haven-3d-blender` når den finnes.
- **Hologrammet står tomt** i bildene; grafen eies av rommet og vises i rommets egne bilder.
- **Alt står stille.** I rommet beveger skipene seg, strålene blinker, prosjektilene flyr og bombene vokser og falmer.
- **Himmelen og sola er litt dempet** i de to nærmeste bildene. Det er et forslag (spørsmål 4); rommet eier himmelen.
- **Folkene er enkle figurer** (lange ben, kappe, hjelmkam, langt våpen). De endelige figurene lages i Blender med mer detalj; stilen vurderes mot Moebius og Giménez.
- **Utsikten er litt bleik** av lyset fra strålene foran; i rommet styrer studenten kikkerten selv.
- Ingen modeller fra `/Volumes/Backup/3DPrint/Modeller` er brukt.

## Opptaksvei ved G3

Skjermbilde fra rommet i Chrome på en Mac med samme kameraposisjon (plattformen ved portalen, mot nord), med `settNaerhet(0)`, `(0.5)` og `(1)`, tatt med Playwright mot den publiserte siden. Ikke prøvd ennå: siden finnes ikke.
