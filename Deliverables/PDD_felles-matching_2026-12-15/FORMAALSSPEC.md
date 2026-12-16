# Formålsspesifikasjon — felles matching

Oppgavemappe: `PDD_felles-matching_2026-12-15` · Opprettet 2026-12-15 · Iterasjon 3 (G1 godkjent 2026-12-15, endringene godkjent med G2 samme dag)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

> Signalmatching er helt sentralt. Analyser om ConferenceScaffold formålene kan løses bedre i kombinasjon med signal matching. Forklar meg arkitekturen hans. Finn ut hva som er generell funksjonalitet som bør inn i CellProtocol.

(Kjetil, 2026-12-15 08:27Z.) Analysen ble levert samme morgen. På spørsmålet «Skal jeg skrive formål og mål (G1) for felles matching i CellProtocol, med møter på Arendalsuka som første prøve?» svarte Kjetil «1. ja» (08:34Z).

**Kort sagt:** En Arendalsuka-deltaker skal få foreslått møter som faktisk passer interessene. Regnestykket skal ligge ett sted, i CellProtocol, så andre produkter kan bruke det samme. Dagens regel byttes bare ut hvis den nye måles bedre. Måles den ikke bedre, blir resultatet en rapport og en retting av ordtreffene.

**Viktig:** Den felles matcheren alene vil trolig gi nesten samme rekkefølge som i dag. Den summerer temavekter på samme måte. For å skille de 40 møtene som står likt for «helse», må møtenes tittel eller beskrivelse også brukes.

| Påstand eller antatt kapabilitet | Audit | Kilde |
|---|---|---|
| ConferenceScaffold har fem egne poengregler: møter og personer i Arendalsuka, personer og agenda i den generelle konferansen, og temaforslag i profilen | retrieved | ConferenceScaffold 7351444: `ArendalsukaMatchingCell`, `ConferenceRecommendationCell`, `ConferenceAgendaCell`, `ArendalsukaProfileCell` |
| Pakken kaller ikke matcherne i CellBase | retrieved | Søk i `Sources` etter typenavnene, 0 treff |
| CellBase har en matcher for vektede interesser mot kandidater | retrieved | CellProtocol 107ff66, `InterestPurposeWeightedSum.swift` |
| CellBase har en matcher for fritekst mot mål, uten ordliste for temaene | retrieved | CellProtocol 107ff66, `TextSignalMatcher.swift`, `SignalMatchRanker.swift` |
| «KI» treffer 79 temaer i dag, og 40 av dem godtas ikke av ordregelen i CellBase | retrieved | `maaling/GRUNNLAG.md`. Regnet i Python, ikke kjørt i Swift |
| Ordregelen i CellBase treffer ikke «EUs» når interessen er «EU» | retrieved | samme måling, og `termMatchesToken` (ord under tre bokstaver må være helt like) |
| For «helse» har 40 møter samme toppoengsum, og 12 vises | retrieved | samme måling |
| Signalmatching er bedre enn enkel tekststatistikk | **ikke vist** | `Deliverables/PDD_formaalsregister-som-graf_2026-09-11/handoff/GRAF_OG_VEKTER.md`: ingen dokumentert fordel mot TF-IDF på oppgaver utenfor treningen. Andre data enn her |
| Arendalsuka-flaten «Arendalsuka Matches» virker på staging | **ikke undersøkt** | Bare forsiden `/arendalsuka` svarte 200 den 2026-12-15 |

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://felles-matching.root | Foreslå møter som passer interessene, med én felles matcher | purpose://recommendation.from-own-interests | protocol |  | En deltaker som har lagret interesser, får en liste med møter der flere passer enn i dag. Utregningen ligger i CellProtocol. Signal: alle bladformålene under er oppfylt på samme versjon. | test.fm.inngang | candidate |
| purpose://felles-matching.treffer-ordet | Treffe ordet, ikke bokstavene | purpose://felles-matching.root | protocol |  | En interesse treffer temaer som inneholder ordet eller en bøyning av det, og ikke ord som bare inneholder de samme bokstavene. Signal: «KI» treffer ikke «psykisk», og «EU» treffer «EUs». Butler svarer som før. | test.fm.ordliste | candidate |
| purpose://felles-matching.rekkefolge | Vise flere møter som passer | purpose://felles-matching.root | protocol |  | Blant de 12 viste møtene er andelen som passer, minst 10 prosentpoeng høyere enn med dagens regel, og minst like høy som med enkel tekststatistikk. Det samme gjelder de tre øverste. Signal: målt på interesseprofiler skrevet etter at løsningen er låst, av noen som ikke kjenner den. | test.fm.rekkefolge | candidate |
| purpose://felles-matching.forklart | Si hvorfor møtet er foreslått | purpose://felles-matching.root | protocol |  | Hvert forslag oppgir hvilken av deltakerens egne interesser som traff, og hvor: tema, tittel, stikkord eller beskrivelse. I dag står bare temaet. Signal: «Du har lagret KI. Møtet har temaet X» eller «Du har lagret KI. Ordet står i tittelen», og grunnen stemmer med utregningen. | test.fm.grunn | candidate |
| purpose://felles-matching.en-kjerne | Bruke samme utregning overalt | purpose://felles-matching.root | protocol |  | Møteforslagene i CellScaffold bruker funksjonen i CellBase og har ikke lenger egen poengregel. Kopien i ConferenceScaffold er ikke med i målet. Signal: samme inndata gir samme rekkefølge hver gang, også ved like poeng, og på Mac og Linux. | test.fm.en-kjerne | candidate |
| purpose://felles-matching.ingen-tilgang | Skal ikke: åpne noe fordi det passer | purpose://felles-matching.root | protocol |  | Forslagene inneholder bare møter som deltakeren også finner i programmet med egen innlogging. Signal: ingen forslag utenfor programlisten, og den som ikke har tilgang til programmet, får ingen forslag. | test.fm.ingen-tilgang | candidate |

