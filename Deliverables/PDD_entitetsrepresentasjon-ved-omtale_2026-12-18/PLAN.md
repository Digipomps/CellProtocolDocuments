# PLAN — entitetsrepresentasjon ved omtale (til G2)

Skrevet 2026-12-21 av Claude (studentpakke-tråden). G1 godkjent 2026-12-19, G1-GUI godkjent 2026-12-21. Ingen kode er skrevet.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Godkjenne denne planen (G2), med de fire ja-ene i «Ja jeg trenger» under | Da kan jeg kode, teste og sette på staging uten å spørre igjen |
| Når det passer | Flette CellScaffold PR 594, 598 og 599 til main | Main mangler det prod kjører. Deploys samlede kandidat 4467df56 har det med, men main har det ikke |
| Etter staging | Se selv: nevn noen med @ i en gruppesamtale, åpne posten, slett den | Det er G3. Jeg legger ved bilder side om side med de godkjente |

## Hva skiven er

En student skriver @ i en gruppesamtale og velger en deltaker, eller skriver et navn og velger person, gruppe, organisasjon eller selskap. Da finnes det én post om den entiteten i studentens egne entitetsdata. De andre deltakerne får spørsmålet «Vil du lagre posten hos deg?». Hver student kan åpne «Personer og grupper», rette navn og type, og slette posten.

Ikke med: gjenkjenning av navn i fri tekst, omtale i dokumenter, varsel til den omtalte, sammenslåing av poster, omdømme (spørsmål 5 står åpent), flytting til registeret `entities.<uuid>`.

## Funn etter G1 som planen bygger på

| Funn | Kilde | Følge |
|---|---|---|
| En teststudent kan ikke åpne Entity Studio. Flaten er en demoflate | Målt på staging 6fd91a86 2026-12-20, images/README.md | Posten får egen flate «Personer og grupper», slik de godkjente bildene viser. Entity Studio røres ikke |
| Koden skriver allerede en annens-celle-post til eierens egne entitetsdata: `ConferenceEntityRelationBridge.syncSelfRelationRecord` skriver `relations.records.<id>` med `EntityRelationRecord` gjennom `ConferenceEntityPersistenceBridge.persist`, og EntityAnchor krever eierens levende identitet | Lest i CellScaffold 6fd91a86, `Sources/App/Cells/ConferenceMVP/ConferenceEntityRelationBridge.swift` linje 200–250 | Skiven gjenbruker den veien og den posttypen. FORMAALSSPEC §2 sa `relations.entities.<id>`; det var hvor Entity Studios demo skriver. Rettet i §2 |
| Meldinger har forfatterens konto-UUID (`authorUUID`) | Fanget tilstand fra staging 2026-12-20 | En deltaker som nevnes får kontoens UUID som identitetsreferanse. Et navn som ikke er deltaker får ingen, og matches på navn og type |
| Registeret `entities.<uuid>` med `kind` er besluttet 2026-11-18, men ligger på en uflettet CellProtocol-gren | `CellProtocol` gren `claude/entity-register-20261118` (54bc3ba) | Skiven skriver der main godtar i dag. Posten bærer `kind` og en stabil id, så den kan flyttes til registeret uten tap når det lander. Flyttingen er ikke i denne skiven |
| Ikke målt: at en vanlig studentkonto får skrive og lese tilbake `relations.records.<id>` i prod-oppsettet | – | Første arbeidspakke måler det, før noe annet bygges |

## Arbeidspakker

Én pakke per bladformål. Alle utføres av Claude i denne tråden. Kode i CellScaffold på gren `claude/omtale-entitet-20261221`, fra Deploys samlede kandidat 4467df56 (main + 6fd91a86), eller fra main når PR 594, 598 og 599 er flettet.

| AP | purposeRef | Hva bygges | Test som skal bli grønn |
|---|---|---|---|
| AP0 | avhengighet (§2) | Ingenting. En XCTest der en vanlig kontoidentitet skriver en `EntityRelationRecord` til egen EntityAnchor, leser den tilbake, og en annen identitet får avslag (do/catch, les tilstanden etterpå). Svikter den, er reparasjonen av årsaken neste delmål i denne jobben | test.cells.capability-audit |
| AP1 | …eksplisitt-omtale | I `PersonalChatHubCell`: utkastet får en liste `mentions` som bare endres av handlingene `conversation.mention.choose` og `conversation.mention.setKind`. Meldingen sendes med lista. Ingen kode leser navn ut av teksten | test.omtale.eksplisitt |
| AP2 | …post-hos-hver | Ved sending skrives posten hos avsenderen. Mottakere får `mentionOffers` på meldingen; `conversation.mention.save` skriver hos den som svarer ja, `dismiss` skriver ingenting og huskes så spørsmålet ikke kommer igjen. Skrivingen går gjennom en felles `EntityMentionBridge` (løftet ut av konferansekoden, som fortsetter å virke uendret) | test.omtale.post-hos-hver, test.cell.auth-negative |
| AP3 | …oppdater-ikke-dupliser | Ren flettefunksjon: samme identitetsreferanse, eller samme navn og type når referanse mangler, gir samme post med ny kilde. Å kjøre den to ganger med samme omtale endrer ingenting | test.omtale.ikke-duplikat |
| AP4 | …person-eller-gruppe | `kind` er person eller gruppe; organisasjon og selskap er undertype av gruppe | test.omtale.type |
| AP5 | …eier-ser-og-retter | Ny celle `MentionedEntitiesCell` og konfigurasjon «Personer og grupper», med skjelettet fra `skeleton/entitet-post.cellconfiguration.json`. Rett navn og type, slett. Sletting etterlater et merke med omtalens id, så gamle meldinger ikke lager posten på nytt; en ny omtale gjør det | test.omtale.eier-retter, test.cell.contract-fixtures, test.cell.stub-scan |
| AP6 | …ingen-oppvaakning-uten-hendelse | Ingenting eget. En test teller skrivinger til EntityAnchor når ingen nevnes (forventet 0), og diffen sjekkes mot polling-mønstrene | test.omtale.ingen-polling |
| AP7 | pkg.std.gui-surface, pkg.std.everything-works | Test som krever at Swift-fabrikkene gir de samme elementene som de godkjente skjelettene. Steg 14 i nettleserprøven skrives om til å nevne med @ og lese posten i «Personer og grupper», for tre studenter. Butler-knappen står på den nye flaten. Dokumentasjon i samme endring | test.gui.parity, test.gui.load-time, test.skeleton.*, test.build, test.regression, test.docs-updated |

