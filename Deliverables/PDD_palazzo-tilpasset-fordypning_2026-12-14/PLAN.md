# PLAN — Min Palazzo speiler meg, og Sicilia kan fordypes

Oppgavemappe: `PDD_palazzo-tilpasset-fordypning_2026-12-14` · G1 godkjent 2026-12-14 15:14Z (alle A) · G1-GUI godkjent 2026-12-14 22:00Z · Iterasjon 2 (etter Kjetils svar 22:11Z): til G1 på endringen, G1-GUI på to nye bilder og G2.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå (G2) | Svare på beslutningspakken nederst: G2, ja til staging, og eventuelt én setning med betinget prod-tillatelse | Alle ja frem til prod samles her (regel «ja-behov samles») |
| Etter staging | Ingenting, med mindre du vil se selv: det syntetiske testparet kjører akseptprøven (regel E) | — |
| G3 | Se ACCEPT.md: bildene side om side med staging, og testresultatene | Bare du kan si at formålet er nådd |

Ingen annen handling fra deg er planlagt. Spørsmål som dukker opp underveis og ikke står i pakken, føres som funn og stilles samlet.

## Rekkefølge og hvem

![Baner](images/plan-baner-v1.png)

**Regel C:** Palazzo har andre skiver i flyt (blant annet «Mine arrangementer» på samme side). Kode i PalazzoScaffold (AP1–AP3, AP6) starter først når forrige Palazzo-skive er på staging eller stoppet med en grunn. AP0, AP4 og AP5 rører ikke Palazzo-koden og kan starte etter G2.

**Regel F:** CellScaffold-endringen i AP5 får PR mot CS main i samme runde; ingenting går til prod før SHA-ene ligger i main eller i en åpen PR mot main.

## Arbeidspakker (1:1 mot bladformålene i FORMAALSSPEC §1)

| AP | purposeRef | Hva | Utfører | Tester som skal bli grønne | Artefakter |
|---|---|---|---|---|---|
| AP0 | (avhengigheter §2) | **Måling, ingen kode.** (a) Hva `insight.interests` gir for testgjest A på staging før og etter en reaksjon. (b) Om PalazzoScaffold kan lese en celle i CellScaffold over den eksisterende broen (i dag er broen målt bare CS → PZ). (c) Hva som finnes for «gjesten er her i huset» (ankomst på bordbestilling, kelnerflate). Resultat i `maaling/AP0.md` | Claude | — | `maaling/AP0.md` |
| AP1 | `.settings-editable`, `.level-is-self-declared`, `.house-sees-nothing-new` | `PalazzoEntityCell`: nye handlinger `entity.settings.interest.add/remove/toAvoid`, `entity.settings.avoid.remove`, `entity.settings.level.<nivå>` (med `emne`). Hver skriver en signert innstillingspost i gjestens entitet (historikken endres ikke; en «fjern» er en ny post som overstyrer). Signalgrafen leser siste innstilling per merkelapp som fasit. Nivå lagres per emne (`sicilia`, `mat`, `vin`, `kultur`). Ny avtalbar nøkkel `insight.preferences` (interesser, unngå, nivå) som huset bare leser med avtale | Claude | `test.fordyp.settings-roundtrip`, `test.fordyp.no-tracking`, `test.cell.auth-negative` |
| AP1b | `.house-asks-at-first-link`, `.house-reads-only-while-present`, `.house-share-visible` | Første tilknytning: huset legger én forespørsel om `insight.preferences` gjennom `PalazzoAccessContractCell` (eksisterende samtykkeflyt). Avtalen får vilkåret «aktiv økt eller til stede i huset» som `LookupCondition` mot en ny nøkkel i gjestecellen. Avslag huskes. «Delt med Palazzo» viser raden med vilkår og «Trekk tilbake» | Claude | `test.fordyp.first-link-consent`, `test.fordyp.house-negative`, `test.fordyp.share-revoke` | PZ-commit | `contract/innstillinger_contract_v1.json` + fixtures |
| AP2 | `.settings-visible` | Gjesteflaten: seksjonen «Dine innstillinger» fra `PalazzoGuestConfigurationFactory`, byte-lik `skeleton/innstillinger-{tom,fylt}.json` (kanonisk JSON). `palazzo-visitt.js`: `submitLabel` (patchen i `images/kilde/tegner-submitlabel.patch`) | Claude | `test.fordyp.settings-render`, fabrikk = fixture, `test.skeleton.no-unreachable-elements` | PZ-commit |
| AP3 | `.feed-follows-settings`, `.deeper-on-request` | «Fra Sicilia»: sortering og skjuling i gjestecellen (samme regel som `images/kilde/lag_flater.py`: flest treff først, ellers frørekkefølge; unngå skjuler med «Vis dem likevel»). Artikkelen: «Mer om dette» med nivålinje, utdrag eller «Jeg kan dette, vis mer», eller «ingen treff». Artikler får `emne` (vin-tagg → vin, ellers mat; utvidbart) | Claude | `test.fordyp.order`, `test.fordyp.deeper` | PZ-commit |
| AP4 | `.sources-public-licensed` | Kildesamlingen: bekreft lisens for hver kilde i `contract/kilder-sicilia.json` på kildens egen side, hent korte utdrag ordrett med dato, ett utdrag per fil med lisens og kreditering i hodet. eAmbrosia tas bare inn hvis vilkårene finnes. Validator med negativ fixture (kilde uten lisens avvises) | Claude | `test.fordyp.license-manifest` | `kilder/` (korpusmappe), validator |
| AP5 | `.reuse-librarian`, `.cited-or-silent` | CellScaffold: `CommonsLibrarianCell` får et navngitt korpus i tillegg til dagens (eget manifest og egen rot, `audience: public-only`, uten modell). Svar: utdrag + kreditering fra manifestet, eller tomt. Dagens korpus og Kallimachos-oppførsel uendret | Codex (CS, via køen) | `test.fordyp.citations`, eksisterende `CommonsLibrarian*`-suiter grønne | CS-gren + PR mot main |
| AP6 | `.cited-or-silent`, `.reuse-librarian` | PalazzoScaffold henter «Mer om dette» fra bibliotekarcellen (veien avgjøres av AP0, se beslutningspakken). Feiler oppslaget: «Palazzo har ikke mer om dette ennå», aldri annen tekst | Claude | `test.fordyp.cell-boundary`, `test.fordyp.citations` (ende til ende) | PZ-commit |
| AP7 | `.root`, `purpose://gui.butler-access-on-every-surface` | Staging: syntetisk testpar setter interesse og nivå, ser «Fra Sicilia» endre seg, åpner fordypning med kilde, logger ut og inn. Skjermbilder i samme to bredder som G1-GUI, pikselsammenligning mot referansen, Butler-inngangen sjekket. ACCEPT.md | Claude + Deploy | `test.fordyp.e2e`, `test.gui.parity`, `test.gui.load-time`, `test.gui.butler-access` | ACCEPT.md, TESTRESULT.md |

