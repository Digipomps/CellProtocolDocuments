# Formålsspesifikasjon — Palazzo: innlegg fra huset etter et arrangement

Oppgavemappe: `PDD_palazzo-innlegg-etter-arrangement_2026-12-11` · Opprettet 2026-12-11 · Iterasjon 2 (§6 besvart 2026-12-11; G1-ordet ikke gitt ennå)
Utfører: Claude (prosjekttråd «PalazzoComunaleScaffold», Opus 5.5). Bestiller: Kjetil.

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 2026-12-11 12:46Z, dagen etter første Torsdagsklubb på Palazzo (personnavn er tatt ut av dette dokumentet, se personvernregelen i rot-CLAUDE.md; de står bare i fangstfila):

> Vi kan ha behov for å poste innhold etter et arrangement som torsdagsklubben. Der kan huset skrive hva som ble servert av mat og drikke og en oppsummering av det faglige innholdet. Det kan også været bra verktøy med opptak og transkripsjon - som for eksempel i går mellom [vert fra Palazzo] og [gjest, vinskribent].

Lesning: to ting. (1) Huset poster et innlegg til deltakerne etter arrangementet: servert mat og drikke, og en faglig oppsummering. (2) Opptak og transkripsjon som verktøy for å lage den faglige delen. «Kan ha behov» leses som en idé som skal formes til G1, ikke en bestilling om å bygge nå.

