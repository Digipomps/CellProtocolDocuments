# Formålsspesifikasjon — Min Palazzo speiler meg, og Sicilia kan fordypes

Oppgavemappe: `PDD_palazzo-tilpasset-fordypning_2026-12-14` · Opprettet 2026-12-14 · Iterasjon 2 · G1 godkjent 2026-12-14 15:14Z (iter. 1) og 22:43Z (iter. 2) · hd: registreres etter merge (hd leser PDD fra CPD main)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 2026-12-14 15:03Z, i prosjektet PalazzoComunaleScaffold:

> Vi må ha med at egne innstillinger er gjenspeilet i Min Palazzo side. Når man har lært det grunnleggende kan det være interresant å få vite mer detaljer. Det kan være at vi burde bygge er RAD eller i det minste kontekst for mer viten om Sicilia, maten, vinen og kulturen der.  Er sikkert masse offentlig tilgjengelig viten.

Kjetil, 2026-12-14 22:11Z, i prosjektchatten, om valg 2:

> Hvordan huset vet at du kan det grunnleggende: Huset kan spørre gjestens entitet om preferanser for palazzo. Gjesten må godta forespørselen for at huset skal få lese. Huset bør spørre om å få godkjenning til disse spørringene når gjesten første gang knytter sin entitet til Palazzo. Og det kan ha vilkåret at gjesten må være aktivt inne på Palazzo eller fysisk på palazzo. Huset bør sikre seg spørring etter telefonnummer eller epost for gjester som har bordbestilling eller som har vært det mye.

Lesning av den (min): nivået er fortsatt det gjesten selv sier (2A står); det nye er at **huset kan lese** interesser, unngå og nivå, med gjestens ja gitt ved første tilknytning, og bare mens hun er aktiv hos Palazzo eller fysisk der. Siste setning (spørring etter telefon eller e-post) leses som en egen sak, se §2 og §6.