Bygg og test: `swift build --build-tests` og `swift test --filter <endret suite>` lokalt på `/Volumes/HavenBygg` etter unntakene i rot-CLAUDE.md, så én kandidat per SHA i køen. PZ-gate og image på `haven-bygg` (`HAVEN_GATE_RUNNER` er satt i DiMy-io/PalazzoScaffold, sjekket 14.12), så ingen GitHub-minutter og ikke eget ja per image.

## Dataflyt

Se `dataflow.md`.

## Ja-behov frem til prod (beslutningspakke for G2)

1. **G2** på denne planen.
2. **G1 på iterasjon 2 og G1-GUI på de to nye bildene** (`images/samtykke-foerste-gang-*-v1.png`, `images/delt-med-palazzo-innstillinger-*-v1.png`), og svar på spørsmål 6 og 7 i FORMAALSSPEC (anbefalt A og A).
3. **Brovei for oppslaget (bare hvis AP0 viser at PZ ikke kan lese en CS-celle over broen):** anbefalt å la bibliotekarcellen kjøre i CellScaffold og gi PalazzoScaffold en utgående broforbindelse for lesing av ett offentlig keypath. Alternativet er at korpuset leses av en kopi av cellen i PalazzoScaffold. Sier du ingenting her, gjelder anbefalingen.
4. **Staging:** ja til at Deploy setter PZ-kandidaten og CS-kandidaten fra denne skiven på staging når de er grønne i køen.
5. **Prod (valgfritt, regel D):** hvis du vil, skriver du selv en setning som «prod når akseptsteg 1–4 i AP7 er grønne på staging for PZ-SHA X og CS-SHA Y». SHA-ene fylles inn når de finnes; uten setningen spør jeg om prod når staging er grønn.

Hva «G1, G1-GUI, G2, ja til staging» godtar: iterasjon 2 av formålstreet, de to nye bildene, A på spørsmål 6 og 7, anbefalingen i punkt 3 hvis AP0 trenger den, og staging. Prod spørres når staging er grønn, med mindre du skriver setningen i punkt 5.

## Neste (utenfor denne skiven)

- Spørsmål om Sicilia i den private samtalen (RAG), på samme kildesamling (G1 svar 3A).
- Klikkbare kildelenker og tekststiler i /visitt-tegneren (Palazzo-skeleton-arbeidet).
- Flere emner (kultur, steder) når kildesamlingen har dem.
- Egen PDD: huset finner gjestens entitet etter telefon eller e-post (Kjetil 14.12 22:11Z), hvis spørsmål 7 får A.
