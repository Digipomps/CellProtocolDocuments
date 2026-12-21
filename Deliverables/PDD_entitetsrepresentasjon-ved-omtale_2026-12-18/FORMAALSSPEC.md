# Formålsspesifikasjon — entitetsrepresentasjon ved omtale

Oppgavemappe: `PDD_entitetsrepresentasjon-ved-omtale_2026-12-18` · Opprettet 2026-12-18 · Iterasjon 0 (ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 18.12.2026 12:36Z, i prosjektchatten:

> Som en ekstra test skal du verifisere at når det nevnes en person eller gruppe - organisasjoner eller selskaper er grupper - så oppdateres eller oppresttes EntityRepresentation i de forskjellige brukernes entity data. Vi skal veldig straks starte å teste omdømme tillitsrammeverk - der hvor vi lagrer hvorvidt en påstand om å kunne oppfylle et formål stemmer eller ikke.

Funn først: det han ber meg verifisere, finnes ikke i koden. Prøven er skrevet og er rød (steg 14 i `HAVEN-Deploy/_handoff/STUDENTPAKKE-20261217/natt/aksept/studentproeve.cjs`). Denne spesifikasjonen foreslår den minste skiven som gjør den grønn.

Lest av Claude (studentpakke-tråden) 18.12.2026. CellScaffold `7b0b0915a` (det som kjører på staging), CellProtocol `origin/main`, CellProtocolDocuments `origin/main` `34de7879`.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Når en person eller gruppe nevnes, opprettes eller oppdateres en EntityRepresentation | contradicted: ingen kode gjør dette. Søk etter «mention/omtale» i `Sources/App` gir bare ruting av prompter og varsler, ingen skriving til entitetsdata | CellScaffold `Sources/App/Cells/PersonalCopilot/PersonalCopilotCloudStore.swift` (linje 15165, 15199, 16803), `Sources/App/Cells/ConferenceMVP/Notifications/NotificationPolicyCell.swift` |
| Typen EntityRepresentation finnes | retrieved: `public class EntityRepresentation: PerspectiveNodeImpl` med `name`, `types`, `identities`, `agreementRefs`, `projectionSource` og `fulfilled` | CellProtocol `Sources/CellBase/PurposeAndInterest/EntityRepresentation.swift` linje 61 |
| Det finnes et sted i brukerens entitetsdata for andre entiteter | retrieved: `relations.entities.<entityID>` (privat, eier), med `identityRefs`, `relationRefs`, `contactEndpointRefs`. EntityStudio skriver dit i dag, men bare for faste demoposter | CellScaffold `Sources/App/Support/EntityAnchorDataV1Contract.swift` linje 473–477, `Sources/App/Cells/EntityStudio/EntityStudioCell.swift` linje 1132–1138 |
| Organisasjoner og selskaper er grupper | recalled fra Kjetils ord her. Book 37 §7 har «Organisasjon: vurderes som egen rot» som ikke avgjort. Signert medlemsbevis i gruppe ligger i åpen PR 63 | CellProtocolDocuments `Book/37_EntityData.md` §7 |
| Målformen (v2) for EntityRepresentation er besluttet | retrieved: besluttet 16.09.2026, ikke implementert. `relations.people[]` skal vike for `relations.records` / `entityRepresentation` | `Book/37_EntityData.md` §7 |
| Sikker gjenkjenning av at to navn er samme entitet finnes | contradicted: står som ikke avgjort i Book 37 §7 («Hvordan avgjøres det sikkert og utvetydig at to identiteter representerer samme entitet?») | `Book/37_EntityData.md` §7 |
| Omdømme: lagre om en påstand om å oppfylle et formål stemmer | retrieved delvis: `EntityRepresentation.fulfilled` finnes som felt; Book 37 §7 sier status og tillit måles i om relasjonens uttalte formål er oppfylt (vektet). Ingen kode skriver det ved omtale. Leveranseomdømme (jobber som løfter) er egen PDD | `EntityRepresentation.swift` linje 63, `Book/37_EntityData.md` §7 |

Ikke lest: `Sources/App/Cells/EntityGraph`, `EntityPresence`, `ContactEndpoint`, CellProtocol-grenen `entities.<uuid>`+kind (besluttet 18.11, umerget), og de åpne PR-ene 46, 63 og 64 i CellProtocolDocuments. De må leses før G2.

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://entitetsrepresentasjon-ved-omtale.root | Den som nevnes, blir en entitet jeg kan se og rette | purpose://self-determination.data.manner | service | data | Når en bruker nevner en person eller gruppe i en samtale eller et dokument, finnes det etterpå én post om den entiteten i brukerens egne entitetsdata, og brukeren kan se, rette og slette den. | Nettleserprøve steg 14 grønn på staging for tre studenter | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.eksplisitt-omtale | En omtale er noe brukeren selv peker ut | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | En omtale oppstår når brukeren velger en deltaker eller skriver et navn i et omtalefelt (@), ikke når et program gjetter navn i fri tekst. | Enhetstest: fri tekst med et navn uten @ gir ingen post; @-valg gir én | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.post-hos-hver | Hver bruker får sin egen post | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | Posten skrives i entitetsdataene til den som nevner. Andre deltakere får sin egen post først når de selv ser omtalen og sier ja, og ingen kan skrive i en annens entitetsdata. | Nettleserprøve: A nevner X, A har posten, B har den ikke før B har svart ja; negativ test: A kan ikke skrive til Bs `relations.entities` | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.oppdater-ikke-dupliser | Samme entitet gir samme post | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | Nevnes en entitet som alt har en post (samme identitetsreferanse, eller samme navn og type når identitet mangler), oppdateres posten med ny kilde og tid; det lages ikke en ny. | Enhetstest: to omtaler av samme deltaker gir én post med to kilder | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.person-eller-gruppe | Posten sier person eller gruppe | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | Posten har type person eller gruppe. Organisasjoner og selskaper lagres som gruppe med undertype. | Enhetstest per type; nettleserprøve nevner én person og én gruppe | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.eier-ser-og-retter | Eieren ser hvor posten kom fra og kan fjerne den (gjenbruker purpose://self-determination.data.exercisability.entity-studio) | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | Posten viser hvor og når entiteten ble nevnt, og eieren kan rette navn og type eller slette posten i Entity Studio. En slettet post kommer ikke tilbake av gamle omtaler. | Nettleserprøve: slett posten, last på nytt, posten er borte; ny omtale etterpå gir ny post | candidate |
| purpose://entitetsrepresentasjon-ved-omtale.ingen-oppvaakning-uten-hendelse | 0 oppvåkninger uten hendelse | purpose://entitetsrepresentasjon-ved-omtale.root | service | data | Posten skrives som følge av omtalehendelsen. Ingen løkke eller tidtaker ser etter nye omtaler. | Test som teller skrivinger når ingenting nevnes (forventet 0), og diff-sjekk for polling | candidate |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate (statusen står i kolonnen, aldri i navnet; Book/haven_purpose_notation_v1.json) og navngis her, aldri av en modell.
Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke gjenkjenning av navn i fri tekst med språkmodell eller navneliste. Det er kobling og profilering etter `purpose://self-determination.data.manner` og krever eget ja.
- Ikke skriving i den omtaltes entitetsdata, og ikke varsel til den omtalte.
- Ikke sammenslåing av to poster som kan være samme entitet (ikke avgjort i Book 37 §7).
- Ikke følsomme merkelapper på posten (ikke avgjort i Book 37 §7).
- Ikke omdømme. Posten er stedet en vurdering «påstanden om å oppfylle formålet stemte / stemte ikke» senere kan henge på, men lagring og vekting av slike vurderinger er egen skive. Se spørsmål 5.
- Ikke flytting til registeret `entities.<uuid>` (besluttet 2026-11-18, uflettet). Rettet 2026-12-21: skiven skriver `relations.records.<id>` med `EntityRelationRecord`, slik konferansekoden alt gjør til eierens EntityAnchor; `relations.entities.<id>` var bare hvor Entity Studios demo skriver.

Kapabiliteter og avhengigheter oppgaven bygger på:
| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Eierens entitetsdata kan skrives med eierbevis | CellScaffold `Sources/App/Cells/EntityStudio/EntityStudioCell.swift` (`EntityBatchPersistMutation` til `relations.entities.<id>`) | Skriver i dag bare faste demoposter. Ikke målt at en ny post fra en annen celle kan skrives og leses tilbake for en studentkonto | ja, måles før G2 |
| Gruppesamtale med flere deltakere og levende meldinger | staging `7b0b0915a`, nettleserprøve steg 2–3 grønn 18.12 | Samtalen har ikke omtalefelt (@) i dag | ja |
| Dokument med inviterte deltakere | staging `7b0b0915a`, steg 4–9 grønn 18.12 | Editoren har ikke omtale i dag | nei, dokument kan komme i neste skive |
| Entity Studio viser `relations.entities` | `EntityStudioCell.swift` | Målt 2026-12-20 på staging 6fd91a86: en teststudent kan IKKE åpne Entity Studio («kildecellene entityStudio er ikke tilgjengelige i dette miljøet for identiteten din»). Flaten er en demoflate. Spørsmål til Kjetil i images/README.md | ja |
| Deltakerens identitetsreferanse er kjent i samtalen | ikke lest | Ukjent om samtalen gir en stabil referanse som kan stå i `identityRefs` | ja, leses før G2 |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Omtalefelt i gruppesamtalen: skriv @, velg en deltaker eller skriv navnet på en gruppe | bilde, så kjørende flate | staging, gruppesamtale | images/omtale-velg-web-v1.png, images/omtale-ny-web-v1.png, images/omtale-sendt-web-v1.png (og `-app-`) | ja, 2026-12-21 |
| Spørsmål til den som ser en omtale: «Lagre <navn> hos deg?» | bilde, så kjørende flate | staging, gruppesamtale | images/lagre-web-v1.png (og `-app-`) | ja, 2026-12-21 |
| Posten i «Personer og grupper» med navn, type, hvor og når nevnt, og knappene rett og slett | bilde, så kjørende flate | staging, «Personer og grupper» | images/entitet-post-web-v1.png, images/entitet-tom-web-v1.png (og `-app-`). Vist som egen flate «Personer og grupper», se images/README.md | ja, 2026-12-21 |
| Steg 14 i nettleserprøven grønt for tre simulerte studenter | testutdata | `HAVEN-Deploy/_handoff/STUDENTPAKKE-20261217/natt/aksept/STUDENTPROEVE-<sha>.md` | – | nei |

Håndgrep for brukeren: nevne en deltaker = to (skriv @, velg); nevne en som ikke er deltaker = tre (skriv @navn, velg type, send). Lagre hos en annen deltaker = ett (ja) eller null, etter svaret på spørsmål 2. Rette eller slette = to (åpne posten, trykk).

## 4. Tilknyttede formålspakker og lærdommer (auto fra purpose_dev.py lookup)

## Formålspakker som festes
- **pkg.std.everything-works** — Alt skal virke (standard kvalitetsport)
    - purpose://quality.build-and-regression: Alle berørte mål bygger og eksisterende tester passerer uten at tester er fjernet eller svekket.
        - test test.build [command]: Bygg alle berørte mål. → TESTRESULT.md#build
        - test test.regression [command]: Kjør hele eksisterende testmengde. → TESTRESULT.md#regression
    - purpose://quality.docs-in-same-change: Alle dokumenter som beskriver endret oppførsel er oppdatert og datert 'Last verified against code'.
        - test test.docs-updated [inspection]: Hver endret kontrakt/atferd har tilsvarende doc-diff. → ACCEPT.md#docs
    - purpose://quality.work-is-visible: Oppgavemappen har oppdatert STATUS.md med gate-tilstand, og et eventuelt planbytte er datert og begrunnet.
        - test test.status-current [inspection]: STATUS.md speiler faktisk tilstand. → ACCEPT.md#status
    - artefakt FORMAALSSPEC.md (port G1): Godkjent formålsspesifikasjon.
    - artefakt PLAN.md (port G2): Arbeidspakker 1:1 mot bladformål.
    - artefakt TESTRESULT.md (port G3): Utdata fra alle avledede tester.
    - artefakt ACCEPT.md (port G3): Forventning mot faktisk, per leveranse.
    - artefakt STATUS.md (port G3): Gate-tilstand og planbytter.
- **pkg.std.gui-surface** — GUI-flate (bilde før kode)
    - purpose://gui.expectation-agreed-before-build: Et rendret bilde per flate/tilstand er godkjent av Kjetil og lagret som referanse i oppgavemappen.
        - test test.gui.reference-image-exists [artifact]: Godkjent referansebilde finnes for hver flate og hver viktig tilstand (tom, fylt, feil). → images/
    - purpose://gui.parity-with-approved-image: Screenshot av faktisk flate ligger side om side med referansebildet i ACCEPT.md, og alle avvik er enten rettet eller godkjent av Kjetil med begrunnelse.
        - test test.gui.parity [inspection]: Side-om-side referanse/faktisk per flate. → ACCEPT.md#parity
    - purpose://gui.surface-loads-in-time: Flaten er synlig innen terskelen angitt i FORMAALSSPEC.md (standard 5 s) på det avtalte miljøet.
        - test test.gui.load-time [measurement]: Lastetid ≤ terskel, tre forsøk. → TESTRESULT.md#load-time
    - purpose://gui.ways-in-are-reachable: SkeletonReachabilityAudit rapporterer ingen elementer som aldri kan sees, og handlingene FORMAALSSPEC §3 navngir finnes i reachableActionKeypaths.
        - test test.skeleton.no-unreachable-elements [command]: Ingen flate har elementer som aldri kan sees; funn navngir handlingene som gaar tapt. → TESTRESULT.md#reachability
        - test test.skeleton.purpose-actions-reachable [inspection]: Hver handling forventningskontrakten (§3) navngir finnes i flatens reachableActionKeypaths. → ACCEPT.md#ways-in
    - artefakt images/ (port G1-GUI): Godkjente referansebilder, ett per flate og tilstand.
    - artefakt skeleton/ (port G1-GUI): CellConfiguration/skeleton-JSON som bildet er rendret fra. Er bildet en mockup i stedet for Porthole-preview, kreves i stedet en renderingserklæring i images/README.md som lister hva skjelettet ikke kan rendre.
- **pkg.std.cell-contract** — Cellekontrakt
    - purpose://cell.contract-explicit: Book/<celle>_contract_v<n>.json finnes, og en validator kjører grønt på alle fixtures.
        - test test.cell.contract-fixtures [command]: Kjør kontraktvalidator mot positive/negative fixtures. → TESTRESULT.md#contract
    - purpose://cell.authorization-honours-keypath: Negative tester viser at feil requester, feil keypath og purpose://prompt.unknown alle avvises.
        - test test.cell.auth-negative [command]: Feil requester / feil keypath / ukjent formål avvises. → TESTRESULT.md#auth
    - purpose://cell.no-empty-stubs: Ingen endepunkt i kontrakten er implementert som no-op uten status 'not-implemented'.
        - test test.cell.stub-scan [inspection]: Liste alle no-op-handlere og avstem mot Gap_Analysis.md. → ACCEPT.md#stubs
    - artefakt contract/ (port G2): Kontrakt-JSON + fixtures (kan være lenke til Book/).
- **pkg.std.cell-combination** — Cellekombinasjon og dataflyt
    - purpose://cells.dataflow-declared: dataflow.md (eller .graffle/.json) finnes med alle kanter navngitt med endepunkt/event.
        - test test.cells.dataflow-matches-contracts [inspection]: Hver kant i dataflow finnes i en kontrakt. → PLAN.md#dataflow
    - purpose://cells.capabilities-declared-with-boundary: FORMAALSSPEC.md §2 lister hver antatt kapabilitet med kildefil og hva den ikke dekker.
        - test test.cells.capability-audit [inspection]: Alle kapabilitetspåstander har audit-status retrieved. → FORMAALSSPEC.md#audit
    - artefakt dataflow.md (port G2): Diagram + kant-tabell.

## Lærdommer du må lese før dekomponering
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.explore-requiredkeys-match-codable** (2026-10-12, major): Schema-gyldig konfigurasjon kunne mangle felt som Codable krever.
    - forebygging: Sammenlign requiredKeys med avvisning ved fjerning av hvert required felt; ta med nested visibility/privacy og recursive kind/all/any.
- **lesson.context-startup-independent-task-cycle** (2026-10-12, major): TaskLocal vernet samme kallkjede, men kildekontroll fant mulig motsatt gate-rekkefølge for to oppstarts-Tasks.
    - forebygging: Serialiser uavhengige røtter før lokale gates og bevar nested scope; test to samtidige røtter i en allerede syklisk fixture.
- **lesson.shared-cellresolver-fixture-unique-names** (2026-10-12, minor): Integrasjon kunne treffe en tidligere emitter selv om nytt registerkall ikke kastet.
    - forebygging: Bruk unike registreringsnavn i sharedInstance-fixtures, og mål actual loadCell/flow mot den nye cellen.
- **lesson.denied-is-thrown-not-returned** (2026-11-17, minor): Negativ test ventet `{"error": "not_authorized"}` fra cellen når en fremmed identitet skrev; testen falt med «caught error: denied(...)» fra GeneralCell.
    - forebygging: Negative tilgangstester bruker do/catch, godtar både kastet `denied` og svarobjekt, og leser tilstanden etterpå for å vise at ingenting endret seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://access.audit.privacy [active] — Access, audit and privacy
- purpose://access.audit.privacy.database-key-custody [candidate] — Eierstyrt kryptering og nøkkellagring for celledata
- purpose://ai-agent-workspace.enkel [candidate] — Få hjelp av en språkmodell med egen nøkkel
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://contact.communication [draft] — Contact and communication
- purpose://contact.invite-to-thread [retired] — Få en person inn i en samtale eller et prosjekt
- purpose://copilot.chat [candidate] — Si til Co-Piloten hva du vil få gjort
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://event.group-chat.vote [retired] — stemme/velge i gruppe
- purpose://event.participation [draft] — Event participation
- purpose://event.privacy-preserving-networking [draft] — Privacy-preserving event networking
- purpose://event.session-discussion.chat [candidate] — Snakke om en sesjon med andre deltakere
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://governance [active] — Governance
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://human-agency [draft] — Human agency and understanding
- purpose://knowledge.learn-with-ai-group [candidate] — Lær HAVEN sammen med flere KI-lærere
- purpose://questionnaire.access.audit [active] — Questionnaire access audit
- purpose://questionnaire.campaign.complete [active] — Complete questionnaire campaign
- purpose://questionnaire.delivery.consent [active] — Questionnaire delivery and consent
- purpose://questionnaire.respondent.form [active] — Respondent questionnaire form
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://self-determination.data.entity-anchor [candidate] — Entitetens data endres bare med eierbevis og etterlater spor
- purpose://self-determination.data.exercisability.entity-studio [candidate] — Eieren ser og retter sine egne entitetsdata
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.manner [candidate] — Manner of processing and derived data
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://self-determination.data.verifiability.genesis-seal [candidate] — Første kjøring forsegler entiteten til den som startet den
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.build | purpose://quality.build-and-regression | Prosjektets byggkommando (xcodebuild / swift build / pytest) — angis i PLAN.md. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Prosjektets testkommando; sammenlign antall tester før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Les diff; kryss av i ACCEPT.md. | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot FORMAALSSPEC.md §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Screenshot fra Porthole/Binding i samme viewport som referansen; lim inn i ACCEPT.md. | ACCEPT.md#parity | venter |
| test.gui.load-time | purpose://gui.surface-loads-in-time | Stoppeklokke/logg-tidsstempel; noter alle tre tider. | TESTRESULT.md#load-time | venter |
| test.skeleton.no-unreachable-elements | purpose://gui.ways-in-are-reachable | xcodebuild -only-testing:BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | purpose://gui.ways-in-are-reachable | Sammenlign §3-radene mot SkeletonReachabilityAudit.reachableActionKeypaths(skeleton). | ACCEPT.md#ways-in | venter |
| test.cell.contract-fixtures | purpose://cell.contract-explicit | python3 checks/validate_contract.py | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | purpose://cell.authorization-honours-keypath | Tre enhetstester navngitt etter tilfellet. | TESTRESULT.md#auth | venter |
| test.cell.stub-scan | purpose://cell.no-empty-stubs | Søk i berørte filer; skriv listen i ACCEPT.md. | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | purpose://cells.dataflow-declared | Tabell kant→kontrakt i PLAN.md. | PLAN.md#dataflow | venter |
| test.cells.capability-audit | purpose://cells.capabilities-declared-with-boundary | Tabell i FORMAALSSPEC.md §0. | FORMAALSSPEC.md#audit | venter |
| test.omtale.eksplisitt | purpose://entitetsrepresentasjon-ved-omtale.eksplisitt-omtale | Enhetstest: @-valg gir én post; samme navn i fri tekst gir ingen. | TESTRESULT.md#omtale | venter |
| test.omtale.post-hos-hver | purpose://entitetsrepresentasjon-ved-omtale.post-hos-hver | Nettleser, tre studenter: A nevner, A har posten; B og C etter regelen fra spørsmål 2. Negativ: A skriver til Bs entitetsdata og avvises (do/catch, les tilstanden etterpå). | TESTRESULT.md#hver | venter |
| test.omtale.ikke-duplikat | purpose://entitetsrepresentasjon-ved-omtale.oppdater-ikke-dupliser | Enhetstest: to omtaler av samme deltaker gir én post med to kilder. Sammenlign som sortert JSON. | TESTRESULT.md#duplikat | venter |
| test.omtale.type | purpose://entitetsrepresentasjon-ved-omtale.person-eller-gruppe | Enhetstest per type; nettleser nevner én person og én gruppe. | TESTRESULT.md#type | venter |
| test.omtale.eier-retter | purpose://entitetsrepresentasjon-ved-omtale.eier-ser-og-retter | Nettleser: rett navn, slett, last på nytt; gammel omtale gjenoppretter ikke posten. | TESTRESULT.md#eier | venter |
| test.omtale.ingen-polling | purpose://entitetsrepresentasjon-ved-omtale.ingen-oppvaakning-uten-hendelse | Teller skrivinger uten omtale (0), og `git diff` mot polling-mønstrene. | TESTRESULT.md#polling | venter |

## 6. Åpne spørsmål til Kjetil

1. **Hva er en omtale?** Forslag: bare det brukeren selv peker ut med @ (velger en deltaker eller skriver et navn i omtalefeltet). Alternativ: navn som et program kjenner igjen i fri tekst. Det gir flere poster uten håndgrep, men er kobling av persondata som brukeren ikke har bedt om, og krever en regel for feiltreff.
2. **Hos hvem lagres posten?** Du skrev «i de forskjellige brukernes entity data». Forslag: hos den som nevner med en gang, og hos hver annen deltaker når de har sett omtalen og sagt ja. Alternativ: hos alle deltakere straks, uten spørsmål. Book 23 (`manner.preview-before-processing`) sier at lagring i entitetsdata er et eget valg før det skjer, så alternativet bryter den slik den står.
3. **Skal den omtalte få vite det?** Forslag: nei i denne skiven. Posten er min egen notis om en annen, slik Book 37 beskriver EntityRepresentation.
4. **Hva gjør en gruppe til en gruppe?** Forslag: brukeren velger person eller gruppe når navnet ikke er en kjent deltaker; organisasjon og selskap er undertyper av gruppe. Ingen medlemsliste i denne skiven.
5. **Omdømme:** skal neste skive være «etter en avtale eller oppgave svarer jeg om den andre oppfylte formålet, og svaret lagres på posten»? Da trenger jeg din avgjørelse om hvem som får se en slik vurdering, før jeg skriver den spesifikasjonen.

## 6b. Egenkontroll mot rotformålet

Book 23 og formålstreet lest fra CellProtocolDocuments `origin/main` `34de7879`. Kildehull: se «Ikke lest» i §0.

- Hvem skal kunne gjøre hva: brukeren skal kunne nevne noen og etterpå finne, rette og slette det HAVEN har lagret om den entiteten hos seg. Ingen andre, heller ikke den omtalte eller en administrator, leser posten.
- Beslutningen dette endret: jeg foreslår eksplisitt omtale og ja per mottaker, ikke automatisk gjenkjenning hos alle, selv om det siste ligger nærmest ordlyden. Likeverd betyr her at den som omtales ikke blir profilert av et program hos mange brukere uten at noen har valgt det.
- Det som kan vise at jeg tar feil: hvis Kjetil mener «oppdateres eller opprettes» som automatikk, er forslaget for forsiktig, og spørsmål 1 og 2 avgjør det. Hvis en student ikke kan åpne Entity Studio og slette posten, er kontrollen ikke reell; det måles før G2.
- Agentens grense: skrivingen skjer med eierens bevis mot eierens egen `relations.entities`. Negativ test viser avslag for en annen bruker.
- Ikke prøvd: alt. Dette er en spesifikasjon; ingen kode er skrevet.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-18 | Opprettet | Losen |
| 1 | 2026-12-19 | G1 godkjent av Kjetil uten endringer. Forslagene i §6 spørsmål 1–4 gjelder; spørsmål 5 er åpent. | Kjetil |
| 3 | 2026-12-21 | G1-GUI godkjent av Kjetil. PLAN.md, dataflow.md og contract/ skrevet. §2 rettet: posten skrives til `relations.records.<id>`, og flaten er «Personer og grupper». | Claude (studentpakke-tråden) |
| 2 | 2026-12-20 | G1-GUI-bilder v1 (seks tilstander, web og mobil). Funn: studenter kan ikke åpne Entity Studio; posten er vist som egen flate og valget er lagt til Kjetil. Å nevne en som ikke er deltaker tar tre håndgrep, ikke to. | Claude (studentpakke-tråden) |
| 1 | 2026-12-18 | Brief-audit mot CellScaffold 7b0b0915a, formålstre med seks blader, avgrensning, forventningskontrakt, fem spørsmål | Claude (studentpakke-tråden) |