Lesning (min, ikke Kjetils ord): «RAD» leses som RAG (oppslag i en kildesamling som et svar bygges på). «Egne innstillinger» leses som det gjesten selv har sagt i sin entitet: interesser, det hun vil unngå, formål, og (nytt) hvor mye hun kan om et emne. Spørsmål 1 og 2 i §6 avgjør lesningen.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Min Palazzo finnes som side | retrieved: `/visitt` i PalazzoScaffold, tegnet av Palazzos egen tegner (`Public/js/palazzo-visitt.js`), data fra `GET /visitt/flate` og handlinger på `POST /visitt/handling` | PZ origin/main 7ddebdb `Sources/App/Controllers/PalazzoWebVisitRoutes.swift` |
| Gjestens interesser og det hun vil unngå finnes i hennes entitet | retrieved: `PalazzoEntityCell` svarer `interests` og `avoid` fra signalgrafen (`signalGraph.labels()`, `labels(negative: true)`) | PZ `Sources/App/Cells/PalazzoEntityCell.swift:1691–1693` |
| Innstillingene vises allerede på Min Palazzo | **ikke vist**: gjesteskjelettet har seksjonene «Palazzo husker» (treff mot menyen), «Delt med Palazzo», «Din egen entitet», «Hvem kan spørre», men ingen seksjon som lister interessene/unngå-lista slik gjesten selv kan se og endre dem. Lest i kode, ikke målt på staging | PZ `Sources/App/Skeleton/PalazzoGuestConfigurationFactory.swift` |
| «Fra Sicilia» kan tilpasses | retrieved: seksjonen viser alle artiklene i `house.articles` i fast rekkefølge, uten hensyn til gjestens interesser. Åtte artikler i frøet (`artikler_v1.json`), ett nivå per artikkel (`title`, `subtitle`, `detail`, `region`, `origin`, `tags`) | PZ `PalazzoArticleModels.swift`, `Tests/AppTests/Fixtures/artikler_v1.json` |
| «Når man har lært det grunnleggende» kan måles | **contradicted av gjeldende formål**: `purpose://palazzo-sicilia.no-reading-surveillance` (G1 07.09) forbyr post, event eller telling per gjest av hvilke artikler som er åpnet. Systemet kan derfor ikke selv slutte at hun har lært noe av lesing. Det hun *sier* (en innstilling eller «jeg kan dette») er tillatt | `Deliverables/PDD_palazzo-sicilia-artikler_2026-09-07/FORMAALSSPEC.md` linje 35 |
| Huset kan be om innsyn og få signert avtale med vilkår | retrieved: `PalazzoAccessContractCell` lager `Agreement` med vilkår (`LookupCondition`) og godkjenner automatisk når vilkåret holder, ellers legges en samtykkeforespørsel i gjestens entitet med «Godkjenn denne gangen / Godkjenn alltid / Avslå»; `insight.*`-nøkler er avtalbare | PZ `Cells/PalazzoAccessContractCell.swift:1–30`, `Skeleton/PalazzoConsentConfigurationFactory.swift`, `Support/PalazzoScaffoldContract.swift` |
| Vilkåret «aktivt inne på Palazzo eller fysisk på Palazzo» | **unavailable som ferdig vilkår**: en aktiv /visitt-økt finnes (informasjonskapsel, 1 time); noe som registrerer at gjesten er fysisk i huset er ikke funnet i denne lesingen. Måles i AP0 | PZ `Controllers/PalazzoWebVisitRoutes.swift` |
| Huset finner gjestens entitet etter telefon eller e-post | **contradicted av gjeldende formål**: `purpose://palazzo.table.reserve` («Reservere bord uten at huset lagrer gjesten») og Kjetil 2.10 («all gjestens data ligger hos gjesten») | Book 23; `PDD_palazzo-formaalstilgang_2026-12-08/FORMAALSSPEC.md` §0 |
| Formål og interesser hentes inn med samtykke | retrieved (bygget, ikke i prod): HD-0606 tilgangsflyt, G1–G2 godkjent 08.12, CS 2d58ff9a7 | `Deliverables/PDD_palazzo-formaalstilgang_2026-12-08/STATUS.md` |
| Det finnes en kildetro oppslagscelle uten modell | retrieved: `CommonsLibrarianCell` (Kallimachos) i CS main, `ScaffoldKit/CommonsLibrarian/`, korpus som git-øyeblikksbilde med kildemanifest (`include` med `audience`), persona «source-faithful», korpusrot fra `HAVEN_COMMONS_CORPUS_ROOT`. Korpuset i dag er HAVEN-dokumentasjon, ikke Sicilia | CS origin/main `Sources/ScaffoldKit/CommonsLibrarian/CommonsLibrarianCorpus.swift:75`, `CommonsLibrarianModels.swift:122` |
| Det finnes en Palazzo-kunnskapsbank | retrieved: Python-prototype fra 28.05 med kilder, påstander, regioner, viner og svarkonvolutt (`answer`, `citations`, `last_verified`, `audience`); ikke en celle, ikke koblet til Palazzo | `Deliverables/Palazzo_Concierge_Knowledge_Bank_2026-05-28/Implementation_Notes.md` |
| Bibliotekaren i Palazzo-samtalen | retrieved: HD-0631, CS 2361c731f, ukompilert per 10.12, bak HD-0596 | minne + PDD_palazzo-chat-skin-og-bibliotekar STATUS.md |
| «Masse offentlig tilgjengelig viten» | delvis: Wikipedia-tekst er CC BY-SA 4.0 (kreditering, og bearbeidet tekst må deles på samme vilkår); Wikidata CC0. EUs register for beskyttede navn (eAmbrosia: DOC/DOCG-viner, DOP-produkter) er offentlig, men gjenbruksvilkårene er **ikke funnet** i søket 14.12. Hver kilde lisensvurderes før den tas inn | websøk 14.12 (se §2) |
| Modell kan få kontekst | recalled: husets modell/Concierge finnes med vakt (HD-0077-lærdommene). Om en modell faktisk kalles i prod er ikke sjekket her: «satt opp, ikke kalt» til det er målt | — |

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://palazzo-tilpasset-fordypning.root | Min Palazzo speiler meg, og Sicilia kan fordypes | purpose://palazzo.articles.build-interest | domain | palazzo | En innlogget gjest ser på Min Palazzo det hun selv har sagt om seg (interesser, unngå, nivå), og «Fra Sicilia» følger det: mer av det hun liker, mer detaljert der hun sier hun kan det grunnleggende, med kilde på alt som ikke er husets eget. | test.fordyp.e2e | candidate |
| purpose://palazzo-tilpasset-fordypning.settings-visible | Mine innstillinger vises der jeg er | purpose://palazzo-tilpasset-fordypning.root | domain | palazzo | Seksjonen «Dine innstillinger» på Min Palazzo lister interessene og unngå-lista fra gjestens egen `PalazzoEntityCell`, og nivået per emne (Sicilia, mat, vin, kultur). Tom tilstand sier hva hun kan gjøre. Ingen kopi i klienten: verdiene leses fra cellen ved hver tegning. | test.fordyp.settings-render | candidate |
| purpose://palazzo-tilpasset-fordypning.settings-editable | Jeg kan endre dem der | purpose://palazzo-tilpasset-fordypning.settings-visible | domain | palazzo | Gjesten kan legge til og fjerne en interesse, flytte noe til «unngå» og sette nivå per emne direkte i seksjonen. Endringen skrives til hennes entitet (signert av henne) og vises i svaret på handlingen, uten omlasting og uten polling. | test.fordyp.settings-roundtrip | candidate |
| purpose://palazzo-tilpasset-fordypning.level-is-self-declared | Nivået er det jeg sier, ikke noe huset gjetter | purpose://palazzo-tilpasset-fordypning.root | domain | palazzo | Nivå («nytt for meg», «kan det grunnleggende», «vil ha detaljer») settes bare av gjesten selv: i innstillingene eller med «Jeg kan dette, vis mer» på en artikkel. Ingen avledning fra lesing. Arver `purpose://palazzo-sicilia.no-reading-surveillance`. | test.fordyp.no-tracking | candidate |
| purpose://palazzo-tilpasset-fordypning.feed-follows-settings | «Fra Sicilia» følger innstillingene | purpose://palazzo-tilpasset-fordypning.root | domain | palazzo | Artikler med tagger hun har som interesse kommer først; artikler med tagger på unngå-lista vises ikke (med en linje «N skjult etter dine innstillinger» og en vei til å se dem). Uten innstillinger: dagens rekkefølge. | test.fordyp.order | candidate |
| purpose://palazzo-tilpasset-fordypning.deeper-on-request | Mer detaljer når jeg kan det grunnleggende | purpose://palazzo-tilpasset-fordypning.feed-follows-settings | domain | palazzo | For emner der nivået er «kan det grunnleggende» eller høyere, viser artikkelen en del «Mer om dette» med 2–4 fordypningsavsnitt hentet fra kildesamlingen; ellers en knapp «Jeg kan dette, vis mer». | test.fordyp.deeper | candidate |
| purpose://palazzo-tilpasset-fordypning.sources-public-licensed | En kildesamling om Sicilia med lov til bruk | purpose://palazzo-tilpasset-fordypning.root | commons | palazzo | En kuratert samling av offentlige kilder om Sicilia, maten, vinen og kulturen, der hver kilde har adresse, lisens, hentedato og hva lisensen krever (kreditering, del-på-samme-vilkår). En kilde uten avklart lisens tas ikke inn. | test.fordyp.license-manifest | candidate |
| purpose://palazzo-tilpasset-fordypning.cited-or-silent | Kilde på alt, eller «det vet vi ikke» | purpose://palazzo-tilpasset-fordypning.sources-public-licensed | domain | palazzo | Hvert fordypningsavsnitt viser kilde og lisens (lenke). Finnes ikke treff i samlingen, står det at huset ikke har mer om dette ennå, aldri en oppdiktet tekst. Husets egne artikler merkes som husets. | test.fordyp.citations | candidate |
| purpose://palazzo-tilpasset-fordypning.reuse-librarian | Oppslaget er en celle vi har | purpose://palazzo-tilpasset-fordypning.sources-public-licensed | service | palazzo | Oppslaget i kildesamlingen gjøres av en eksisterende kildetro celle (CommonsLibrarianCell med et eget Sicilia-manifest, eller kunnskapsbank-prototypen gjort til celle; valget i §6), ikke ny logikk i Palazzo-klienten. | test.fordyp.cell-boundary | candidate |
| purpose://palazzo-tilpasset-fordypning.house-asks-at-first-link | Huset spør én gang, når jeg kobler meg til | purpose://palazzo-tilpasset-fordypning.root | domain | palazzo | Første gang gjesten knytter entiteten sin til Palazzo, får hun én forespørsel om at huset kan lese interesser, unngå og nivå. Hun kan godkjenne denne gangen, godkjenne alltid eller avslå. Svaret blir en signert avtale i hennes entitet (eksisterende samtykkeflyt, ikke ny). Avslår hun, spørres hun ikke igjen ved neste besøk. | test.fordyp.first-link-consent | candidate |
| purpose://palazzo-tilpasset-fordypning.house-reads-only-while-present | Huset leser bare mens jeg er der | purpose://palazzo-tilpasset-fordypning.house-asks-at-first-link | domain | palazzo | Avtalen har vilkåret at gjesten har en aktiv økt hos Palazzo eller er registrert til stede i huset. Utenfor vilkåret avvises husets lesing, også med «Godkjenn alltid». Uten avtale avvises den alltid. Ingen ny logg hos huset med gjest + artikkel. | test.fordyp.house-negative | candidate |
| purpose://palazzo-tilpasset-fordypning.house-share-visible | Jeg ser hva huset har fått | purpose://palazzo-tilpasset-fordypning.house-asks-at-first-link | domain | palazzo | «Delt med Palazzo» viser innstillingene huset kan lese, vilkåret og når de ble godkjent, med «Trekk tilbake». Etter tilbaketrekking avvises neste lesing. | test.fordyp.share-revoke | candidate |
| purpose://gui.butler-access-on-every-surface | Butler nås fra flaten | purpose://palazzo-tilpasset-fordypning.root | gui | palazzo | Min Palazzo har fortsatt én virkende vei til Butler; de nye delene legger ikke til en ny. | test.gui.butler-access | active |

