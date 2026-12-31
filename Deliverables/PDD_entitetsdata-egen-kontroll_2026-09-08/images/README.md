# Referansebilder — G1-GUI

**Disse er mockups, ikke Porthole-preview.** Flatene bor i Swift-fabrikker i Binding, som ikke har
en preview-loop (`cellconfiguration-skeleton-authoring` → «Surfaces built in Binding Swift
factories»). Bildene er rendret fra HTML i samme bredde som flaten, for å avstemme forventningen
før kode. De er akseptansereferanse for `test.gui.parity` ved P5.

| Fil | Flate | Tilstand |
|---|---|---|
| `entitet-forsegling-v1.png` | Genesis | Forseglingsøyeblikket, utløst av at data må persisteres |
| `import-tom-v1.png` | Relasjoner | Tom — droppsone og to veier inn |
| `import-forhandsbilde-v1.png` | Relasjoner | Forhåndsbilde med kontekstnavn, kolonnetolkning og advarsel |
| `entitetsdata-editor-v1.png` | Entitetsdata | Generelt redigeringsverktøy, én verdi under endring |
| `forslag-venter-signatur-v1.png` | Forslag | Modellforslag som venter på eierens signatur |
| `keypath-chat-v1.png` | Chat | Oppslag av keypath, og en endring som blir et forslag |

## Dette kan dagens skeleton rendre

Kort, dropsone, felt, knapper, skillelinjer, lister med `flowElementSkeleton`, merkelapper,
fargede meldingsbokser og seksjonsoverskrifter — alt fra `FileUpload` (med `supportsDrop`),
`TextField`, `Button`, `Divider`, `List`, `Text`, `VStack`/`HStack`, og modifierne `background`,
`cornerRadius`, `borderColor`, `shadowRadius`, `foregroundColor`, `fontStyle`, `fontSize`,
`fontWeight`, `padding`.

## RENDERINGSERKLÆRING

Bildene er mockups, ikke Porthole-preview. Derfor står det her hva skjelettet **ikke** kan rendre slik
bildene viser det. Denne listen er artefaktet G1-GUI hviler på i stedet for `skeleton/`, og den er
etterprøvd mot kildekoden 2026-09-15 — to av punktene var opprinnelig feil og er rettet.

1. **Tabellene.** Det finnes ingen `Table`. Radene i kolonnetolkningen, entitetsdata-listen og
   forslagsdiffen er `List`-rader, altså `VStack` per rad. Kolonnejustering må gjøres med `HStack`
   og faste bredder, eller `Grid` med `fixed`-kolonner. Den rene kolonnejusteringen i bildene er
   ikke oppnåelig som vist — forvent rader som brytes, eller et strammere `Grid` med mindre
   kontroll over bredder.
2. **Monospace på keypaths.** Bekreftet mangel. `fontStyle` går gjennom `fontFromStyle`
   (`SkeletonView.swift:16`) til de elleve semantiske `Font`-rollene, og `fontSize` gir
   `.system(size:weight:)` uten `design:`-parameteren (`:1693`). Det finnes ingen vei til
   `.monospaced`. Keypaths blir vanlig tekst i en annen farge. Foreslått som `fontDesign` i
   `SKELETON_UTVIDELSESFORSLAG_2026-09-15.md` F2.
3. **Chat-boblene.** `cornerRadius` er én verdi — de asymmetriske hjørnene finnes ikke. Og
   maksbredde i prosent (76 % / 86 %) er ikke i modifier-listen; `width` og `maxWidthInfinity`
   finnes, prosent gjør det ikke.
4. **~~Blandet styling inne i én setning~~ — dette var min feil, det finnes.**
   `styleRole: "markdown"` kjører teksten gjennom `AttributedString(markdown:)` med
   `interpretedSyntax: .full` (`SkeletonView.swift:1667, 1722`). Uthevet tekst midt i en setning
   virker, med riktig linjebryting. **Men:** markdown slås av så snart teksten har en lokalisering
   (`:1723`), så en oversatt streng mister uthevingen og viser stjernene. Meldt som F5b.
5. **De nummererte stegene** i forseglingsbildet har en smal førstekolonne. Gjøres med `HStack` og
   fast bredde; justeringen blir omtrentlig.

## En regel bildene holder, og som må holdes i koden

**Ingen av tilstandene er laget med `visible(when:)` på rotnivå.** Tomme lister rendrer ingenting,
og tekst som ikke gjelder er tom fra cellen. Det er cellen som bestemmer hva som vises, ikke en
betingelse rendereren ikke kan slå opp. Dette er `lesson.unresolvable-condition-is-invisible`, og
det er grunnen til at Relasjoner-flaten sto tom i to uker. `test.skeleton.no-unreachable-elements`
må være grønn for hver av disse flatene.

## v2 (2026-12-31): generell viser og editor for nøstede, distribuerte data — venter G1-GUI

HTML-mockup, ikke Porthole-preview. Kilde og render-skript: `images/kilde-v2/entitetsdata-v2.html` og `images/kilde-v2/render.js` (Playwright med installert Chrome, bredde 1240, skala 2, skjermbilde av kortet). Alle verdier er oppdiktede eksempler; ingen ekte persondata.

| Fil | Tilstand |
|---|---|
| `entitetsdata-navigere-v2.png` | Tre med nøstede verdier, kilde per familie, et objekt åpnet som felt |
| `entitetsdata-endre-v2.png` | Samme objekt endret som rå JSON; viser hvor det skrives og hvilken revisjon det bygger på |
| `entitetsdata-utilgjengelig-v2.png` | Familie montert på et annet scaffold som ikke svarer; reservekopi vises, endring sperret |
| `entitetsdata-konflikt-v2.png` | Signert endring avvist fordi kilden har gått videre; ingenting overskrevet |

### RENDERINGSERKLÆRING v2 (hva skjelettet ikke kan tegne slik bildene viser)

1. **Treet** blir `Tree` (SkeletonDescription.swift:2593) med rader som cellen lager ett nivå om gangen. Kolonnene keypath/verdi/kilde blir `HStack` med faste bredder; justeringen blir omtrentlig (samme som punkt 1 over).
2. **Monospace** på keypaths og verdier finnes ikke (punkt 2 over). De blir vanlig tekst i egen farge.
3. **JSON-fanen** blir `TextArea` med vanlig tekst. Mørk bakgrunn kan settes, men syntaksfarger og markering av den endrede linjen kan ikke vises.
4. **Merkelappene** (kilde, kopi, reservekopi, utilgjengelig, ingen tilgang) er `Text` med `background` og `cornerRadius`; det finnes.
5. **To-kolonne-sammenligningen** i konflikt-bildet er `HStack` med to `VStack`; den bryter til under hverandre på smal skjerm.
6. **Kilde-kolonnen forutsetter lesesvar med rolle og alder** fra lagringskontrakten (plassering WP2) og `unavailable` fra GeneralCell.get (WP5a). Uten dem kan cellen bare vise «kilde ukjent», ikke det bildene viser.
7. Butler-inngangen er én knapp i toppen (`purpose://gui.butler-access-on-every-surface`).
