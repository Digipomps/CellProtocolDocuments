# Formålsspesifikasjon: bibliotek over uløste formål

Oppgavemappe: `PDD_uloste-formaal-bibliotek_2026-12-31` · Opprettet 2026-12-31 · Iterasjon 0 (ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

> Vi må bygge opp et omfattende bibliotek med formål vi ikke har funksjonalitet til å løse men for å synliggjøre potensialet sier vi at det kan lages og inviterer brukerne til aktiv deltakelse i å drive HAVEN videre.

(Kjetil, 2026-12-31)

**Slik er det lest:** et stort bibliotek av formål HAVEN ikke løser i dag. Hvert formål vises som noe som kan lages, ikke som noe som finnes. Brukeren blir invitert til å bidra.

Kodegrunnlag: CellScaffold `66bdb60`, CellProtocol `fc07424`, CellProtocolDocuments `9faa3e7`. Koden er lest, ikke kjørt.

| # | Påstand eller kapabilitet | Audit | Kilde |
|---|---|---|---|
| A1 | Det finnes et formål for å be om ny funksjonalitet | retrieved | Book 23: `purpose://capability.request-new-functionality` (active) |
| A2 | Brukeren kan sende et ønske og få en kvittering | retrieved | `CellScaffold/Sources/App/Cells/MeldFeil/MeldFeilCell.swift` («Meld feil eller ønske», `feedback.submit`) |
| A3 | Et ønske blir en arbeidsoppgave av typen `feature` | retrieved | `MeldFeil/FeedbackHost.swift`. I dag merkes den alltid `fra-student` og får `purpose://project-work.work-items`, ikke formålet det gjelder |
| A4 | Butler har en hjelper for «Meld behov» | retrieved | `PersonalCopilotCloudStore.swift`, `capability-request`. Krever at brukeren slår den på, og skal bare brukes når ingen flate passer |
| A5 | Brukere kan foreslå egne formål | retrieved | `PurposeAds/PurposeOpenLayer.swift`, navn starter med `purpose://open.` |
| A6 | Book 23 skiller mellom løste og uløste formål | contradicted | `status` sier om formålet er godkjent, ikke om det er løst. 832 av 912 noder er `candidate`, også mange som er løst |
| A7 | Butler svarer «det kan lages» når noe mangler | contradicted | Ordlyden finnes ikke i `Sources` |
| A8 | Vi vet hva brukerne ønsker seg | unavailable | Ingen brukerdata er brukt. De 130 formålene er forslag fra Claude |

## 1. Formålstre

Nye noder er forslag. Ingenting er skrevet inn i Book 23.

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://unsolved-purposes.root | Folk ser hva HAVEN kan bli, og blir med på å lage det | purpose://capability.request-new-functionality | commons |  | En bruker går fra et ønske til et bidrag som fører til noe hun kan se | Én bruker utenfor teamet har bidratt til et formål herfra, og endringen er synlig | candidate |
| purpose://unsolved-purposes.library | Biblioteket er stort, og hvert formål er til å forstå | purpose://unsolved-purposes.root | commons |  | Minst 100 formål har utfall, tegn på at det virker, første steg og måter å bidra på | `bibliotek/bygg.py` uten feil | candidate |
| purpose://unsolved-purposes.honest-state | Alle ser at det ikke er laget | purpose://unsolved-purposes.library | commons |  | Hvert formål viser «Ikke laget» og ett av tre nivåer. Ingenting uløst kan åpnes som en flate | Test over alle noder, og fem lesere som svarer riktig på «finnes dette i dag?» | candidate |
| purpose://unsolved-purposes.solved-leaves | Det som blir løst, går ut av biblioteket | purpose://unsolved-purposes.library | commons |  | Når formålet har en flate i drift, flyttes det til «kan i dag» med lenke | Kontroll mot kapabilitetsindeksen ved hvert bygg | candidate |
| purpose://unsolved-purposes.browse | Brukeren finner noe hun bryr seg om | purpose://unsolved-purposes.root | commons |  | Søk, tema og nivå virker på web og i app | Fem brukere finner et formål de vil følge på under to minutter | candidate |
| purpose://unsolved-purposes.butler-answer | Butler sier «det kan lages» i stedet for å bomme | purpose://unsolved-purposes.root | commons |  | Når ingen løst flate passer, viser Butler det nærmeste uløste formålet | Målt på nye meldinger; treff på løste formål er uendret | candidate |
| purpose://unsolved-purposes.join | Brukeren velger hvordan hun vil bidra | purpose://unsolved-purposes.root | commons |  | Valget sendes med formålets ref, etter at brukeren har sett hva som sendes | Kvitteringsnummer hos brukeren, og samme ref i arbeidsoppgaven | candidate |
| purpose://unsolved-purposes.human-reply | Den som melder seg, får svar fra et menneske | purpose://unsolved-purposes.join | commons |  | Hver melding får svar innen avtalt frist, også når svaret er nei | Andel besvart innen fristen | candidate |
| purpose://unsolved-purposes.own-proposal | Brukeren kan foreslå et formål som mangler | purpose://unsolved-purposes.join | commons |  | Forslaget havner i det åpne laget og kan løftes inn i biblioteket | Ett forslag går hele veien i en test | candidate |
| purpose://unsolved-purposes.to-work | Et formål blir til arbeid | purpose://unsolved-purposes.root | commons |  | Formålet kan åpnes som en PDD med bidragsyterne som deltakere | Ett formål fra biblioteket har fått godkjent G1 | candidate |
| purpose://unsolved-purposes.not-overpromise | Skal ikke love at noe blir laget, eller når | purpose://unsolved-purposes.honest-state | commons |  | Ingen tekst lover levering, dato, betaling eller belønning | Lesing av alle tekster mot reglene for påstander | candidate |
| purpose://unsolved-purposes.not-profile | Skal ikke bygge en skjult profil av interesser | purpose://unsolved-purposes.join | commons |  | Å bla og søke lagres ikke. Bare det brukeren sender, lagres | Test av lagret tilstand etter søk uten innsending | candidate |

De 130 formålene i selve biblioteket står i [bibliotek/OVERSIKT.md](bibliotek/OVERSIKT.md). Hvert av dem henger under et formål som alt finnes i Book 23.

### Tre nivåer

| Nivå | Antall | Hva det betyr |
|---|---|---|
| Byggesteinene finnes | 95 | Kildefilene for delene finnes. Om de passer sammen, er ikke prøvd |
| Trenger en kobling utenfra | 22 | Data fra eller avtale med andre må på plass først |
| Må undersøkes først | 13 | Her sier vi ikke «det kan lages», men «vi vet ikke ennå» |

## 2. Avgrensning og avhengigheter

Dette er **ikke** et veikart, et løfte om levering eller en ordning for belønning. Det gir ingen rettigheter eller tilganger. Biblioteket skal ikke hevde at HAVEN gir råd om helse, økonomi eller juss.

| Avhengighet | Kilde | Avgrensning | Må virke før test? |
|---|---|---|---|
| Ønskekanalen | `MeldFeilCell.swift`, `FeedbackHost.swift` | Kan bære formålets ref i `purposeTree.nodes` (rettet 2027-01-01). Meld feil sender bare brukerens egne aktive formål. Alle meldinger merkes `fra-student` | ja, for `join` |
| Formålsoppslaget i Butler | `PurposeKnowledgeBase.swift`, `ChatPurposeResourceRouter.swift` | Uløste formål må ligge i et eget lag som bare spørres når ingen løst flate passer. Ellers kan de ta treff fra det som virker. Ikke målt | ja, for `butler-answer` |
| Book 23 | `haven_purpose_knowledge_base_v0.json` | Trenger et felt som sier om formålet er løst. Forslag: `realization.state` | ja, for `honest-state` |
| Byggesteinene | `bibliotek/uloste_formaal_v0.json`, `buildingBlocks` | Bare filenes eksistens er kontrollert | nei |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| 130 uløste formål | fil | `bibliotek/uloste_formaal_v0.json` | `bibliotek/OVERSIKT.md` | nei |
| Flaten «Dette kan HAVEN bli», fylt | kjørende flate | HAVEN, web og app | `images/haven-fylt-pc-v2.png`, `images/haven-fylt-mobil-v2.png` | bilde godkjent 2027-01-01 |
| Bli med på et formål | kjørende flate | samme flate | `images/haven-bli-med-pc-v2.png`, `images/haven-bli-med-mobil-v2.png`, kvittering: `images/haven-kvittering-pc-v2.png` | bilde godkjent 2027-01-01 |
| Ingen treff | kjørende flate | samme flate | `images/haven-ingen-treff-pc-v2.png`, `images/haven-ingen-treff-mobil-v2.png` | bilde godkjent 2027-01-01 |
| Feil ved sending og henting | kjørende flate | samme flate | `images/haven-feil-sending-pc-v2.png`, `images/haven-feil-lasting-pc-v2.png` | bilde godkjent 2027-01-01 |
| Butlers svar | kjørende flate | samtalen med Butler | nederst i `images/bibliotek-fylt-desktop-v1.png` | nei |

Bildene med `-v2` er rendret fra skeleton-JSON. Butlers svar er fortsatt bare en skisse i HTML og er ikke med i G1-GUI nå. Se `images/README.md`.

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
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.findability-is-not-usability** (2026-09-05, major): Flatene ble kalt validert fordi de bestod en beskrivelsesaudit; de var samtidig ubrukelige.
    - forebygging: En formaalssjekk maa navngi handlingene eieren skal kunne utfore, og testes mot SkeletonReachabilityAudit.reachableActionKeypaths - ikke mot hvor godt formaalet er formulert.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.judgement-without-decoys-yields-all-yes** (2026-09-14, major): Første dommerrunde for formålsoppslag ga 197 «ja» og 0 «nei» på 197 rader. Fasiten skilte ikke mellom noen kandidater, og tidskurven (7 094 s på første oppgave, 25–44 s på de fem siste) viste at de siste var klikket gjennom, ikke dømt.
    - forebygging: En menneskelig fasit-runde skal alltid blande inn lokkeduer fra utenfor topp-10, blindt, så et «nei» kan attesteres og en alle-ja-dommer avsløres. Kriteriet skal kreve et navn («hvilket valg/test/avgrensning ville den endret»), ikke et ja. Maks fem oppgaver per økt. Og en runde uten negativer merkes instrumenteringsrunde — den teller ikke som fasit, samme regel som PurposeContract håndhever for null- og positiv referanse.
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
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.status-did-not-say-status-or-what-to-do** (2026-10-06, major): Eieren 06.10 om statusen han fikk: «Dette sier meg ingenting om hva status er eller hva jeg skal gjøre.» Han skrev selv formålet og spurte hva som gjensto for å få prøvd med de to mottakerne.
    - forebygging: En statusmelding åpner med hvor formålet står for dem det gjelder, så det eieren skal gjøre i nummererte punkter, så leddene som gjenstår. Arbeid på et sidespor kalles et sidespor. Test: kontrolløren får eierens ord fra §0 og svarer på om første avsnitt sier hva mottakerne har fått.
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
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://self-determination.data.use-purpose [candidate] — Purpose binding for data use
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance
- purpose://test.acceptance.skeleton-purpose-coverage [candidate] — Hvert klikkbart element tjener flatens formål
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.unsolved.library-valid | purpose://unsolved-purposes.library | `python3 bibliotek/bygg.py --kode <rot>` gir 0 feil | bibliotek/KONTROLL.md | grønn 2026-12-31 |
| test.unsolved.honest-state | purpose://unsolved-purposes.honest-state | Alle noder har `realization.state = unsolved`; ingen har en flate å åpne; fem lesere spørres | TESTRESULT.md#honest | koden grønn 2027-01-02, fem lesere gjenstår |
| test.unsolved.solved-leaves | purpose://unsolved-purposes.solved-leaves | Sett én node til løst i en fixture; den forsvinner fra biblioteket | TESTRESULT.md#solved | grønn 2027-01-02 |
| test.unsolved.browse | purpose://unsolved-purposes.browse | Fem brukere, tid til første relevante formål | TESTRESULT.md#browse | venter |
| test.unsolved.butler-no-theft | purpose://unsolved-purposes.butler-answer | Nytt meldingssett: treff på løste formål før og etter | TESTRESULT.md#butler | grønn 2027-01-02 |
| test.unsolved.join-ref | purpose://unsolved-purposes.join | Send et bidrag; ref-en i arbeidsoppgaven er lik formålets | TESTRESULT.md#join | grønn 2027-01-02 |
| test.unsolved.human-reply | purpose://unsolved-purposes.human-reply | Tell besvarte meldinger innen fristen etter fire uker | ACCEPT.md#reply | venter |
| test.unsolved.own-proposal | purpose://unsolved-purposes.own-proposal | Forslag uten treff havner i `purpose://open.` | TESTRESULT.md#own | grønn 2027-01-02 |
| test.unsolved.to-work | purpose://unsolved-purposes.to-work | Ett formål får egen PDD med godkjent G1 | ACCEPT.md#work | venter |
| test.unsolved.no-overpromise | purpose://unsolved-purposes.not-overpromise | Les alle tekster mot `haven-claim-review` | ACCEPT.md#claims | venter |
| test.unsolved.no-profile | purpose://unsolved-purposes.not-profile | Bla og søk uten å sende; lagret tilstand er uendret | TESTRESULT.md#profile | grønn 2027-01-02 |
| test.build | purpose://quality.build-and-regression | Prosjektets byggkommando (xcodebuild / swift build / pytest) — angis i PLAN.md. | TESTRESULT.md#build | grønn i CI 2027-01-02, Macen gjenstår |
| test.regression | purpose://quality.build-and-regression | Prosjektets testkommando; sammenlign antall tester før/etter. | TESTRESULT.md#regression | grønn i CI 2027-01-02 |
| test.docs-updated | purpose://quality.docs-in-same-change | Les diff; kryss av i ACCEPT.md. | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot FORMAALSSPEC.md §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Screenshot fra Porthole/Binding i samme viewport som referansen; lim inn i ACCEPT.md. | ACCEPT.md#parity | venter |
| test.gui.load-time | purpose://gui.surface-loads-in-time | Stoppeklokke/logg-tidsstempel; noter alle tre tider. | TESTRESULT.md#load-time | venter |
| test.skeleton.no-unreachable-elements | purpose://gui.ways-in-are-reachable | xcodebuild -only-testing:BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | purpose://gui.ways-in-are-reachable | Sammenlign §3-radene mot SkeletonReachabilityAudit.reachableActionKeypaths(skeleton). | ACCEPT.md#ways-in | venter |
| test.cell.contract-fixtures | purpose://cell.contract-explicit | python3 checks/validate_contract.py | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | purpose://cell.authorization-honours-keypath | Tre enhetstester navngitt etter tilfellet. | TESTRESULT.md#auth | grønn 2027-01-02 |
| test.cell.stub-scan | purpose://cell.no-empty-stubs | Søk i berørte filer; skriv listen i ACCEPT.md. | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | purpose://cells.dataflow-declared | Tabell kant→kontrakt i PLAN.md. | PLAN.md#dataflow | venter |
| test.cells.capability-audit | purpose://cells.capabilities-declared-with-boundary | Tabell i FORMAALSSPEC.md §0. | FORMAALSSPEC.md#audit | venter |

## 6. Åpne spørsmål til Kjetil

1. **Hvor skal det vises først?** Besvart av Kjetil 2027-01-01: i HAVEN. Etterpå på digipomps.org.
2. **Hvem svarer dem som melder seg, og hvor fort?** Uten et svar her bør vi ikke invitere bredt. Forslag: Kjetil, innen en uke, med én liten gruppe først.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-31 | Opprettet | Claude |
| 1 | 2026-12-31 | Formålstre, 130 formål, kontroll og skisse. Venter på G1 | Claude |
| 2 | 2027-01-01 | G1 godkjent («Godkjent, vis det i HAVEN først»). Flaten er laget som skeleton og rendret på PC og mobil | Kjetil, Claude |
| 3 | 2027-01-01 | G1-GUI godkjent. PLAN.md, kontrakt og dataflyt lagt fram. Rettet §2: ønskekanalen kan bære formålets ref | Kjetil, Claude |
| 4 | 2027-01-01 | G2 godkjent («Godkjent, alt ut samlet») | Kjetil |