Utenfor treet (på «neste»-lista, §2): at huset finner gjestens entitet etter telefonnummer eller e-post (egen PDD anbefalt, se §6), spørsmål i fritekst til husets modell eller bibliotekaren om Sicilia (RAG i samtalen), anbefaling av retter fra fordypning, flere språk.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke en chat om Sicilia i denne skiven. Fordypningen kommer som tekst på artikkelen. RAG i den private samtalen er neste skive, og bygger på samme kildesamling (anbefaling i §6).
- Ikke at huset lærer hva gjesten har lest. Ingen lesestatistikk.
- Ikke oppslag etter telefon eller e-post i denne skiven. Det strider mot to gjeldende formål (§0) og bør avgjøres i en egen PDD.
- Ikke modelltekst i første skive, med mindre Kjetil velger det i §6: utdrag fra kilden vises ordrett med kreditering. Det unngår både oppdiktning og spørsmålet om bearbeidet CC BY-SA-tekst.
- Ikke en ny side. Min Palazzo får én ny seksjon og «Fra Sicilia» endres.
- Ikke «Mine arrangementer» på samme side; den bygges i tråden «Revider PalazzoScaffold mot prodklar pilot» (PDD_palazzo-mine-arrangementer_2026-12-14). Denne PDD-en rører ikke den seksjonen og tar plass under «Fra Sicilia».

