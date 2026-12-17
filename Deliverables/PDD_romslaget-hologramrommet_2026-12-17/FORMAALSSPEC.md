# Formålsspesifikasjon — Romslaget rundt Hologramrommet

Oppgavemappe: `PDD_romslaget-hologramrommet_2026-12-17` · Opprettet 2026-12-17 · Iterasjon 2 (G1 godkjent 2026-12-17 18:56Z)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

Denne oppgaven er omgivelsene til Hologramrommet. Rommet selv (plattform, portal, fremviser, himmel, tåke, lys på plattformen) eies av `PDD_hologramrom-bibliotekaren_2026-12-17` (CellProtocolDocuments PR 102). Romslaget er et eget lag rommet laster.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 2026-12-17 18:43:40Z: «Husk Moebius Gimenez stil på romskip og eventuelle marines eller andre folk. Lag også en kikkert hvor man kan se på i større detalj.»

Kjetil, 2026-12-17 18:30:14Z (siste avsnitt av meldingen i rom-tråden):

> Kan du også sette i gang en tråd med å lage et stort slag mellom romskip i ulike størrelser med strålevåpen, kinetiske våpen og en og annen nuke eller antimaterie bombe. Det skal se ut som krigen er et stykke unna men kommer stadig nærmere og det ser ut som om de slåss om akkurat denne plassen som inneholder kunnskap om hvordan galaksen kan reddes. Dette skal ikke nevnes med ett ord, men er en beskrivelse av opplevelsen vi ønsker å formidle: Om vi ikke løser gåten kommer galaksen til å utslette seg selv. Dette er et bilde på dagens globale tilstand.

Stil (fra rommets brief, 15:33:48Z): Moebius og Juan Giménez; svart marmorplattform med hvite marmorornamenter.

**Regel for hele oppgaven:** meningen (stedet har kunnskapen som kan redde galaksen; bildet av dagens globale tilstand) skal aldri stå med ord noe sted i opplevelsen: ingen tekst, etikett, tittel, lyd med ord eller hjelpetekst. Den står bare her, i utviklingsdokumentene.

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Rommet er three.js i én HTML-fil, døren går i Bibliotekarens hus | retrieved | Romtråden 17.12 18:34Z; `ashen_arena/House/view.mjs` sender THREE inn til modulene |
| Romfilen finnes | **unavailable** | Planlagt sti `…/ParticleGenerator/prototypes/ashen_arena/Hologramrom/index.html`; venter på romtrådens G2 |
| Grensesnitt mellom rom og slag er avtalt | retrieved | Romtråden 18:34Z: `romslag.mjs`, `lagRomslag(THREE, scene, {kamera, sentrum, plattformRadius})`, `oppdater(dt, tid)` gir lysglimt eller null, `settNaerhet(0..1)`, `dispose()`; bare objekter utenfor radius 60; ingen egne tidtakere; ingen tekst; `?slag=0` slår av |
| Målestokk og himmel | retrieved | Meter, plattform r=12 i origo, gulv y=0 (three), himmelkuppel radius ca. 200. Slaget holdes innenfor 60–180 m |
| Blender 5.1.1 hodeløs virker | retrieved | Målt i dag: tre renders (`images/kilde/romslag_scene.py`) |
| Egen Blender-skill `haven-3d-blender` | **unavailable** | Romtråden skriver den etter sin G2 (`CellScaffold/.claude/skills/haven-3d-blender/`). Brukes når den finnes |
| Modellene i `/Volumes/Backup/3DPrint/Modeller` kan brukes | unavailable (lisens) | Lisenser ikke lest. Bare inspirasjon og lokale renders til de er lest |
| WCAG 2.3.1: høyst tre glimt per sekund | retrieved (kjent standard) | W3C WCAG 2.2, suksesskriterium 2.3.1 |

## 1. Formålstre