Grensen på 10 prosentpoeng er et forslag. Den bygger ikke på en tidligere måling av møteforslag.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er i første skive:
- Forslag om personer. De deler opplysninger om andre og trenger sperrene for samtykke, kontekst og rettighet først.
- Sammenslåing av de to Perspective-cellene, gjensidig synlighet, kontaktens livsløp og flytting av relasjonsbroen.
- Temaforslag fra fritekst i profilen. Det krever en egen ordliste per tema.
- Ny eller endret utforming. De samme listene vises, med andre møter og grunner. Det gjelder både «Arendalsuka Matches» og filteret «For deg» i programmet, som henter samme liste.
- Møter som er holdt utenfor med vilje. 180 av de 263 møtene uten tema på staging foreslås fortsatt ikke. De andre 83 kan foreslås.
- Skjuling av enkeltmøter. Programmet åpnes eller stenges samlet i dag, og møtene har ikke noe eget felt for publisering.
- Bruk av en språkmodell når forslagene lages.
- Bruk av virkelige deltakeres interesser i målingen.
- Endringer i ConferenceScaffold. Kopien der beholder den gamle regelen til eieren av ConferenceScaffold og eieren av HD-0534 har sagt ja, og regelen må ikke følge med tilbake når koden flyttes.

«Neste»-liste, i denne rekkefølgen: sperrene rundt et treff, personforslag, fritekst i profilen.

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Vektet interessematcher | CellProtocol `Sources/CellBase/PurposeAndInterest/InterestPurposeWeightedSum.swift` | Krever at interessene allerede er koblet til felles referanser. Ikke målt på 2 246 møter. Svaret kan være ufullstendig når tidsfristen går ut; da skal flaten si det, ikke vise en halv liste som om den var hel | Ja, hastighet måles |
| Regelen for korte ord | CellProtocol `TextSignalMatcher.termMatchesToken` | Deles med Butler. Endringen for «EU» lages som et eget valg for møteforslag, så Butler svarer som før | Ja |
| Tittel og beskrivelse på møtene | Møteposten i `ArendalsukaEventAtlasModels.swift` | Brukes ikke i poengene i dag. Hvilket av dem som brukes, velges i G2 etter en prøve | Ja |
| Temaer koblet til møter | ConferenceScaffold `Resources/ArendalsukaTaxonomy` (790 temaer, 2 064 koblinger) | 190 av 2 246 møter i temalisten har ingen tema. På staging gjelder det 263 av 2 218. 480 temaer har bare ett møte. Temalisten på staging kan avvike, fordi en importert liste går foran | Ja, sjekkes før G2 |
| Deltakerens lagrede interesser | `ArendalsukaConnectionHubCell` via huben | Lagret som tekst uten vekt. Første skive kan derfor ikke veie hvor viktig en interesse er | Ja |
| Flaten «Arendalsuka Matches» | CellScaffold main, `ArendalsukaEventAtlasConfigurationFactory.swift` | Tilgangsstyrt. Ikke åpnet innlogget i denne økten | Ja, prøves før G2 |
| Vertsapp for ConferenceScaffold | HD-0534 (Codex) | Finnes ikke ennå. Første prøve må derfor skje i CellScaffold | Nei, hvis spørsmål 1 besvares med ja |
| Oppslag mot publisert program | `ArendalsukaMatchingCell.recommendedSessions` | Henter hele programmet når det er åpnet. Det finnes ikke noe vern per møte | Ja |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type (bilde / fil / testutdata / kjørende flate) | Hvor | Referanse (images/…-v1.png osv.) | Godkjent |
|---|---|---|---|---|
| Arendalsuka på staging: en testdeltaker med interessen «KI» ser høyst 12 forslag. Ingen skyldes ord som «psykisk», og hvert sier hvilken interesse som traff og hvor, for eksempel «Du har lagret KI. Møtet har temaet X» | kjørende flate | «Arendalsuka Matches» på staging | Skjermbilde før og etter i ACCEPT.md | nei |
| En tabell som sammenligner dagens regel, enkel tekststatistikk og den nye løsningen | testutdata | `maaling/RAPPORT.md` | `maaling/GRUNNLAG.md` | nei |
| Møter som ble bedre og dårligere, med navn på temaet | testutdata | `maaling/RAPPORT.md` | samme profiler i alle tre variantene | nei |
| Felles funksjon i CellBase med dokumentasjon | fil | CellProtocol `Sources/CellBase/PurposeAndInterest/` og `Documentation/` | testene i §5 | nei |