Funn om koden som endrer hva som er nytt (lest denne økten):

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Arrangementet har en egen kanal der alle gjester er, med samtykke til å bli vist | retrieved: HD-0603 (`PersonalChatEvent`, `createChatEvent`, «Slutt å vise meg») er i CS-commit ec6e5f62d, som er forfar til prod-CS dbbd9611 (`git merge-base --is-ancestor`). Ikke prøvd i prod-flaten denne økten | CS gren `claude/arrangementschat-20261209`; `_tilstand/deploy.json` (prod.cs, observert 2026-12-10 03:56Z) |
| Chatten er en celle | **contradicted** for i dag: arrangementschatten ligger i CS-butikken (`PersonalCopilotCloudStore`), ikke i en celle. Samtale som celle (HD-0529) er ikke merget | `PDD_palazzo-arrangementschat_2026-12-08/STATUS.md`; prosjektminne chat-celle HD-0529 |
| Huset kan poste i kanalen i dag | recalled: verten er deltaker og kan skrive en vanlig melding. Et strukturert innlegg (meny, drikke, faglig del) finnes ikke | samme PDD, FORMAALSSPEC/PLAN (ikke lest i sin helhet her) |
| Samtykket møteopptak med transkripsjon finnes | retrieved: `MeetingSessionCell`, `MeetingConsentSession`, `MeetingOnDeviceChunkTranscriber`, `MeetingDelivery` på CellProtocol main (PR #98, 75dd92f, 2026-11-20). Alle i planen må godkjenne, ny deltaker nuller alles ja, transkript leveres kryptert til hver deltaker | `CellProtocol/Sources/CellBase/Cells/Meeting/*.swift`, `PDD_palazzo-binding-og-samtykket-tale_2026-10-12/STATUS.md` |
| Opptakeren kan brukes med en gjest som ikke har HAVEN | **contradicted**: `MeetingPlan.validate()` krever at hver deltaker har HAVEN-identitet med signeringsnøkkel (`signingKeyFingerprint`), 2–64 deltakere | `MeetingConsentSession.swift` linje 18–50 (origin/main 08f3625) |
| Transkripsjonen går på enheten | retrieved: eneste lovlige `processingRoute` er `apple-speech-on-device`, `locale` nb-NO som standard; rå lyd lever høyst 24 t | samme fil |
| Norsk tale på enheten er god nok til en faglig oppsummering | unavailable: målt bare med syntetisk tale (79 tester grønne 13.10). Ingen måling på ekte samtale i et rom med bakgrunnsstøy | `PDD_palazzo-binding-og-samtykket-tale_2026-10-12/STATUS.md`; STT-målingene i `PDD_palazzo-highend-mangler_2026-10-09/evidence/stt-benchmark/` gjelder andre motorer |
| Opptakeren er i HAVEN-appen Kjetil og verten har | recalled/ikke sjekket: installert på Kjetils iPhone, iPad og Mac 18.11 fra Binding-gren `claude/meeting-nearby-20261117`. Om den er på Binding main eller hos verten, er ikke sjekket | samme STATUS.md |
| Samtalen i går ble tatt opp | **contradicted**: Kjetil 13:03Z «den ble ikke tatt opp» | §6 svar 3 |
| Palazzo har en meny/vinliste huset kan velge rettene fra | recalled: concierge-korpuset har menydata (`PalazzoConciergeCorpusCell`). Om dagens meny for et arrangement finnes som data, er ikke lest | PalazzoScaffold origin/main 7ddebdb |
| Gjesten har et eget sted for refleksjon etter besøket | retrieved: `PalazzoPostVisit` (tre spørsmål, signert i gjestens entitet, b15e275 04.12). Det er gjestens tekst til huset, ikke husets tekst til gjestene | `PalazzoScaffold/Sources/App/Models/PalazzoPostVisit.swift` |
| Tale til tekst skal være troverdig og etterprøvbart konfidensiell, helst på enheten | retrieved: Kjetils ord 09.10, pc.stt i highend-PDD-en (G1 godkjent 10.10) | `PDD_palazzo-highend-mangler_2026-10-09/FORMAALSSPEC.md` linje 16, 58–65 |

Konklusjon av auditen: det nye er innlegget som egen ting (ikke en chatmelding som drukner), samtykke for den som omtales, og at en gjest uten HAVEN kan si ja til opptak. Opptak, samtykke mellom HAVEN-brukere og transkripsjon på enheten finnes og skal gjenbrukes, ikke bygges på nytt.

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://palazzo-innlegg-etter-arrangement.root | Deltakerne får husets innlegg om kvelden etter et arrangement | purpose://event.organize | domain | palazzo | Hver gjest som er med i arrangementskanalen ser, innen et døgn etter arrangementet, et innlegg fra huset med det som ble servert og en faglig oppsummering; ingen omtales eller siteres uten å ha sagt ja | ACCEPT.md: innlogget prøve med syntetisk testpar (vert + gjest) på staging | candidate |
| purpose://palazzo-innlegg-etter-arrangement.innlegg | Huset skriver og publiserer innlegget | purpose://palazzo-innlegg-etter-arrangement.root | domain | palazzo | Verten lager et utkast knyttet til arrangementet, fyller servert og faglig del, og publiserer selv; ingenting går ut uten vertens trykk | test.innlegg.utkast-til-publisert | candidate |
| purpose://palazzo-innlegg-etter-arrangement.innlegg.servert | Hva som ble servert | purpose://palazzo-innlegg-etter-arrangement.innlegg | domain | palazzo | Innlegget har en liste med retter og drikke (navn, valgfri kort tekst, valgfri produsent/årgang for vin); rader kan hentes fra husets meny der den finnes som data, ellers skrives de inn | test.innlegg.servert-rader | candidate |
| purpose://palazzo-innlegg-etter-arrangement.innlegg.faglig | Faglig oppsummering | purpose://palazzo-innlegg-etter-arrangement.innlegg | domain | palazzo | Innlegget har en faglig del i fritekst med valgfrie avsnitt; teksten er husets, også når den bygger på et transkript | test.innlegg.faglig-tekst | candidate |
| purpose://palazzo-innlegg-etter-arrangement.innlegg.celle | Innlegget er en celle, kanalen viser den | purpose://palazzo-innlegg-etter-arrangement.innlegg | domain | palazzo | Ett innlegg = én celle eid av huset, med get for innholdet og Flow ved endring; kanalen viser et kort som åpner den. Ingen polling | test.innlegg.celle-flow | candidate |
| purpose://palazzo-innlegg-etter-arrangement.innlegg.naar-gjesten | Innlegget når gjesten der gjesten er | purpose://palazzo-innlegg-etter-arrangement.innlegg | domain | palazzo | Gjester i arrangementskanalen ser kortet øverst i kanalen (festet), ikke bare som en melding i strømmen; den som har trykket «Slutt å vise meg» eller sa nei, får det ikke | test.innlegg.mottakere | candidate |
| purpose://palazzo-innlegg-etter-arrangement.omtale | Ingen omtales uten å ha sagt ja | purpose://palazzo-innlegg-etter-arrangement.root | domain | palazzo | En navngitt person (foredragsholder, gjest) står i innlegget bare etter at vedkommende har sagt ja til akkurat den teksten; sitater vises for personen før publisering | test.omtale.ja-foer-navn | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak | Opptak og transkripsjon som verktøy for den faglige delen | purpose://palazzo-innlegg-etter-arrangement.root | domain | palazzo | Verten kan ta opp en samtale under arrangementet og få et transkript som grunnlag for den faglige delen, med samme samtykkeregler som møteopptakeren | test.opptak.ende-til-ende | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak.samtykke | Alle som tas opp har sagt ja | purpose://palazzo-innlegg-etter-arrangement.opptak | domain | palazzo | Opptak starter bare når hver som tas opp har sagt ja på egen enhet; ett nei eller en tilbaketrekking stopper det (gjenbruk av `MeetingConsentSession`) | test.opptak.samtykke-gate | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak.gjest-uten-app | En gjest uten HAVEN-appen kan si ja | purpose://palazzo-innlegg-etter-arrangement.opptak | domain | palazzo | En gjest som bare har den personlige invitasjonslenken (web) kan lese planen, si ja eller nei og trekke seg, og ja-et er signert av en identitet gjesten eier | test.opptak.web-samtykke | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak.paa-enheten | Lyden forlater ikke enheten | purpose://palazzo-innlegg-etter-arrangement.opptak | domain | palazzo | Transkripsjon på opptaksenheten (`apple-speech-on-device`); rå lyd slettes innen 24 t; kvitteringen sier motor, tid og sletting | test.opptak.ingen-lyd-ut | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak.taleren-ser | Taleren får transkriptet og kan trekke sine utsagn | purpose://palazzo-innlegg-etter-arrangement.opptak | domain | palazzo | Hver som ble tatt opp får transkriptet levert (`MeetingDelivery`) og kan trekke det; huset bruker ikke trukket tekst | test.opptak.trekk-tilbake | candidate |
| purpose://palazzo-innlegg-etter-arrangement.opptak.kvalitet | Vi vet om norsk på enheten holder i et rom | purpose://palazzo-innlegg-etter-arrangement.opptak | domain | palazzo | Ordfeilrate på et ekte opptak (med samtykke) i Palazzos lokaler, med bakgrunnslyd, er målt og skrevet ned før opptak lanseres for huset | test.opptak.wer-i-rommet | candidate |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate og navngis her, aldri av en modell. Hvert bladformål har en test i §5.

**Skiver (regel C: én skive i flyt per produkt).** Skive 1 = `.innlegg` + `.omtale` (huset skriver selv, ingen opptak). Skive 2 = `.opptak`. Begge starter først når Palazzos skive som kjører nå (arrangementschat/invitasjon/formålstilgang på vei til G3) er på staging eller stoppet med grunn. Neste-liste (ikke i noen skive): språkmodell som lager utkast fra transkriptet; bilder i innlegget; innlegget også til gjester som ikke er i kanalen (e-post).

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke en ny chat eller ny kanal: innlegget vises i arrangementskanalen fra HD-0603.
- Ikke gjestens tilbakemelding til huset (det er `PalazzoPostVisit`).
- Ikke et nytt opptaksverktøy: møteopptakeren i CellProtocol gjenbrukes; nytt er bare at en gjest uten app kan si ja.
- Ikke publisering på nett eller i sosiale medier.
- Ikke automatisk utkast fra en språkmodell i skive 1 eller 2.
- Ingen behandling av gårsdagens samtale før spørsmål 3 er besvart og den omtalte har sagt ja.

| Avhengighet | Kilde | Avgrensning | Verifikator før test |
|---|---|---|---|
| Arrangementskanal med gjester og samtykke (HD-0603) | CS prod dbbd9611 | Kanalen ligger i CS-butikken, ikke i en celle | Stagingprøven `HAVEN-Deploy/_handoff/ARBEIDSBENK/ARRANGEMENTSCHAT-20261208/arrangementstest-staging.cjs` grønn; ikke målt denne økten |
| Kanalen kan vise et festet kort som åpner en celle | ikke lest | Kan kreve endring i CS (Samtaler-skjelettet) | Måles før G2: les Samtaler-skjelettet ved prod-SHA |
| Møteopptaker (samtykke, transkripsjon på enheten, levering) | CP main 75dd92f | Krever HAVEN-identitet for alle deltakere | `MeetingSession`-testene på CP main; antall grønne skrives i TESTRESULT |
| Opptakeren i HAVEN-appen hos verten | Binding | Ikke sjekket om den er på main eller installert hos verten | Sjekkes før skive 2: Binding main + installert bygg |
| Husets meny som data | PalazzoScaffold | Ikke lest | Måles før G2: hva concierge-korpuset gir for en arrangementsmeny |
| Syntetisk testpar på staging (regel E) | `HAVEN-Deploy/_handoff/HD-0548/TESTPAR-staging.local.json` | Brukes aldri i prod | Paret logger inn på staging |
| Entitetsrepresentasjon av de nevnte personene i Kjetils entityData | fangst-innboksen (`_fangst/innboks/`), PDD_fang-ideer-og-personer_2026-12-10 | Eget arbeid; denne PDD-en lagrer ingen personer | Fangstfila er skrevet (30d3ec37e85e) |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Vertens utkast-flate (tom, fylt, publisert) i Palazzo-designet | bilde | `images/vert-innlegg-{tom,fylt,klar,publisert}-{web,app}-v1.png` | rendret 2026-12-11 fra `skeleton/vert-innlegg.cellconfiguration.json` | nei |
| Gjestens kort i arrangementskanalen og det åpne innlegget | bilde | `images/gjest-{kort,innlegg}-{web,app}-v1.png` | rendret 2026-12-11 | nei |
| Ja/nei til omtale for den som nevnes | bilde | `images/omtale-{spoersmaal,ja,nei}-{web,app}-v1.png` | rendret 2026-12-11 | nei |
| Skive 2: samtykke til opptak for gjest uten app (web) | bilde | `images/opptak-websamtykke-{plan,ja,trukket}-v1.png` | rendres når skive 2 starter | nei |
| Innlegget publisert på staging, sett av syntetisk gjest | kjørende flate + skjermbilde | ACCEPT.md | stagingprøve | nei |
| Ordfeilrate på ekte opptak i rommet (skive 2) | måling | `evidence/wer-i-rommet.md` | — | nei |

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
- **lesson.text-ux-is-not-design** (2026-05-06, major): Kjetil forventet en helt annen flate enn den som ble vist; den tekstlige UX-beskrivelsen var godkjent, bildet var det ikke.
    - forebygging: Rendret bilde (Porthole-preview eller mockup) godkjennes før implementering; bildet er akseptansereferanse.
- **lesson.parity-was-correctness-not-decoration** (2026-05-06, major): Parity-audit mellom Porthole og Binding viste at problemet ikke var manglende dekorasjon, men produktkorrekthet (feil oppførsel).
    - forebygging: Akseptanse sammenligner både bilde og oppførsel (knapper trigger keypaths, felt tar input) — begge i ACCEPT.md.
- **lesson.surface-load-alias-miss** (2026-08-24, blocker): Flatelasting tok 46 541 ms (klientens 45 s-timeout) ved bom, 5 000 ms ved treff; målingen 10.08 målte en mislykket lasting.
    - forebygging: Mål lastetid tre ganger og sjekk logg for navnebom før en flate erklæres ferdig; aliaser må løses server-side eller ikke brukes.
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
- **lesson.lookup-again-when-a-surface-is-added** (2026-09-24, major): De nye seksjonene i «Utvid entiteten» (B10) var portet på synlighet med rot-scope, og listen med verktøyets forespørsel forsvant — samme feil som lesson.unresolvable-condition-is-invisible fra 05.09.
    - forebygging: For hver ny eller endret skjelettflate: kjør `purpose_dev.py lookup --tags skeleton gui` før utformingen, og `BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` + `testPersonalCopilotLocalSurfacesLoadWithoutReferenceFailures` før flaten vises eller committes.
- **lesson.picker-state-keypath-is-read-and-written** (2026-09-24, minor): Velgeren «Verktøy» i «Gi tilgang» sto på «Velg verktøy» selv om cellen hadde valgt verktøyet.
    - forebygging: `selectionStateKeypath` skal være en nøkkel cellen både leser (`{selected}`) og skriver; test rundturen (`pickerSelectionRoundTrips`).
- **lesson.sketch-assumed-a-renderer-it-did-not-have** (2026-09-25, major): Skissen v2 (HTML) var venstrestilt, men «Utvid entiteten» i HAVEN viste all tekst sentrert, også etter at hAlignment «leading» var satt.
    - forebygging: Før en skisse godkjennes: finn CellProtocol-committen HAVEN-bygget bruker, les hvordan Text/VStack/HStack rendres der, og list i §3 hva den ikke kan (her: venstrestilt tekst). Et HTML-bilde er ikke bevis for at rendreren kan det samme.
- **lesson.maxwidthinfinity-also-stretches-height** (2026-09-25, minor): En tekst i en listerad ble kuttet med «…» etter fem linjer når en HStack med wrap og maxWidthInfinity sto i samme rad; uten maxWidthInfinity ble teksten hel.
    - forebygging: Ikke sett maxWidthInfinity på elementer i listerader. Se etter «…» i skjermbildet av hver rad med lang tekst, i et smalt vindu.
- **lesson.wrap-gives-each-item-its-ideal-width** (2026-09-25, minor): Knappen «Par agenten med denne HAVEN-en» gikk ut over kortet og ble klippet i et smalt vindu.
    - forebygging: Knapper i vanlig HStack, som kan krympe og bryte teksten; wrap bare for korte merkelapper. Se på flaten i et smalt vindu før den vises fram.
- **lesson.empty-list-keeps-its-slot** (2026-09-25, minor): Tomme lister og tomme tekster ga store hull i «Utvid entiteten».
    - forebygging: Én liste per kort, der cellen bestemmer radene (`kind`) og en rad med en kort linje står der det ellers ville vært tomt. Ingen faste høyder på lister, og ingen tekst på toppnivå som kan bli tom.
- **lesson.text-field-sends-a-string** (2026-09-25, major): Adressefeltet i «Utvid entiteten» kunne aldri starte en forespørsel: Enter ga alltid «Si hvilket scaffold dette gjelder — `audience` …».
    - forebygging: For hvert tekstfelt: en kontraktstest som sender feltets egen payload (.string) til targetKeypath og venter et svar som ikke er feil.
- **lesson.placeholder-example-leaks-into-judgement** (2026-09-28, minor): I «Dommerbenken — chat» v2 var plassholderen i fritekstfeltet «f.eks. «status på prosjektet»». Kjetil skrev nøyaktig «status på prosjektet» som sin egen tolkning i to av tretti saker («hvor står vi nå på prosjektet», «hva står igjen»). Eksempelet var hentet fra meningen til en sak i settet.
    - forebygging: Eksempler, plassholdere og hjelpetekst i en dommerflate skal hentes fra et domene som ikke finnes i settet, og testes: ingen sak i settet skal ha gold hvis tittel eller alias overlapper eksempelteksten. Rapporter saker der dommerens fritekst er lik eksempelet som svakere.
- **lesson.vocabulary-guard-admits-new-claims** (2026-10-03, major): En vakt som godtok enhver setning bygd av tillatte ord, også i bøyd form, slapp 38 av 45 angrepsomskrivinger gjennom («Det har vi:», «Dette er menyen vår:», «Du har rett:»).
    - forebygging: Det en vakt publiserer i en modells navn, er en tekst vakten selv kan bygge av lukkede lister med hele setninger; modellens tekst velger bare hvilken. Test: et sett omskrivinger skrevet av en som ikke har skrevet reglene, gir null publiserte tekster utenfor den mengden.
- **lesson.guard-must-see-the-question-the-model-does-not** (2026-10-03, major): «Vi har følgende pizzaer: …» etter spørsmålet «Hvilke pizzaer har dere uten kjøtt?» leses som fem pizzaer uten kjøtt; to av dem har salami.
    - forebygging: For hver svartype som kan omformuleres, finnes en lukket liste med hele spørsmål; alt annet gir det godkjente svaret ordrett. Et ord som tas ut av svaret, tas også ut av spørsmålene. Test: hvert spørsmål utenfor listen gir null kall til modellen.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.textfield-cannot-carry-instance-identity-in-a-mount** (2026-10-08, major): Inne i en ComponentSurface-montering kan Button si hvilken liste den gjelder (payload fra raden), men TextField sender bare en string til en fast targetKeypath — «Legg til …» i montering nr. 2 ville havnet i aktiv liste.
    - forebygging: Kjetil valgte A (2026-10-08): SkeletonComponentActionContext (struct + @TaskLocal) i CellBase; cellen leser mount.instanceID; CellScaffold bytter ScaffoldKit-typen til en typealias i integrasjonspakken. Regel for nye komponenter: alt som skal vite instansen går via Button-payload eller monteringskonteksten — aldri via aktiv-tilstand i cellen. Test: ListsCellTests.testMountedComponentContextTargetsTheMountedListNotTheActiveOne.
- **lesson.capability-based-layout-variant-replaces-client-checks** (2026-10-08, minor): Flytting av punkter trengte piler i appen og dra-og-slipp på web, uten to skjeletter eller klientnavn.
    - forebygging: layoutVariants: [{requiresCapability: [drag], hidden: true}] på pilene: web erklærer drag (porthole-webo.js), Binding erklærer pointer/hover/keyboard eller touch (PortholeView.swift) — pilene forsvinner av seg selv den dagen appen får drag-adapteren. Test: layoutVariant(in:) med begge kapabilitetssett (ListsConfigurationTests) + web-harness variants (render-report-wp5.json).
- **lesson.explore-requiredkeys-match-codable** (2026-10-12, major): Schema-gyldig konfigurasjon kunne mangle felt som Codable krever.
    - forebygging: Sammenlign requiredKeys med avvisning ved fjerning av hvert required felt; ta med nested visibility/privacy og recursive kind/all/any.
- **lesson.context-startup-independent-task-cycle** (2026-10-12, major): TaskLocal vernet samme kallkjede, men kildekontroll fant mulig motsatt gate-rekkefølge for to oppstarts-Tasks.
    - forebygging: Serialiser uavhengige røtter før lokale gates og bevar nested scope; test to samtidige røtter i en allerede syklisk fixture.
- **lesson.shared-cellresolver-fixture-unique-names** (2026-10-12, minor): Integrasjon kunne treffe en tidligere emitter selv om nytt registerkall ikke kastet.
    - forebygging: Bruk unike registreringsnavn i sharedInstance-fixtures, og mål actual loadCell/flow mot den nye cellen.
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.
- **lesson.denied-is-thrown-not-returned** (2026-11-17, minor): Negativ test ventet `{"error": "not_authorized"}` fra cellen når en fremmed identitet skrev; testen falt med «caught error: denied(...)» fra GeneralCell.
    - forebygging: Negative tilgangstester bruker do/catch, godtar både kastet `denied` og svarobjekt, og leser tilstanden etterpå for å vise at ingenting endret seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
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
- purpose://event.publish [candidate] — Publisere et arrangement
- purpose://event.session-discussion.chat [candidate] — Snakke om en sesjon med andre deltakere
- purpose://governance [active] — Governance
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://human-agency [draft] — Human agency and understanding
- purpose://knowledge.learn-with-ai-group [candidate] — Lær HAVEN sammen med flere KI-lærere
- purpose://palazzo.actor.own-entity [candidate] — Hver aktør eier sin egen Palazzo-entitet
- purpose://personal-context.semantic-state [candidate] — Personal semantic context state
- purpose://questionnaire.access.audit [active] — Questionnaire access audit
- purpose://questionnaire.campaign.complete [active] — Complete questionnaire campaign
- purpose://questionnaire.delivery.consent [active] — Questionnaire delivery and consent
- purpose://questionnaire.respondent.form [active] — Respondent questionnaire form
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.manner [candidate] — Manner of processing and derived data
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance
- purpose://test.acceptance.skeleton-purpose-coverage [candidate] — Hvert klikkbart element tjener flatens formål
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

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

| test.innlegg.utkast-til-publisert | .innlegg | Celletest: utkast → set servert/faglig → publiser; ikke-vert nektes publisering (do/catch) | TESTRESULT.md#innlegg | venter |
| test.innlegg.servert-rader | .innlegg.servert | Celletest: rader fra meny og fritekst; tom liste viser én kort linje | TESTRESULT.md#innlegg | venter |
| test.innlegg.faglig-tekst | .innlegg.faglig | Kontraktstest: TextArea sender .string til targetKeypath og får ikke feil | TESTRESULT.md#innlegg | venter |
| test.innlegg.celle-flow | .innlegg.celle | Test: abonnent får Flow-hendelse ved publisering; ingen timer i koden (grep) | TESTRESULT.md#flow | venter |
| test.innlegg.mottakere | .innlegg.naar-gjesten | Staging, syntetisk par: gjest i kanalen ser kortet; gjest som trykket «Slutt å vise meg» ser det ikke | ACCEPT.md#mottakere | venter |
| test.omtale.ja-foer-navn | .omtale | Celletest: publisering med navngitt person uten ja nektes; med ja går; tilbaketrukket ja fjerner navnet | TESTRESULT.md#omtale | venter |
| test.opptak.ende-til-ende | .opptak | Staging/enheter: opptak → transkript → tekst i utkastet, med kvittering | ACCEPT.md#opptak | venter |
| test.opptak.samtykke-gate | .opptak.samtykke | Eksisterende `MeetingConsentSession`-tester + ny: web-gjestens nei stopper | TESTRESULT.md#opptak | venter |
| test.opptak.web-samtykke | .opptak.gjest-uten-app | Playwright på staging: gjest med bare lenke sier ja, så trekker seg; opptak stopper | ACCEPT.md#opptak | venter |
| test.opptak.ingen-lyd-ut | .opptak.paa-enheten | Nettverkslogg under opptak: ingen lyd ut; kvitteringen viser sletting | TESTRESULT.md#egress | venter |
| test.opptak.trekk-tilbake | .opptak.taleren-ser | Test: trukket transkript kan ikke settes inn i utkastet | TESTRESULT.md#opptak | venter |
| test.opptak.wer-i-rommet | .opptak.kvalitet | Måling på ekte opptak med samtykke, mot manuell fasit | evidence/wer-i-rommet.md | venter |

## 6. Åpne spørsmål til Kjetil

1. **Skiver.** Skive 1 = innlegget uten opptak (huset skriver selv), skive 2 = opptak og transkripsjon. Anbefalt: ja, i den rekkefølgen, og ingen bygging før Palazzos skive som kjører nå er på staging (regel C).
2. **Hvem får innlegget.** Anbefalt: alle i arrangementskanalen, ikke den som trykket «Slutt å vise meg» eller sa nei. Alternativ: alle som fikk invitasjon (krever en kanal utenom chatten).
3. **Gårsdagens samtale.** Ble den tatt opp, med hvilket verktøy, og hvor ligger opptaket? Vil du at det skal brukes, må gjesten si ja til at det brukes før noen transkriberer det. Uten opptak er spørsmålet bare om du vil at huset skriver oppsummeringen for hånd.
4. **Gjest uten HAVEN-appen og opptak.** Møteopptakeren krever i dag at alle som tas opp har HAVEN med signeringsnøkkel. Anbefalt: bygg ja/nei via den personlige invitasjonslenken (formålet `.opptak.gjest-uten-app`). Alternativ: bare gjester med appen kan tas opp.
5. **Hvem er «huset».** Anbefalt: Palazzos vertskonto (samme som i arrangementschatten), med deg på lik tilgang under test.

**Kjetils svar 2026-12-11 13:03Z (ordrett):** «1. ja 2. ja 3. den ble ikke tatt opp 4. God ide 5. Riktig»
Følger: (1) skive 1 = innlegg uten opptak, skive 2 = opptak; (2) mottakere = alle i arrangementskanalen unntatt dem som har trykket «Slutt å vise meg» eller sa nei; (3) gårsdagens samtale finnes ikke som opptak, så ingenting skal transkriberes, og en oppsummering av den kvelden skrives for hånd av huset; (4) `.opptak.gjest-uten-app` bygges i skive 2; (5) huset = Palazzos vertskonto, Kjetil lik tilgang under test.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-11 | Opprettet | Claude |
| 1 | 2026-12-11 | Tre, avgrensning, audit og spørsmål skrevet fra Kjetils melding 12:46Z; G1 spurt | Claude |
| 2 | 2026-12-11 | §6 besvart av Kjetil 13:03Z; svarene ført inn, audit-rad om opptaket rettet. Treet uendret | Claude |
| 3 | 2026-12-11 | G1-GUI-bilder v1 for skive 1 (4 flater, 9 tilstander, 18 bilder); §3 peker på dem | Claude |