Kapabiliteter og avhengigheter:
| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| `PalazzoEntityCell` interests/avoid | PZ `Cells/PalazzoEntityCell.swift:1691` | har ikke nivå per emne; skriving av interesse fra Min Palazzo er ikke målt | ja: måles før G2 (les og skriv som testgjest på staging) |
| Min Palazzo-tegneren | PZ `Public/js/palazzo-visitt.js` | egen tegner, ikke skeleton-runtime; hva den kan tegne (Picker? segmentvalg?) må leses før G1-GUI | ja |
| Artikkelmodellen | PZ `Models/PalazzoArticleModels.swift` | ett nivå per artikkel; emne-felt mangler (tagger finnes) | nei, utvides i skiven |
| Kildetro oppslagscelle | CS `ScaffoldKit/CommonsLibrarian/` | korpus er git-øyeblikksbilde av CPD; Sicilia-korpus finnes ikke; kjører i CS, ikke i PZ | ja: må nås fra PZ (bro) eller kjøres i PZ, avgjøres i PLAN |
| Kunnskapsbank-prototype | `Deliverables/Palazzo_Concierge_Knowledge_Bank_2026-05-28/` (Python) | ikke celle, ikke koblet | alternativ |
| Samtykkeflyt i PZ (avtaler med vilkår) | `Cells/PalazzoAccessContractCell.swift` | finnes; ny nøkkel og nytt vilkår kreves | ja |
| Tilstede-vilkår | ikke funnet | aktiv /visitt-økt finnes; fysisk tilstede må måles (AP0) | ja |
| Samtykkeflyt HD-0606 (Perspective i CS) | `PDD_palazzo-formaalstilgang_2026-12-08` | ikke i prod per 14.12; gjelder formål i Butler, ikke Palazzo-innstillinger | nei |
| Lisens per kilde | Wikipedia CC BY-SA 4.0; Wikidata CC0; eAmbrosia vilkår ikke funnet | må avklares per kilde | ja |
| Regel C (én skive i flyt per produkt) | rot-CLAUDE.md | Palazzo har skiver i flyt (mine-arrangementer, etterinnlegg, HD-0603) | bygging starter først når forrige Palazzo-skive er på staging eller stoppet; G1/G1-GUI/G2 kan gjøres nå |

