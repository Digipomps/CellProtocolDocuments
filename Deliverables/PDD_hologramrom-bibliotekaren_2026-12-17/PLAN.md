# PLAN — hologramrommet hos Bibliotekaren

G1 og G1-GUI godkjent 2026-12-17 18:30Z. G2 godkjent 19:52Z, med ja til utlegging og testparet hos Deploy for rotprøven.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si ja eller nei til G2 (denne planen), og svar på beslutningspakken nederst | Uten G2 skrives ingen kode |
| Når skive 1 er grønn lokalt | Si ja til å legge rommet ut på librarian.haven.nexus (ny fil + én dørknapp i husets indeks) | Utlegging går over SSH til verten, som krever ditt ja hver gang |
| Etter utlegging | Gi lenken til Sara og Ronny, eller la testparet gjøre rotprøven | Rotprøven er en student som forklarer grafen fra husets inngang |

## Skiver

Én skive om gangen (regel C). Skive 1 er det minste Sara og Ronny kan åpne og bruke fra husets dør.

- **Skive 1 (denne planen):** rommet på nett med syntetiske data, alle visuelle mål, celleflate med fire roller, kontrollpanel med Book 23 og figurer, skrevet samtale med Bibliotekaren, Butler-inngang, egen Blender-skill.
- **Skive 2 (egen G2 senere):** `data.snapshot` (forskningsuttrekk fra administratoren, Swift i CellScaffold), tale inn med måling av kandidater.
- **Skive 3 (egen G2 senere):** `data.meldingsrate` og `data.live-intr` (live glød og lyspakker over Flow), genererte stemmer, HAVEN-appen.

Ikke i skive 1: live data, tale, stemme, romslaget på himmelen (egen tråd: «Lag romslaget rundt hologramrommet»; det kobles inn som et lag når det er klart).

## Skjelett eller bygg

Rommet er en statisk three.js-side (som Rådssalen og Council-filmen). Ingen Swift, ingen kø, ingen image i skive 1. Samtalen bruker Bibliotekarens eksisterende vei (Kallimachos via AIGateway), uten kodeendring. Skive 2 trenger Swift (ny lesbar nøkkel med avtale i CellScaffold), og går gjennom køen da.

## Arbeidspakker (skive 1)

