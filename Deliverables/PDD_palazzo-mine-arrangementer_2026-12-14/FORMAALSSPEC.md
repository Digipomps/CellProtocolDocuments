# Formålsspesifikasjon — palazzo mine arrangementer

Oppgavemappe: `PDD_palazzo-mine-arrangementer_2026-12-14` · Opprettet 2026-12-14 · Iterasjon 1 (sendt til G1 og G1-GUI 2026-12-14; ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 13.12.2026 19:46Z (utdrag, hele meldingen står i tråden «Palazzo pilotstatus»):
> Hvor kan jeg gå til mine arrangementer? Jeg må kunne gå dit fra min side og jeg må kunne se chattene jeg har gående. Butleren foreslo samtaler men jeg kunne ikke laste inn eller vi treff.

Valget han fikk 13.12: A = en knapp på Min Palazzo-side som åpner Butler i Samtaler; B = en ekte liste over arrangementene som egen skive.
Kjetil, 14.12.2026 07:19Z:
> Vi går for B - prioriter det i dag

Lesning: på Min Palazzo-side (`/visitt`) ser gjesten arrangementene han er med i (navn, dato, sted, nye meldinger), og under dem samtalene han har gående. Ett trykk på en rad åpner nettopp den chatten i Butler-panelet på samme side, uten å forlate Palazzo.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Arrangementer finnes som data i HAVEN | retrieved: `PersonalChatEvent` (dato, sted, verter, samtykke per gjest) på samtalen i `PersonalCopilotCloudStore`; HD-0603 er med i samlet CS `ec6e5f62d`, som er stamfar til prod `8b9807eaf` og staging `ad6aca75d` (`git merge-base --is-ancestor`, 14.12) | CS `Sources/App/Cells/PersonalCopilot/PersonalChatInvitation.swift:58`, `PersonalCopilotCloudStore.swift:207` |
| Gjestens samtaler kan listes | retrieved: `conversationSurfaceObject` lager radene i Samtaler (tittel, sist aktiv, forhåndsvisning, uleste, `openPayload {threadID}`); arrangementer brettes aldri bort som «bare deg» | `PersonalCopilotCloudStore.swift:19640–19690` |
| Min Palazzo-side kan lese fra gjestens HAVEN-konto | retrieved, delvis: Butler-panelet på Palazzo kaller HAVEN med gjestens egen økt (`credentials: include`) på en lukket liste av adresser i `ButlerPanelOriginPolicy.paths`. Ingen adresse i lista gir arrangementer eller samtaler i dag | CS `Sources/App/Controllers/ButlerPanelOriginPolicy.swift:15–23`, `Public/js/butler-widget.js:12` |
| En bestemt samtale kan åpnes fra utsiden | retrieved, delvis: `conversation.select {threadID}` på chat-huben velger samtalen; `HavenButler.openPorthole(request)` monterer en flate i panelet. Ingen offentlig funksjon gjør begge deler | CS `PersonalCopilotCells.swift:1536`, `butler-widget.js:570–571` |
| Min side tegnes av Palazzos egen tegner, ikke Porthole | retrieved: `/visitt` tegnes av `Public/js/palazzo-visitt.js` fra Palazzos gjestekonfigurasjon | PZ `Public/js/palazzo-visitt.js` |
| «Se treff»/«Last inn flate» for Samtaler virker | contradicted for prod i dag: rettet i CS `41118a248` (på `b6aca7afe`), testet 14/0, venter staging (HD-0680) | HD-0680 |

**Funn som former løsningen:** Palazzo vet ikke hvilke arrangementer gjesten er med i; det ligger i gjestens egen HAVEN-konto. Lista må derfor hentes av nettleseren med gjestens HAVEN-økt, slik Butler-panelet gjør, og ikke via Palazzos server.

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://palazzo-mine-arrangementer.root | Fra min side til mine arrangementer og chatter | purpose://event.organize | domain | palazzo | En innlogget gjest på `/visitt` finner arrangementene og samtalene sine og er inne i riktig chat med ett trykk | Testgjest B på staging: invitert til et arrangement, åpner `/visitt`, ser raden, trykker «Åpne chatten», ser arrangementets meldinger i Butler (opptak + skjermbilde) | candidate |
| purpose://palazzo-mine-arrangementer.liste | Arrangementene står på Min side | purpose://palazzo-mine-arrangementer.root | domain | palazzo | Avsnittet «Mine arrangementer» viser hvert arrangement gjesten er med i (har sagt ja og ikke forlatt): navn, dato og sted slik verten skrev dem, nye meldinger og sist aktiv; nyeste aktivitet først; også grupper laget fra et arrangement | Kontraktstest i CS på den nye leseadressen (med ja, med nei, med «forlatt», vert, ikke-deltaker) + staging-skjermbilde mot `images/minside-arrangementer-fylt-*-v1.png` | candidate |
| purpose://palazzo-mine-arrangementer.samtaler | Samtalene jeg har gående står under | purpose://palazzo-mine-arrangementer.root | domain | palazzo | Avsnittet «Samtaler» viser de samme samtalene og rekkefølgen som Samtaler i HAVEN (unntatt arrangementene over), høyst 5, med «Alle samtaler» som åpner hele Samtaler i Butler | Samme leseadresse gir samme rader som `conversationSurfaceObject` for samme gjest (test) + staging-klikk på «Alle samtaler» | candidate |
| purpose://palazzo-mine-arrangementer.aapne | Ett trykk åpner riktig chat | purpose://palazzo-mine-arrangementer.root | domain | palazzo | «Åpne chatten»/«Åpne» åpner Butler-panelet på samme side med akkurat den samtalen valgt; siden bytter ikke adresse, og det gjesten har skrevet på Min side står igjen | Staging-prøve: trykk på rad 2, sjekk at panelets valgte samtale har radens id, at `location.href` er uendret og at et utkast i spørsmålsfeltet står igjen | candidate |
| purpose://palazzo-mine-arrangementer.bare-gjestens | Bare gjesten selv ser lista | purpose://palazzo-mine-arrangementer.root | domain | palazzo | Adressen svarer bare den innloggede eieren av samtalene, og bare til Palazzos to navngitte opprinnelser; Palazzos server får aldri lista | Negative tester: uten økt 401, annen opprinnelse uten CORS-hode, annen gjest ser ikke andres arrangement; nettverkslogg viser ingen kall fra Palazzo-serveren til HAVEN for lista | candidate |
| purpose://palazzo-mine-arrangementer.tilstander | Tom, utlogget og feil sier hva som skjer | purpose://palazzo-mine-arrangementer.root | domain | palazzo | Uten arrangementer: forklarende tekst; uten HAVEN-innlogging: «Fortsett med HAVEN» (samme lille vindu som i dag); når HAVEN ikke svarer: «Prøv igjen» og «Åpne Butler», og resten av siden virker | Staging-skjermbilder av alle tre mot `images/minside-arrangementer-{tom,utlogget,feil}-desktop-v1.png`; feil framkalles ved å blokkere adressen i nettleseren | candidate |
| purpose://gui.butler-access-on-every-surface | Butler-tilgang | purpose://palazzo-mine-arrangementer.root | gui | gui | Min side har fortsatt én tydelig Butler-inngang («Min Butler»); lista legger ikke til en ny, den bruker panelet som finnes | Inspeksjon av bildet og staging-siden | active |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate (statusen står i kolonnen, aldri i navnet; Book/haven_purpose_notation_v1.json) og navngis her, aldri av en modell.
Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke en arrangementskalender for huset eller en liste over arrangementer gjesten *kan* melde seg på. Bare dem gjesten er med i.
- Ikke ny chat. Chatten er Samtaler i HAVEN, åpnet i Butler-panelet som i dag.
- Ikke push-varsler eller levende oppdatering av lista. Lista hentes når siden åpnes og når Butler-panelet lukkes (ett kall på hendelse, ingen polling).
- Ikke invitasjoner som venter. De vises i Samtaler som i dag; om de skal stå på Min side, går på «neste»-lista.
- Ikke Porthole-/skjelettversjonen av Min side. Se §6 spørsmål 2.

Neste-lista (ikke i denne skiven): ventende invitasjoner på Min side; levende oppdatering via Flow når chat-cellen (HD-0529) er i prod; samme avsnitt i appen (Binding).

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Arrangementschat (HD-0603) i prod og staging | CS `ec6e5f62d` i `8b9807eaf` og `ad6aca75d` | Testparet må ha ett arrangement på staging; lages av vert A i prøven | ja |
| Butler-panelet på Palazzo med gjestens HAVEN-økt | `ButlerPanelOriginPolicy`, `palazzo-guest-entry.js` | `HAVEN_BUTLER_PANEL_ORIGINS` må inneholde Palazzos opprinnelse på staging og prod (gjør det i dag, siden panelet virker) | ja |
| Butler-rettingen for Samtaler + animasjon | CS `b6aca7afe` (HD-0680) | Denne skiven bygges oppå den, så begge går i samme CS-runde | nei, men samme runde |
| Regel C (én skive i flyt per produkt) | rot-`CLAUDE.md` | Palazzo har Butler-rettingen i flyt. Kjetil har sagt «prioriter det i dag» 14.12; skivene deler CS-runde, så den ene venter ikke på den andre | — |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| «Mine arrangementer» og «Samtaler» på Min side, fylt (PC og mobil) | kjørende flate | palazzo-staging → palazzo.digipomps.org `/visitt` | `images/minside-arrangementer-fylt-desktop-v1.png`, `images/minside-arrangementer-fylt-mobil-v1.png` | nei |
| Tom tilstand | kjørende flate | samme | `images/minside-arrangementer-tom-desktop-v1.png` | nei |
| Ikke innlogget i HAVEN | kjørende flate | samme | `images/minside-arrangementer-utlogget-desktop-v1.png` | nei |
| HAVEN svarer ikke | kjørende flate | samme | `images/minside-arrangementer-feil-desktop-v1.png` | nei |
| «Åpne chatten» åpner riktig chat i Butler på samme side | kjørende flate + opptak | staging, testpar | skjermbilde av panelet etter trykk (ACCEPT) | nei |
| Leseadresse i HAVEN med tester | testutdata | CS `Tests/AppTests/` | TESTRESULT.md#contract, #auth | nei |

Bildene er laget ved å sette avsnittet inn i dagens Min side på staging med sidens egen HTML og CSS (testgjest A). Navn, datoer og tall er **eksempeldata**. Den stiplede rammen viser bare hvor det nye er, og kommer ikke med. Se `images/README.md`.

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
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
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
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://ai-agent-workspace.enkel [candidate] — Få hjelp av en språkmodell med egen nøkkel
- purpose://contact.invite-to-thread [retired] — Få en person inn i en samtale eller et prosjekt
- purpose://copilot.chat [candidate] — Si til Co-Piloten hva du vil få gjort
- purpose://event.group-chat.vote [retired] — stemme/velge i gruppe
- purpose://event.session-discussion.chat [candidate] — Snakke om en sesjon med andre deltakere
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://knowledge.learn-with-ai-group [candidate] — Lær HAVEN sammen med flere KI-lærere
- purpose://palazzo.actor.own-entity [candidate] — Hver aktør eier sin egen Palazzo-entitet
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance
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

## 6. Åpne spørsmål til Kjetil

1. **Plassering.** Anbefalt: rett under «Din private Palazzo-samtale / Bordforespørsler / Spør om Chambre», som i bildene. Alternativ: øverst på siden, før «Palazzo Comunale».
2. **Skjelettversjonen.** Min side tegnes i dag av Palazzos egen tegner, og lista kommer fra HAVEN-kontoen din, ikke fra Palazzo. Anbefalt: bygge lista i Palazzo-tegneren nå, og ta skjelettversjonen med i Codex' paritetsrunde 2 (HD-0679), der Porthole-varianten viser det samme ved å vise til Samtaler. Alternativ: vente med lista til skjelettversjonen kan gjøre det samme.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-14 | Opprettet | Losen |
| 1 | 2026-12-14 | §0–§3 og §6 skrevet; fem G1-GUI-bilder rendret i dagens Min side på staging | Claude (tråden «Palazzo pilotstatus») |