Lisenskilder sjekket 14.12: [Wikipedia flytter til CC 4.0](https://creativecommons.org/2023/06/29/wikipedia-moves-to-cc-4-0-licenses/), [Wikimedia vilkår, CC 4.0 FAQ](https://meta.wikimedia.org/wiki/Terms_of_use/Creative_Commons_4.0/FAQ), [EU GI-registrene](https://agriculture.ec.europa.eu/farming/geographical-indications-and-quality-schemes/geographical-indications-registers_en).

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Min Palazzo, «Dine innstillinger»: tom, fylt, mens hun endrer | bilde (G1-GUI) | `images/` | `images/innstillinger-{tom,fylt}-{mobil,skjerm}-v1.png` | nei |
| «Fra Sicilia» tilpasset: uten innstillinger, med interesser + skjulte, artikkel med «Mer om dette» og kilde, artikkel uten treff | bilde (G1-GUI) | `images/` | `images/sicilia-{standard,tilpasset}-*-v1.png`, `images/artikkel-{fordypning,vis-mer,ingen-treff}-*-v1.png` | nei |
| Samtykke ved første tilknytning | bilde (G1-GUI, iterasjon 2) | `images/` | `images/samtykke-foerste-gang-{mobil,skjerm}-v1.png` | nei |
| «Delt med Palazzo» med innstillingene | bilde (G1-GUI, iterasjon 2) | `images/` | `images/delt-med-palazzo-innstillinger-{mobil,skjerm}-v1.png` | nei |
| Kildemanifest for Sicilia med lisens per kilde | fil | `contract/kilder-sicilia.json` (utkast, 5 kilder, 1 uten avklart lisens) | — | nei |
| Tegneren tar knappetekst fra feltet | kodeendring | PZ `Public/js/palazzo-visitt.js` | `images/kilde/tegner-submitlabel.patch` | nei |
| Kjørende flate på staging, innlogget som syntetisk testpar | kjørende flate | staging `/visitt` | skjermbilder mot G1-GUI | nei |

## Tilknyttede formålspakker og lærdommer (auto fra purpose_dev.py lookup)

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
- purpose://benk.purpose-knowledge.proposals [candidate] — Forslag til Book 23 kan godkjennes og spores til innføring
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://copilot.request-status [candidate] — Se hvor forespørselen min står
- purpose://event.participant.onboarding [candidate] — Komme i gang som deltaker via Butler
- purpose://event.participant.own-interests [candidate] — Deltakeren styrer egne interesser og formål
- purpose://event.participation.onboarding [retired] — Kom i gang som deltaker på et arrangement
- purpose://event.session-discussion.chat [candidate] — Snakke om en sesjon med andre deltakere
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://grounding.runtime-purpose-ref [candidate] — Runtime-formål peker til kunnskapsbasen
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://human-agency.learn [candidate] — Personen lærer
- purpose://knowledge [active] — Knowledge and methodology
- purpose://palazzo.actor.own-entity [candidate] — Hver aktør eier sin egen Palazzo-entitet
- purpose://palazzo.articles.build-interest [candidate] — Artikler bygger gjestens egne interesser
- purpose://palazzo.guest.offer-from-own-interests [candidate] — Huset tilbyr noe som passer gjestens egne interesser
- purpose://publication.artwork.sell [candidate] — Selge eget verk med lisensbevis
- purpose://recommendation.from-own-interests [candidate] — anbefale fra egne interesser
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://test.acceptance.skeleton-purpose-coverage [candidate] — Hvert klikkbart element tjener flatens formål
- purpose://tool-library.open-licensed-game-content [candidate] — Spillinnhold med åpne lisenser
- purpose://value-and-commons [candidate] — Value and commons
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.fordyp.settings-render | purpose://palazzo-tilpasset-fordypning.settings-visible | Testgjest med 3 interesser og 1 unngå: seksjonen viser nøyaktig de fire fra `PalazzoEntityCell`; gjest uten noe: tom tilstand med vei inn. XCTest på fabrikk + render på staging | TESTRESULT.md#settings | venter |
| test.fordyp.settings-roundtrip | purpose://palazzo-tilpasset-fordypning.settings-editable | Legg til, fjern, flytt til unngå, sett nivå via `/visitt/handling`; les cellen etterpå; ingen timer/polling i `palazzo-visitt.js` (grep `setInterval`/`setTimeout`-løkker) | TESTRESULT.md#roundtrip | venter |
| test.fordyp.no-tracking | purpose://palazzo-tilpasset-fordypning.level-is-self-declared | Åpne fem artikler som gjest: nivå uendret, `entity.records` uendret, ingen event med gjest-id + artikkel-id (som test.sicilia.no-tracking) | TESTRESULT.md#no-tracking | venter |
| test.fordyp.order | purpose://palazzo-tilpasset-fordypning.feed-follows-settings | Interesse «vin»: vinartikler først; unngå «fritert»: arancini skjult og telt i linja; uten innstillinger: dagens rekkefølge byte-likt | TESTRESULT.md#order | venter |
| test.fordyp.deeper | purpose://palazzo-tilpasset-fordypning.deeper-on-request | Nivå «nytt»: knapp, ingen fordypning; «kan det grunnleggende»: 2–4 avsnitt; «Jeg kan dette» setter nivå og viser avsnittene i svaret | TESTRESULT.md#deeper | venter |
| test.fordyp.license-manifest | purpose://palazzo-tilpasset-fordypning.sources-public-licensed | Validator: hver kilde har url, lisens, hentedato, krav; kilde uten lisens avvises (negativ fixture) | TESTRESULT.md#license | venter |
| test.fordyp.citations | purpose://palazzo-tilpasset-fordypning.cited-or-silent | Hvert vist avsnitt har kilde+lisens som finnes i manifestet; emne uten treff gir «ikke mer ennå»; 20 spørsmål skrevet av en annen enn forfatteren gir null tekst uten kilde | TESTRESULT.md#citations | venter |
| test.fordyp.cell-boundary | purpose://palazzo-tilpasset-fordypning.reuse-librarian | Inspeksjon: oppslaget går gjennom cellen (Explore-keypath), ingen kildetekst i PZ-klienten | ACCEPT.md#cell | venter |
| test.fordyp.first-link-consent | purpose://palazzo-tilpasset-fordypning.house-asks-at-first-link | Ny testgjest knytter seg til: nøyaktig én forespørsel med de tre nøklene; «Avslå» gir ingen ny forespørsel ved neste innlogging; «Godkjenn alltid» gir signert avtale i gjestens entitet | TESTRESULT.md#first-link | venter |
| test.fordyp.house-negative | purpose://palazzo-tilpasset-fordypning.house-reads-only-while-present | Huset leser nivå/interesser: uten avtale avvist; med avtale og aktiv økt godtatt; med avtale uten økt og uten tilstede avvist (kastet `denied` godtas, tilstand lest etterpå) | TESTRESULT.md#auth | venter |
| test.fordyp.share-revoke | purpose://palazzo-tilpasset-fordypning.house-share-visible | «Delt med Palazzo» viser raden; «Trekk tilbake» → neste lesing avvist | TESTRESULT.md#revoke | venter |
| test.gui.butler-access | purpose://gui.butler-access-on-every-surface | Én virkende Butler-inngang på Min Palazzo før og etter | ACCEPT.md#butler | venter |
| test.fordyp.e2e | purpose://palazzo-tilpasset-fordypning.root | Syntetisk testpar på staging: sett interesse og nivå, se «Fra Sicilia» endre seg, åpne fordypning med kilde, logg ut og inn: alt står | TESTRESULT.md#e2e | venter |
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

1. **Hva er «egne innstillinger»?** A (anbefalt): interesser, unngå-liste og nytt nivå per emne (Sicilia, mat, vin, kultur). B: i tillegg formålene fra tilgangsflyten (HD-0606) når den er i prod.
2. **Hvordan vet huset at du «har lært det grunnleggende»?** Gjeldende formål forbyr å registrere lesing. A (anbefalt): du sier det selv, i innstillingene eller med «Jeg kan dette, vis mer». B: oppheve forbudet for egen lesing lagret bare i gjestens entitet (krever at du endrer et godkjent formål).
3. **Første skive: tekst på artikkelen eller samtale?** A (anbefalt): «Mer om dette» på artikkelen med ordrette kildeutdrag; RAG i den private samtalen som neste skive på samme kildesamling. B: begge i én skive.
4. **Modell eller ikke i første skive?** A (anbefalt): ingen modell, utdrag vises ordrett med kreditering. B: modell skriver om fra kildene gjennom husets vakt (da gjelder del-på-samme-vilkår for Wikipedia-tekst, og vakt-lærdommene).
5. **Hvilken celle gjør oppslaget?** A (anbefalt): CommonsLibrarianCell med et eget Sicilia-manifest (finnes, kildetro, uten modell). B: kunnskapsbank-prototypen fra mai gjøres til celle i PalazzoScaffold.

**Svar 2026-12-14 15:14Z (Kjetil: «G1, alle A»):** 1A, 2A, 3A, 4A, 5A.

**Spørsmål i iterasjon 2:**

6. **Hva betyr «fysisk på Palazzo»?** A (anbefalt): huset har registrert at gjesten er kommet i dag (bordbestilling for i dag markert ankommet av kelneren); hvis det ikke finnes, gjelder bare aktiv økt til det er bygget. B: gjesten skanner en QR-kode ved bordet.
7. **Oppslag etter telefon eller e-post:** A (anbefalt): egen PDD, fordi det strider mot «Reservere bord uten at huset lagrer gjesten» og «all gjestens data ligger hos gjesten», og trenger en egen avveining (lagres et nummer hos huset, eller spør huset HAVEN?). B: ta det inn i denne skiven.

**Svar 2026-12-14 22:43Z:** «G1, G1-GUI og G2 - og ja til staging». Spørsmål 6 og 7: A og A legges til grunn (PLAN beslutningspakke; ikke nevnt uttrykkelig).

## 7. Revisjonslogg

| Iterasjon | Dato | Endring |
|---|---|---|
| 1 | 2026-12-14 | Første tre fra Kjetils melding 15:03Z; brief-audit mot PZ 7ddebdb og CS main; fem spørsmål |
| 2 | 2026-12-14 | Kjetil 22:11Z: huset spør ved første tilknytning og leser med vilkår. `house-sees-nothing-new` erstattet av tre formål; to nye bilder; spørsmål 6–7 |