| AP | purposeRef | Hva | Utfører | Test(er) | Leverer (§3) |
|---|---|---|---|---|---|
| AP1 | verktoy | Egen skill `haven-3d-blender`: hodeløs Blender med skript vi har lest, skjermbilde av visning, scene-info, bake av teksturer til nett (glTF/KTX2), formålsmatching for valg av modell og materiale. Ideer fra blender-mcp, ikke koden. Lisensgjennomgang av /Volumes/Backup/3DPrint/Modeller | Claude (Codex leser skillen) | test.verktoy.skills-begge, test.verktoy.modell-lisens | skill i Claude og Codex, lisenstabell |
| AP2 | data | Datafil v2 i form med CellAccessGraphContract pluss tjener/kontainer/tjeneste og absorb/attach, og en hendelsesrekke (koble til, koble fra, flow start/stopp, rate) for avspilling | Claude | test.data.skjema, test.data.avspilling | `data/syntetisk-graf.v2.json`, `data/hendelser.v1.json` |
| AP3 | ankomst, ankomst.dor-i-huset, plattform | Rommet i three.js (`ashen_arena/Hologramrom/`): portal fra huset, plattformen av svart marmor med ornamentet (bakt fra Blender), rekkverk, plass og klikk/Enter for romslagets kikkert ved rekkverket mot nord, lasting av `romslag.mjs` (av med `?slag=0`); dørknapp i husets indeks som ikke endrer noe annet | Claude | test.ankomst.portal, test.gui.load-time, test.ankomst.hus-urort, test.plattform.ikke-julete | kjørende side lokalt |
| AP4 | hologram, hologram.celler, hologram.nervetraader | Organiske celler med pulserende kjerne, dybde (tåke, parallakse, lysfall), klynger per tjener/kontainer/tjeneste, nervetråder med lyspakker, absorb/attach animert: tråden vokser raskt og buktende til abonnenten ved flow-start og trekkes tilbake ved frakobling | Claude | test.hologram.klynger, test.hologram.tilstand-skilles, test.hologram.glod-niva, test.hologram.koblingstyper, test.hologram.pakker-folger-data, test.hologram.vekst-animasjon | kjørende side, film av vekstanimasjon |
| AP5 | hologram.skjult-entitet | Identitetskobling ender i anonymt merke; robotpersoner vises med navn bare med samtykkeflagg (syntetisk til Losen og de andre har sagt ja) | Claude | test.hologram.ingen-uuid, test.hologram.robot-samtykke | søkerapport |
| AP6 | utforske | Snu og zoome, peke på celle eller formål, velge tema med klynge, merkelapper av/på (knapp og tast L, huskes) | Claude | test.utforske.snu, test.utforske.pek, test.utforske.tema, test.utforske.merkelapper | kjørende side |
| AP7 | celleflate, celleflate.bare-tilgang | Flaten for én celle: grensesnitt, kontraktmal, formål, statistikk, flater den brukes i. Fire roller med fasit skrevet før prøven; «ikke tilgang» bare der det er lov å vite at noe finnes | Claude, Codex prøver tilgangsfasiten uavhengig | test.celleflate.felter, test.celleflate.roller | kjørende side, fasit |
| AP8 | kontrollpanel, kontrollpanel.figurer | Bytte mellom cellegraf, Book 23 og andre deler av korpuset; figurer som Bibliotekaren forklarer, med kilde | Claude | test.kontrollpanel.bytt, test.kontrollpanel.figur-med-kilde | kjørende side |
| AP9 | samtale | Skrevet samtale med Bibliotekaren om det som er pekt ut, gjennom eksisterende Kallimachos-vei; svar med kilde | Claude | test.samtale.svar-med-kilde | dialoglogg |
| AP10 | butler | Én Butler-inngang fra rommet og tilbake uten å miste valgt celle (bruk husets egen inngang hvis den finnes) | Claude | test.gui.butler-access | kjørende side |
| AP11 | root | Rotprøven: testparet hos Deploy på egen Mac fra husets inngang forklarer grafen; holdt mot fasit | Testparet hos Deploy; Claude skriver fasit og samler opptak | test.rot.studentoppgave | ACCEPT.md |

Rekkefølge: AP1 og AP2 først (parallelt), så AP3, så AP4–AP10, så utlegging (ditt ja), så AP11.

Ingen polling: animasjonen går på nettleserens bildeoppdatering (`requestAnimationFrame`), og avspillingen leser én fil. Ingen nettkall gjentas med fast takt; test.data.ingen-polling teller kall med rommet åpent i 10 minutter (forventet 0 etter lasting).

## Beslutningspakke (alle ja skive 1 trenger)

1. **G2:** planen over.
2. **Utlegging:** ja til at jeg legger én ny fil og én dørknapp på librarian.haven.nexus over SSH når testene for AP3–AP10 er grønne lokalt (samme metode som Council-filmen: ny fil, verifisert opplasting, atomisk publisering, ingen omstart). Bildene av den kjørende siden sendes deg før utlegging.
3. **Hvem gjør rotprøven:** Sara eller Ronny, eller testparet hos Deploy.

## Iterasjon 5 (G1 og G1-GUI godkjent 2026-12-17 21:29Z)

| AP | Formål | Hva | Utfører | Test | Status |
|---|---|---|---|---|---|
| AP12 | forklaring | `rom/src/forklaring.mjs`: tittel, kort tekst, «Mer», kollaps etter fem visninger eller pek+snu+tema, kikkert nøytral | Claude | test.forklaring.tittel, .kollaps, .kikkert-noytral | grønn lokalt |
| AP13 | celleflate.flater | `data/flater.json` + forhåndsbilder uten pålogging; knapp per flate, «Åpne i ny fane» | Claude | test.celleflate.flater | grønn lokalt |
| AP14 | butler.samme-vindu | Når librarian.haven.nexus står i HAVEN_BUTLER_PANEL_ORIGINS på prod: legg opprinnelsen i `PANEL_GODKJENT` i `samtale.mjs`, mål pålogging i Safari og Chrome med testparet; blokkerer Safari, flytt rommet til en digipomps.org-adresse | Claude + Deploy | test.butler.samme-vindu | venter på Kjetils ja og Deploy |

Utlegging: samme metode som skive 1 (ny mappe, byte-sjekk, atomisk bytte, gammel mappe beholdes på verten).