Oppnås ikke målet for rekkefølge, beholdes dagens rekkefølge. Da leveres rapporten og rettingen av ordtreff som et eget valg for Kjetil.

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
- **pkg.std.maal-formaalsforstaaelse** — Måle og forbedre formålsforståelse
    - purpose://measurement.gain-on-unseen-data: Rapporten viser før/etter både på holdout og på et uavhengig korpus skrevet etter frysing, med vunnet/tapt per melding.
        - test test.maal.holdout-urort [inspection]: Ingen endring begrunnes med en holdout-rad. → TESTRESULT.md#forstaaelse
        - test test.maal.uavhengig-korpus [measurement]: Frosset variant målt på nytt korpus fra nye skribenter. → TESTRESULT.md#uavhengig
    - purpose://measurement.production-path: Måleløpet går gjennom produksjonens funksjon, og den eksisterende CI-fasiten gir fullt treff i samme kjøring.
        - test test.maal.produksjonsvei [command]: Harnessen kaller produksjonens egen funksjon. → TESTRESULT.md#forstaaelse
        - test test.maal.tilregnelighet [command]: CI-fasiten scorer fullt i samme kjøring. → TESTRESULT.md#forstaaelse
    - purpose://measurement.honest-labels: Sølvfasit fra blind tolk og gullfasit fra dom der lokkeduene avsløres.
        - test test.maal.opake-id [inspection]: Tolkens innfiler har opake id-er. → TESTRESULT.md#fasit
        - test test.maal.lokkeduer [inspection]: Dommerrunden har lokkeduer og ble avslørt. → TESTRESULT.md#fasit
    - purpose://measurement.negatives-guarded: Negativer uten handling er rapportert for seg og er ikke lavere etter endringen.
        - test test.maal.negativer [measurement]: Negativer uten handling er ikke lavere enn før. → TESTRESULT.md#forstaaelse
    - artefakt maaling/ (port G3): Korpus, fasit, rapporter per variant (se Book 38).