Rotformål: Studenten som står på plattformen kjenner at stedet er dyrebart og truet, uten at noe sier det. (Hører faglig under rommets rot `purpose://hologramrom-bibliotekaren.root`; den er ennå ikke i registeret, så forelderen her er `purpose://learn` som for rommet.)

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://hologramrom-bibliotekaren.romslag | Romslaget rundt rommet | purpose://learn | service | gui | Etter tre minutter på plattformen beskriver minst 4 av 5 testpersoner med egne ord at noen slåss om dette stedet og at kampen kommer nærmere, uten å ha sett et ord om det. Fasit skrives før prøven | test.romslag.opplevelse | candidate |
| purpose://hologramrom-bibliotekaren.romslag.naermere | Krigen kommer stadig nærmere | purpose://hologramrom-bibliotekaren.romslag | service | gui | Avstanden til slagets sentrum faller jevnt fra ca. 175 m til ca. 90 m i løpet av et besøk (forslag: 12 minutter), aldri innenfor 60 m. Med falsk klokke er avstanden aldri større enn ved forrige sekund | test.romslag.avstand-faller | candidate |
| purpose://hologramrom-bibliotekaren.romslag.skip | Skip i ulike størrelser | purpose://hologramrom-bibliotekaren.romslag | service | gui | To flåter med hver sin fargetone (varm oker/rust og stålblå) og minst tre størrelser: store skip (50–120 m), fregatter (8–15 m) og jagere (1–2 m). Fem personer skiller flåtene og de tre størrelsene uten forklaring | test.romslag.storrelser, test.romslag.flaater-skilles | candidate |
| purpose://hologramrom-bibliotekaren.romslag.vaapen | Stråler, prosjektiler og en sjelden stor bombe | purpose://hologramrom-bibliotekaren.romslag | service | gui | Strålevåpen (sammenhengende lysstreker), kinetiske våpen (salver av glødende prosjektiler) og en sjelden atom- eller antimateriebombe (stort glimt med sjokkring). Forslag: høyst én stor bombe per 90 s, og skip går av og til i stykker. En simulert kjøring på 12 min logger alle tre våpentyper og antall store bomber innenfor grensen | test.romslag.vaapentyper | candidate |
| purpose://hologramrom-bibliotekaren.romslag.om-stedet | De slåss om akkurat dette stedet | purpose://hologramrom-bibliotekaren.romslag | service | gui | Flåtene holder seg rundt plattformen og presser mot den, i stedet for å passere forbi: banene til jagere og store skip peker mot plattformen innenfor 30° mer enn halve tiden, og mot slutten brekker et stort skip rett utenfor rommet | test.romslag.baner-mot-stedet | candidate |
| purpose://hologramrom-bibliotekaren.romslag.stil | Moebius- og Giménez-stil på skip og folk | purpose://hologramrom-bibliotekaren.romslag | service | gui | Skip og folk har Moebius/Giménez-preg: lagdelte, detaljrike skrog med patina, rør og tårn; folk som lange, slanke skikkelser i tung drakt med kappe, hjelmkam og lange våpen; blekklinjer og flate, varme farger. Kjetil sier ja på bildene, og Codex vurderer hvert nytt skip og hver ny figur mot de to stilreferansene før det tas inn | test.romslag.stil | candidate |
| purpose://hologramrom-bibliotekaren.romslag.folk | Folk i kampen | purpose://hologramrom-bibliotekaren.romslag | service | gui | Det finnes folk som kan sees: marinesoldater på dekk ved opplyste hangaråpninger, noen ute i rommet med livliner og dyser, og silhuetter bak opplyste vinduer. Uten kikkert er de for små til å skilles. Med kikkerten ser studenten minst tre slike steder i et besøk | test.romslag.folk-synlige | candidate |
| purpose://hologramrom-bibliotekaren.romslag.kikkert | Kikkert ved rekkverket | purpose://hologramrom-bibliotekaren.romslag | service | gui | En kikkert av messing på svart marmorfot står ved rekkverket. Klikk eller Enter på den gir utsikt gjennom kikkerten (8–10× forstørrelse, dobbel sirkel), og studenten styrer den med mus eller piltaster. Esc eller nytt klikk går tilbake til plattformen innen 0,5 s, og kameraet er nøyaktig likt før og etter. Enter og Esc virker uten mus; med prefers-reduced-motion er overgangen et klipp, ikke en zoom. Den har ingen tekst. Rommet plasserer modellen (x=2.6, z=-10.55 i three) og tar imot klikk og taster; slaget leverer modellen og `kikkertVisning(kamera, retning)` med `{start(), oppdater(dt), stopp()}` drevet av rommets animasjonsløkke | test.romslag.kikkert-inn-ut, test.romslag.kikkert-tastatur | candidate |
| purpose://hologramrom-bibliotekaren.romslag.vrak | Vrakrester driver forbi | purpose://hologramrom-bibliotekaren.romslag | service | gui | Av og til (forslag: hvert 20.–60. sekund, oftere jo nærmere slaget er) driver roterende vrakrester i ulik størrelse og form forbi: skrogplater, brukne ribber, motorringer, kabler, en avrevet antenne. Ingen to vrak i en kjøring er like, de roterer om sin egen akse og holder seg utenfor 60 m | test.romslag.vrak | candidate |
| purpose://hologramrom-bibliotekaren.romslag.ingen-ord | Ikke ett ord om meningen | purpose://hologramrom-bibliotekaren.romslag | service | gui | Modulen legger ikke til en eneste tekstnode, etikett, tittel eller lyd med ord. DOM-en er lik før og etter at slaget lastes, og ingen streng i modulen vises for brukeren | test.romslag.ingen-tekst | candidate |
| purpose://hologramrom-bibliotekaren.romslag.trygt-lys | Trygt for øynene | purpose://hologramrom-bibliotekaren.romslag | service | gui | Høyst tre glimt per sekund (WCAG 2.3.1), målt på et opptak av den mest intense minutten. Med prefers-reduced-motion: ingen store glimt og roligere bevegelse | test.romslag.glimt, test.romslag.redusert-bevegelse | candidate |
| purpose://hologramrom-bibliotekaren.romslag.rommet-virker | Rommet virker like godt | purpose://hologramrom-bibliotekaren.romslag | service | gui | Slaget dekker ikke hologrammet eller kontrollpanelet sett fra plattformen, rommet holder minst 50 bilder per sekund med slaget på studentenes type Mac, og `?slag=0` gir rommet uten slag | test.romslag.fps, test.romslag.av-paa | candidate |
| purpose://hologramrom-bibliotekaren.romslag.modul | Et lag rommet laster | purpose://hologramrom-bibliotekaren.romslag | service | gui | `romslag.mjs` følger det avtalte grensesnittet, bruker rommets THREE og drives bare av rommets egen animasjonsløkke: 0 egne tidtakere (ingen setInterval/setTimeout), 0 oppvåkninger når fanen er skjult | test.romslag.grensesnitt, test.romslag.ingen-polling | candidate |
| purpose://hologramrom-bibliotekaren.romslag.modeller | Skipene er laget i Blender | purpose://hologramrom-bibliotekaren.romslag | service | gui | Skipene er glTF fra Blender, laget med `haven-3d-blender`, i Moebius/Giménez-stil (lagdelte skrog, mange detaljer, blekklinjer). Modeller fra Backup-disken brukes bare som inspirasjon til lisensen er lest | test.romslag.gltf-kilde, test.verktoy.modell-lisens | candidate |