Rekkefølge: AP0, så AP3 og AP4 (ren logikk), AP1, AP2, AP5, AP6, AP7.

## Bygg, test og utsetting

- Kompilering og tester på byggeserveren haven-bygg (`HAVEN-Deploy/_handoff/STUDENTPAKKE-20261217/natt/bygg-paa-haven-bygg.sh`), først `--filter` for de nye testene, så hele mengden. Ingenting bygges på Mac-ens interndisk eller på verten.
- Full gate med image på haven-bygg (`admin-scaffold-image.yml` via workflow_dispatch). Ingen GitHub-minutter.
- Kandidaten skal inneholde det som står på staging og i prod da (`git merge-base --is-ancestor`). START og FRIGITT i `_losen-queue/KOORDINERING.md`.
- Staging: release-skriptene som for 2026.12.20-1. Så nettleserprøven med tre teststudenter, 14 av 14.

## Aksept gjennom studentens vanlige inngang (kapittel 35)

Aktør: tre teststudenter (stud.a, stud.b, stud.c), innlogget i nettleser. Starttilstand: ingen poster. Inngang: Samtaler, en gruppesamtale med alle tre.
1. B skriver @, velger Stud A, skriver @Sintef, velger Organisasjon, sender. B ser to linjer «Lagret hos deg».
2. A ser spørsmålet om Sintef, svarer ja. C svarer nei.
3. B og A finner Sintef i «Personer og grupper». C gjør det ikke.
4. B nevner Sintef igjen. B har fortsatt én post, med to kilder.
5. B retter navnet, laster siden på nytt, ser det nye navnet. B sletter posten, laster på nytt, posten er borte og kommer ikke tilbake.
6. A sin post står urørt etter Bs sletting.
Kvittering: SHA fra `/health/build`, rapport `HAVEN-Deploy/_handoff/STUDENTPAKKE-20261217/natt/aksept/STUDENTPROEVE-<sha>.md`, skjermbilder ved siden av de godkjente.

## Ja jeg trenger (alle sammen, ved G2)

1. **Push og PR:** gren i CellScaffold og PR mot main. PR-en starter ingen GitHub-runnere utover det repoet alt gjør på haven-bygg.
2. **Staging:** sette kandidaten på staging når full gate og de nye testene er grønne.
3. **Hvem ser:** den innloggede prøven på staging kjøres av de tre teststudentene i nettleserprøven. Du ser selv etterpå (G3).
4. **Prod på vilkår:** «Prod når nettleserprøven er 14 av 14 grønn på staging for den SHA-en som settes ut.» Skriver du ikke den setningen, spør jeg når staging er grønn.

## Stoppregler

- Svikter AP0, bygges ingenting annet før årsaken er rettet eller du har fått funnet.
- En eksisterende, innsjekket test som må endres: jeg spør deg først.
- Rød gate eller rød nettleserprøve stopper utsettingen. Jeg kjører ikke samme prøve om igjen for å få grønt uten å ha funnet årsaken.
- En annens claim på verten stopper utsettingen til den er avklart i KOORDINERING.

## Egenkontroll mot rotformålet

Lest: Book 23 og formålstreet på CellProtocolDocuments `origin/main` 13d233b0. Kildehull: uendret fra FORMAALSSPEC §0.
- Hvem kan hva: studenten nevner, ser posten, retter den og sletter den, alt i nettleseren uten hjelp. Ingen andre leser posten, heller ikke den omtalte eller en administrator.
- Beslutning det endret: posten får egen flate fordi studenter ikke kommer inn i Entity Studio. En kontroll som bare en utvikler kan åpne, er ikke eierens kontroll.
- Agentens grense: skriving skjer med eierens levende identitet mot eierens egen EntityAnchor. Den som nevner kan ikke skrive hos de andre; de svarer selv.
- Prøven som kan vise at jeg tar feil: AP0 (kan en vanlig konto skrive og lese tilbake), den negative testen (annen identitet får avslag), og steg 5–6 i aksepten (sletting varer, og rører ikke andres post).
- Ikke prøvd: alt. Dette er en plan.

## Dataflyt

Se dataflow.md. Kontrakt og fixtures i contract/.