## Lærdommer du må lese før dekomponering
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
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
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://contact.communication [draft] — Contact and communication
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://event.participant.onboarding [candidate] — Komme i gang som deltaker via Butler
- purpose://event.participation [draft] — Event participation
- purpose://event.privacy-preserving-networking [draft] — Privacy-preserving event networking
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://governance [active] — Governance
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://questionnaire.access.audit [active] — Questionnaire access audit
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.build | purpose://quality.build-and-regression | Prosjektets byggkommando (xcodebuild / swift build / pytest) — angis i PLAN.md. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Prosjektets testkommando; sammenlign antall tester før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Les diff; kryss av i ACCEPT.md. | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.cell.contract-fixtures | purpose://cell.contract-explicit | python3 checks/validate_contract.py | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | purpose://cell.authorization-honours-keypath | Tre enhetstester navngitt etter tilfellet. | TESTRESULT.md#auth | venter |
| test.cell.stub-scan | purpose://cell.no-empty-stubs | Søk i berørte filer; skriv listen i ACCEPT.md. | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | purpose://cells.dataflow-declared | Tabell kant→kontrakt i PLAN.md. | PLAN.md#dataflow | venter |
| test.cells.capability-audit | purpose://cells.capabilities-declared-with-boundary | Tabell i FORMAALSSPEC.md §0. | FORMAALSSPEC.md#audit | venter |
| test.maal.holdout-urort | purpose://measurement.gain-on-unseen-data | Les grafendringslogg: hver endring lister treningsrader. | TESTRESULT.md#forstaaelse | venter |
| test.maal.uavhengig-korpus | purpose://measurement.gain-on-unseen-data | score.py på korpus generert etter frysing | TESTRESULT.md#uavhengig | venter |
| test.maal.produksjonsvei | purpose://measurement.production-path | Les harnessen; kjør den. | TESTRESULT.md#forstaaelse | venter |
| test.maal.tilregnelighet | purpose://measurement.production-path | score.py på fixtures | TESTRESULT.md#forstaaelse | venter |
| test.maal.opake-id | purpose://measurement.honest-labels | Les tolk-inn-filene | TESTRESULT.md#fasit | venter |
| test.maal.lokkeduer | purpose://measurement.honest-labels | Les dommerbenk-nøkkelen etter dom | TESTRESULT.md#fasit | venter |
| test.maal.negativer | purpose://measurement.negatives-guarded | score.py, kolonnen negativer uten handling | TESTRESULT.md#forstaaelse | venter |
| test.fm.ordliste | purpose://felles-matching.treffer-ordet | En liste med minst 40 par av interesse og tema, skrevet før koden, med korte ord, bøyninger, sammensatte ord og falske delord. Alle skal gi riktig svar. Butlers eksisterende tester gir samme resultat som før. | TESTRESULT.md#ordliste | venter |
| test.fm.rekkefolge | purpose://felles-matching.rekkefolge | 40 nye profiler, høyst 5 med forkortelser. Forslagene fra de tre løsningene blandes og vurderes uten å vise hvor de kom fra. Et møte passer når vurdereren ville anbefalt det til personen ut fra tittel og beskrivelse. Tomme plasser teller som ikke passende. Målet er nådd når forbedringen er minst 10 prosentpoeng og hele usikkerhetsintervallet ligger over null. De tre øverste måles for seg. Ett forsøk per profilsett; nytt forsøk krever nye profiler, og alle forsøk rapporteres. | maaling/RAPPORT.md | venter |
| test.fm.grunn | purpose://felles-matching.forklart | For alle forslag i målingen: grunnen peker på en lagret interesse og et tema, en tittel, et stikkord eller en beskrivelse som faktisk har ordet, og det var det som ga poengene. | TESTRESULT.md#grunn | venter |
| test.fm.en-kjerne | purpose://felles-matching.en-kjerne | Samme inndata i ulik rekkefølge gir samme svar på Mac og Linux. Søk viser at møteforslagene i CellScaffold ikke har egen poengregel. | TESTRESULT.md#kjerne | venter |
| test.fm.ingen-tilgang | purpose://felles-matching.ingen-tilgang | Et møte med tema som passer, ligger i temalisten, men ikke i deltakerens program. Det skal ikke foreslås. Kontroll: legges det inn i programmet, kommer det med. Med programmet stengt får deltakeren tom liste og ingen titler eller grunner. | TESTRESULT.md#ingen-tilgang | venter |
| test.fm.inngang | purpose://felles-matching.root | Det syntetiske testparet logger inn på staging, lagrer «KI» som interesse og åpner forslagene. Ingen forslag skyldes ord som «psykisk», og grunnen nevner KI. Forslagene er de samme etter utlogging og ny innlogging. En deltaker uten treff ser en tydelig melding, ikke en tom flate. | ACCEPT.md#inngang | venter |

## 6. Åpne spørsmål til Kjetil

1. Skal vi prøve dette på dagens testside for Arendalsuka? Ja (anbefalt): du kan se resultatet før Arendalsuka-koden er flyttet til ConferenceScaffold. Nei: vi venter til flyttingen er ferdig, og det finnes ingen dato.
2. Vil du vurdere 30 møteforslag? Du ser interessen, tittelen og beskrivelsen, og svarer passer eller passer ikke. Ja (anbefalt): er du uenig med modellene i mer enn 6, brukes ikke vurderingen deres. Nei: kvaliteten er bare vurdert av modeller, og det står i rapporten. Grensen på 6 er et forslag.

**Svar 2026-12-15 08:42Z:** 1 ja, 2 ja.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-15 | Opprettet | Losen |
| 1 | 2026-12-15 | Formålstre med fem bladformål, avgrenset til møteforslag, grunnlagsmåling og to spørsmål | Losen |
| 2 | 2026-12-15 | Rettet etter uavhengig kontroll: samme regnestykke gir trolig samme rekkefølge, programmet har ikke vern per møte, Butler-regelen er delt, «For deg» er med, og målingen er strammet inn. Rettingene er ikke kontrollert på nytt | Losen |
| 3 | 2026-12-15 | Grunnen kan være tittel, stikkord eller beskrivelse. 83 møter uten tema kan foreslås, 180 holdes utenfor. Melding ved ingen treff får eget bilde. Godkjent av Kjetil med G2 | Losen |