### 1b. Hvert bladformål forklart kort

- **nærmere:** slaget bygges som om det er langt unna (små skip, blek luft), og skaleres inn i sonen 60–180 m som rommets himmelkuppel gir plass til. Avstanden er én verdi rommet kan styre med `settNaerhet`.
- **om stedet:** følelsen av at kampen gjelder *dette* stedet kommer fra retningen, ikke fra ord: flåtene står rundt plattformen og presser mot den.
- **ingen ord:** gjelder også sidetittel, alt-tekst og konsollmeldinger som kan nå brukeren.
- **trygt lys:** de store bombene er det mest intense i hele rommet. Grensen gjelder hele rommet, ikke bare slaget, så rommet og slaget deler måling.
- **stil og folk:** Kjetil, 18:43Z: «Husk Moebius Gimenez stil på romskip og eventuelle marines eller andre folk. Lag også en kikkert hvor man kan se på i større detalj.» Folkene er laget for å bli sett i kikkerten.
- **kikkert:** står på plattformen, altså i rommets sone (innenfor 60 m). Rommet plasserer modellen og tar imot klikket; slaget leverer modellen og utsikten (`kikkertVisning(kamera, retning)`), avtales med romtråden.
- **Butler:** slaget legger ikke til en flate. Butler-inngangen eies av rommet (en inngang per flate, krav 2026-11-06).

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke et spill: studenten styrer ikke skipene og kan ikke skyte.
- Ikke tekst, historie eller forklaring i noen form.
- Ikke en kobling til rommets gåte i skive 1 (se spørsmål 1).
- Ikke publisering av nedlastede modeller før lisensen er lest.
- Ingen polling: alt drives av rommets requestAnimationFrame.

