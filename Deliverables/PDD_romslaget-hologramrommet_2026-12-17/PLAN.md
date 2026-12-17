# PLAN — romslaget rundt Hologramrommet

G1 og G1-GUI godkjent 2026-12-17 18:56Z (Kjetil: «G1 og G1-GUI godkjent»). Denne planen ber om G2.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si ja eller nei til G2 (denne planen) og beslutningspakken nederst | Uten G2 skrives ingen kode |
| Når slaget er grønt lokalt i rommet | Se film og bilder av slaget i rommet før utlegging | Bildet er referansen, filmen viser bevegelsen |
| Etter utlegging | Velg fem personer til opplevelsesprøven | Rotformålet måles på folk, ikke på kode |

## Skiver

Én skive om gangen. Skive 1 er det minste studentene merker fra husets dør: slaget rundt rommet og kikkerten.

- **Skive 1 (denne planen):** slaget med tid som eneste driver (fjernt til nærmest på 12 min), to flåter i tre størrelser, alle våpentyper, folk, kikkert, trygt lys, modellene fra Blender.
- **Skive 2 (egen G2 senere):** slaget trekker seg tilbake når studenten løser noe i rommet (spørsmål 1), og lyd (spørsmål 3).

Avhengighet: rommet finnes ikke ennå (romtrådens G2). AP1 og AP2 kan gjøres før det; AP3–AP5 trenger rommet for å kunne prøves i det, men bygges mot en liten prøvescene med samme målestokk til da.

## Skjelett eller bygg

Ingen skjelettflate og ingen Swift. Slaget er én ES-modul (`romslag.mjs`, som eksporterer `lagRomslag`, `kikkertVisning` og `lagKikkertModell`) og glb-filer. Kildene versjoneres i denne mappen (`romslag/`), som rommets kilder i `PDD_hologramrom-bibliotekaren_2026-12-17/rom/`. Kopien rommet bygger fra ligger i `ParticleGenerator/prototypes/ashen_arena/Hologramrom/romslag/`; rommets byggeskript pakker den inn når den finnes og bygger rommet uten slag når den mangler (romtråden 17.12 19:54Z). three 0.180.0 kommer fra rommet som argument. Ingen kø, ingen image, ingen GitHub Actions.

## Arbeidspakker (skive 1)

| AP | purposeRef | Hva | Utfører | Test(er) | Leverer (§3) |
|---|---|---|---|---|---|
| AP1 | romslag.modeller, romslag.stil, romslag.folk, romslag.vrak | Modellene i Blender: to store skip og én bærer per flåte, fregatt og jager per flåte, helteskipet med hangar, tre typer marinesoldater (stående, i rommet med dyser, silhuett i vindu), et sett vrakrester og kikkerten. Designspråket står i DESIGNSPRAAK.md. Moebius/Giménez: lagdelte skrog, patina, kapper og hjelmkam. Eksport som glTF med enklere utgave for avstand. Bruker `haven-3d-blender` når den finnes; skriptene ligger i repoet. Codex vurderer hver modell mot stilen før den tas inn | Claude; Codex stilvurdering | test.romslag.gltf-kilde, test.romslag.stil, test.romslag.storrelser | glTF-filer, Blender-skript, stilvurdering i `panel/` |
| AP2 | romslag.naermere, romslag.skip, romslag.vaapen, romslag.om-stedet, romslag.vrak | Simuleringen uten grafikk: frøstyrt, bestemt av tiden alene. Flåteplasser, baner som presser mot plattformen, våpenhendelser, store bomber høyst én per 90 s, skip som går i stykker, avstand som faller fra ca. 175 til 90 m på 12 min | Claude | test.romslag.avstand-faller, test.romslag.vaapentyper, test.romslag.baner-mot-stedet (Node med falsk klokke) | `romslag-sim.mjs` med tester |
| AP3 | romslag.vaapen, romslag.trygt-lys | Grafikken i three.js: skip fra glTF, stråler, prosjektilsalver, eksplosjoner, bombeglimt med sjokkring, blekklinjer. `oppdater` gir lysglimtet til rommet eller null. Glimtbegrenser (høyst tre per sekund) og roligere variant med prefers-reduced-motion | Claude | test.romslag.glimt, test.romslag.redusert-bevegelse | kjørende prøvescene, opptak |
| AP4 | romslag.kikkert, romslag.folk | `kikkertVisning(kamera, retning)` med `{start(), oppdater(dt), stopp()}`, drevet av rommets animasjonsløkke, kameraet levert tilbake uendret, dobbel sirkel, 8–10×, mus og piltaster; overgang som klipp med prefers-reduced-motion. Folk plassert der kikkerten finner dem | Claude | test.romslag.kikkert-inn-ut, test.romslag.kikkert-tastatur, test.romslag.folk-synlige | kjørende prøvescene |
| AP5 | romslag.modul, romslag.rommet-virker, romslag.ingen-ord | `lagRomslag(THREE, scene, {kamera, sentrum, plattformRadius})` som avtalt med romtråden; `?slag=0`; bare objekter i 60–180 m; DOM lik før og etter; ingen tidtakere; bilder per sekund med og uten slag på en Mac. Kobles inn i rommet sammen med romtråden | Claude, romtråden kobler inn | test.romslag.grensesnitt, test.romslag.av-paa, test.romslag.ingen-tekst, test.romslag.ingen-polling, test.romslag.fps | modulen i rommet |
| AP6 | romslag (rot) | Opplevelsesprøven: fem personer tre minutter på plattformen, så «hva skjer rundt deg?», mot fasit skrevet før | Kjetil velger hvem; Claude skriver fasit og samler svar | test.romslag.opplevelse | ACCEPT.md |

Rekkefølge: AP1 og AP2 samtidig, så AP3 og AP4, så AP5 inn i rommet, så utlegging sammen med rommet, så AP6.

Ingen polling: alt går på rommets `requestAnimationFrame`. Modulen har ingen `setInterval`, `setTimeout` eller egen løkke (test.romslag.ingen-polling), og står stille når fanen er skjult.

## Beslutningspakke (alle ja skive 1 trenger)

1. **G2:** planen over.
2. **De fire valgene** (du godkjente G1 uten å svare, så jeg har brukt anbefalingene; si fra om noe skal være annerledes):
   1. Kobling til gåten: skive 2.
   2. 12 minutter til nærmest, aldri nærmere enn 60 m.
   3. Lyd: skive 2, av som standard.
   4. Himmelen dempes svakt når slaget er nær. Romtråden venter på ditt ja til akkurat dette, fordi rommet eier himmelen.
3. **Utlegging:** slaget legges ut sammen med rommet på librarian.haven.nexus, i samme utlegging romtråden ber deg om (ingen egen utlegging).