| Kapabilitet | Kilde | Avgrensning | Må virke før test? |
|---|---|---|---|
| Romfilen med animasjonsløkke og THREE | romtråden (etter deres G2) | Finnes ikke ennå | ja |
| Lys på plattformen ved glimt | romtråden | Rommet eier lyset; slaget leverer bare glimtet | nei |
| `haven-3d-blender` | romtråden (etter deres G2) | Finnes ikke ennå; til da brukes skriptet i `images/kilde/` | ja for modellene |
| Blender 5.1.1 | `/Applications/Blender.app` | Byggefiler på `/Volumes/HavenBygg2/romslaget-20261217/` | ja |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Ved ankomst: slaget langt unna over horisonten, små skip, tynne stråler | bilde (Blender) | `images/` | `images/romslag-fjernt-v1.png` | nei |
| Etter noen minutter: nærmere, flere skip, en antimateriebombe bak slaget | bilde | `images/` | `images/romslag-naermere-v1.png` | nei |
| Nærmest: store skip like over rekkverket, et skip som brekker, en atombombe ved horisonten | bilde | `images/` | `images/romslag-naert-v1.png` | nei |
| Kikkerten ved rekkverket, med slaget bak | bilde | `images/` | `images/romslag-kikkert-v1.png` | nei |
| Gjennom kikkerten: et stort skip nær, folk på dekk ved den opplyste hangaren og tre i rommet med livliner | bilde | `images/` | `images/romslag-kikkert-utsikt-v1.png` | nei |
| Slaget kjørende rundt rommet fra husets dør på en Mac | kjørende flate | bibliotekarens domene, sammen med rommet | — | nei |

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

## Lærdommer du må lese før dekomponering
- **lesson.text-ux-is-not-design** (2026-05-06, major): Kjetil forventet en helt annen flate enn den som ble vist; den tekstlige UX-beskrivelsen var godkjent, bildet var det ikke.
    - forebygging: Rendret bilde (Porthole-preview eller mockup) godkjennes før implementering; bildet er akseptansereferanse.
- **lesson.parity-was-correctness-not-decoration** (2026-05-06, major): Parity-audit mellom Porthole og Binding viste at problemet ikke var manglende dekorasjon, men produktkorrekthet (feil oppførsel).
    - forebygging: Akseptanse sammenligner både bilde og oppførsel (knapper trigger keypaths, felt tar input) — begge i ACCEPT.md.
- **lesson.surface-load-alias-miss** (2026-08-24, blocker): Flatelasting tok 46 541 ms (klientens 45 s-timeout) ved bom, 5 000 ms ved treff; målingen 10.08 målte en mislykket lasting.
    - forebygging: Mål lastetid tre ganger og sjekk logg for navnebom før en flate erklæres ferdig; aliaser må løses server-side eller ikke brukes.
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
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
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
| test.skeleton.no-unreachable-elements (gjelder ikke: ingen skjelettflate) | purpose://gui.ways-in-are-reachable | xcodebuild -only-testing:BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | purpose://gui.ways-in-are-reachable | Sammenlign §3-radene mot SkeletonReachabilityAudit.reachableActionKeypaths(skeleton). | ACCEPT.md#ways-in | venter |
| test.romslag.opplevelse | purpose://hologramrom-bibliotekaren.romslag | Fem personer, tre minutter på plattformen, så «hva skjer rundt deg?»; svar holdt mot fasit skrevet før | ACCEPT.md#opplevelse | venter |
| test.romslag.avstand-faller | …romslag.naermere | Node-test med falsk klokke: avstand per sekund i 12 min, aldri økende, aldri under 60 m | TESTRESULT.md#avstand | venter |
| test.romslag.storrelser | …romslag.skip | Tell skip per størrelsesklasse i scenen | TESTRESULT.md#storrelser | venter |
| test.romslag.flaater-skilles | …romslag.skip | Fem personer peker ut flåtene og størrelsene på et skjermbilde | ACCEPT.md#flaater | venter |
| test.romslag.vaapentyper | …romslag.vaapen | Simulert 12 min med fast frø: logg av våpenhendelser, store bomber ≤ 1 per 90 s | TESTRESULT.md#vaapen | venter |
| test.romslag.baner-mot-stedet | …romslag.om-stedet | Andel tid banene peker mot plattformen innen 30°, > 50 % | TESTRESULT.md#baner | venter |
| test.romslag.ingen-tekst | …romslag.ingen-ord | DOM-diff før/etter lasting = 0 noder; gjennomgang av strenger i modulen | TESTRESULT.md#ingen-tekst | venter |
| test.romslag.glimt | …romslag.trygt-lys | Opptak av mest intense minutt, luminansanalyse: ≤ 3 glimt/s | TESTRESULT.md#glimt | venter |
| test.romslag.redusert-bevegelse | …romslag.trygt-lys | Samme opptak med prefers-reduced-motion: 0 store glimt | TESTRESULT.md#glimt | venter |
| test.romslag.fps | …romslag.rommet-virker | Bilder/s med og uten slag på Mac, tre målinger | TESTRESULT.md#fps | venter |
| test.romslag.av-paa | …romslag.rommet-virker | `?slag=0` gir 0 slagobjekter i scenen | TESTRESULT.md#av-paa | venter |
| test.romslag.grensesnitt | …romslag.modul | Rommets kall mot `lagRomslag`/`oppdater`/`dispose` i en enhetstest | TESTRESULT.md#grensesnitt | venter |
| test.romslag.ingen-polling | …romslag.modul | `grep -nE 'setInterval|setTimeout|requestAnimationFrame'` i modulen = 0 treff; 0 oppvåkninger med skjult fane | TESTRESULT.md#polling | venter |
| test.romslag.stil | …romslag.stil | Kjetils ja på bildene; Codex' stilvurdering per ny modell lagret i panel/ | ACCEPT.md#stil | venter |
| test.romslag.folk-synlige | …romslag.folk | Gjennom kikkerten i et opptak av et besøk: tell steder med folk, minst tre | ACCEPT.md#folk | venter |
| test.romslag.kikkert-inn-ut | …romslag.kikkert | Playwright: klikk på kikkerten gir kikkertvisning, Esc gir plattformen tilbake innen 0,5 s, kameraets posisjon, rotasjon og brennvidde lik før og etter | TESTRESULT.md#kikkert | venter |
| test.romslag.kikkert-tastatur | …romslag.kikkert | Bare tastatur: Tab til kikkerten, Enter, piltaster, Esc | TESTRESULT.md#kikkert | venter |
| test.romslag.vrak | …romslag.vrak | Simulert 12 min: antall vrak, ulike former (hash av geometri), rotasjon > 0, minste avstand ≥ 60 m | TESTRESULT.md#vrak | venter |
| test.romslag.gltf-kilde | …romslag.modeller | Hver glTF har Blender-kildefil og skript i repoet | ACCEPT.md#modeller | venter |

## 6. Åpne spørsmål til Kjetil

1. **Gåten og slaget.** Skal slaget i en senere skive trekke seg litt tilbake når studenten løser noe i rommet (for eksempel romoppgaven i rotformålet), og komme nærmere igjen ellers? Anbefaling: ja, i skive 2; skive 1 er bare tid.
2. **Hvor lenge og hvor nært.** Forslag: 12 minutter fra fjernt til nærmest, deretter fortsetter kampen på nærmeste avstand; nytt besøk starter fjernt. Slaget kommer aldri innenfor 60 m.
3. **Lyd.** Fjern dur og smell (uten ord), av som standard med én knapp i rommet? Anbefaling: ja, av som standard.
4. **Himmelen.** Skal himmelen dempes og bli varmere når slaget kommer nær? Rommet eier himmelen, så det blir et forslag til romtråden. Anbefaling: ja, svakt. **Svar 20:00Z: «Ja demp.»** Romtråden demper ut fra `settNaerhet`.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-17 | Opprettet | Claude |
| 1 | 2026-12-17 | Formålstre, avgrensning, forventningskontrakt, tre Blender-bilder v1 | Claude |
| 3 | 2026-12-17 | Kjetils 20:00Z: vrakrester som nytt bladformål; himmeldemping ja; referansebilder for skipsdesign | Claude |
| 2 | 2026-12-17 | Kjetils 18:43Z: stil, folk og kikkert som tre nye bladformål; to bilder (kikkerten, utsikten) | Claude |
