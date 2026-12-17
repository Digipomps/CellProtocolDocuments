# Formålsspesifikasjon — konferanse godtar identitetskobling

Oppgavemappe: `PDD_konferanse-godtar-identitetskobling_2026-12-17` · Opprettet 2026-12-17 · Iterasjon 1 (G1 godkjent 2026-12-17)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetils svar 17.12.2026 11:17Z på tre spørsmål fra Astras revisjon (HD-0741):

> 1. tilgangen er styrt av agreement- dette er CellProtocol 2. scaffold administratoren - kan delegere. 3. ja og ja

Spørsmålene var: (1) Skal koblingen bare gjenkjenne samme deltaker, eller også gi tilgang til data? (2) Hvilken nøkkel hos konferansen skal godkjenne en kobling, og hvem gir og trekker arrangørroller? (3) Kan verten beholde krypterte bevis per bruker, og må tilbakekalling virke med en gang?

Bakgrunn: Kjetil sa 17.12 at identiteter fra HAVEN-appen må kunne bindes til identiteten i ConferenceScaffold (svar til Vegar, korrespondanse sekv. 123), og ba Astra revidere entitetsutvidelsen. Rapport: `HAVEN-Deploy/_handoff/ENTITET-IDENTITETSLENKE-20261217/REVISJON-ENTITET-IDENTITYLINK.md`.

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Arrangørkontrollen sjekker lik utsteder, ikke betrodd utsteder (K1) | retrieved av Astra 17.12 (lest i kilde, ikke prøvd mot kjørende tjeneste) | CellProtocol 026c8e75 `Sources/CellBase/Identity/ConferenceOrganizerAccessModels.swift:210–225,234–349` |
| Kobling HAVEN-app → konferanse virker ikke ende til ende | retrieved av Astra 17.12 (sammenstilling av kilde) | Rapporten §7 |
| Avtaler følger entiteten, lenke må utstedes av en nøkkel som alt er entiteten | retrieved 17.12: godkjent i PDD_entitetsutvidelse-som-virker (G1/G1-GUI/G2 25.11), A1 og B1 | CPD gren `claude/pdd-entitetsutvidelse-som-virker` (PR #64, utkast) |
| Den koden ligger ikke i main | retrieved 17.12: CP `origin/claude/entitetsutvidelse-leveranse-1` 27e3cad, 7 commits foran og 34 bak main, ingen PR, sist endret 30.11 | `git rev-list --left-right --count` |
| Registeret nøklet på UUID alene (H5) er rettet | retrieved 17.12: bare på grenen over (dde4cce), ikke i main | CP 026c8e75 `IdentityLinkRegistry.swift:77` |
| Scaffold-administrator med delegering finnes | retrieved 17.12: PDD_scaffold-admin-delegering G1 08.09, G2 09.09, WP1 grønn 09.09 | CellScaffold gren `pdd/scaffold-admin-delegering` bcaf1e5e5, **bare lokalt, ikke pushet**, G3 venter |
| Andre verter får tilbakekalling innen ti minutter | contradicted av Kjetils svar 17.12 («med en gang») mot godkjent B3 i PDD_entitetsutvidelse-som-virker | Se spørsmål 1 |
| ConferenceScaffold og CellScaffold har hver sin kopi av konferansecellene | retrieved av Astra 17.12 | DiMy-io/ConferenceScaffold bee1e276 og CellScaffold 6e19756c, rapporten punkt 7 |

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://konferanse-godtar-identitetskobling.root | R Konferansen kjenner igjen samme entitet, og gir bare det avtaler gir | purpose://self-determination.data | domain | conference | En deltaker som har koblet identiteten fra HAVEN-appen til identiteten i konferansen, blir gjenkjent som samme entitet. Konferansen godtar koblingen bare når scaffold-administratoren, eller noen hen har delegert til, har godkjent den. Alt den koblede identiteten får, kommer fra Agreements. | test.kobling.e2e | candidate |
| purpose://konferanse-godtar-identitetskobling.organizer-own-authority | A Arrangørbeslutningen bygger bare på konferansens egen autoritet (skive 1: K1, H7) | purpose://konferanse-godtar-identitetskobling.root | domain | conference | Ingen kan få en arrangørbeslutning med bevis konferansen ikke selv har gitt. I skive 1 er de eneste som kan få arrangørtilgang, administratoren (direkte eier) og stabile arrangører hen har satt. | test.kobling.organizer-* | candidate |
| purpose://konferanse-godtar-identitetskobling.organizer-trusted-issuer | A1 Bevisparet godtas ikke før rolleavtalene finnes | purpose://konferanse-godtar-identitetskobling.organizer-own-authority | domain | conference | Grenen som i dag godtar to arrangørbevis med lik utsteder (ConferenceOrganizerAccessModels.swift:210–225), svarer avslag i skive 1. Mangler konferansen administratorens nøkkel, er svaret avslag. Sammenligning skjer på nøkkel, ikke UUID. Før endringen måles om noen på staging eller prod bruker bevispar (Astra fant skriving bare i forhåndsvisningssporet). | test.kobling.organizer-foreign-issuer, test.kobling.organizer-pair-closed, test.kobling.organizer-no-admin-key | candidate |
| purpose://konferanse-godtar-identitetskobling.organizer-fresh-key-proof | A2 Ferskt nøkkelbevis for hver arrangørhandling | purpose://konferanse-godtar-identitetskobling.organizer-own-authority | domain | conference | Den som ber om en arrangørhandling, signerer en engangsutfordring bundet til konferanse, handling og mottaker. Signaturen verifiseres mot nøkkelen konferansen har lagret for administratoren eller den stabile arrangøren. Brukte engangsverdier lagres hos verten til utfordringen utløper. Kopiert identitet, gjenbrukt utfordring, feil handling, feil mottaker eller annen nøkkel gir avslag. | test.kobling.organizer-copied-identity, test.kobling.organizer-challenge-replay | candidate |
| purpose://konferanse-godtar-identitetskobling.organizer-proof-purpose | A3 Hvert avslag har sin egen kode | purpose://konferanse-godtar-identitetskobling.organizer-own-authority | domain | conference | Arrangørkontrollen gir egen avslagskode for manglende administratornøkkel, stengt bevispar, manglende eller ugyldig signatur, gjenbrukt utfordring, feil handling, feil mottaker og feil konferanse. Ikke én samlekode. | test.kobling.organizer-codes | candidate |
| purpose://konferanse-godtar-identitetskobling.roles-are-agreements | B Konferanseroller er Agreements (skive 2) | purpose://konferanse-godtar-identitetskobling.root | domain | conference | Kjetil 17.12: «tilgangen er styrt av agreement- dette er CellProtocol». Arrangør- og deltakertilgang gis, leses og trekkes som Agreements fra scaffold-administratoren eller en delegat, ikke som et eget bevispar. | test.kobling.role-agreement | candidate |
| purpose://konferanse-godtar-identitetskobling.role-agreement-decides | B1 Arrangørtilgang avgjøres av rolleavtalen | purpose://konferanse-godtar-identitetskobling.roles-are-agreements | domain | conference | En arrangørhandling godtas når entiteten har en gyldig, ikke trukket rolleavtale for konferansen, og beviser sin nøkkel. Trukket avtale gir avslag ved neste handling. Avgjørelsen sier hvilken avtale den bygget på. | test.kobling.role-agreement, test.kobling.role-revoked | candidate |
| purpose://konferanse-godtar-identitetskobling.admin-delegates | B2 Scaffold-administratoren gir og trekker roller, og kan delegere | purpose://konferanse-godtar-identitetskobling.roles-are-agreements | domain | conference | Kjetil 17.12: «scaffold administratoren - kan delegere». Administratoren kan gi et mandat til å godkjenne koblinger og gi roller. Mandatet har ett ledd, er avgrenset til konferansen, og kan trekkes. En delegat kan ikke gi videre mer enn eget mandat. | test.kobling.delegate-bounded, test.kobling.delegate-revoked | candidate |
| purpose://konferanse-godtar-identitetskobling.conference-accepts-link | C Konferansen godtar koblingen (skive 3) | purpose://konferanse-godtar-identitetskobling.root | domain | conference | En kobling mellom app-identiteten og konferanseidentiteten gjelder i konferansen bare når begge nøklene har signert, og administratoren eller en delegat har godkjent den der. | test.kobling.accept-* | candidate |
| purpose://konferanse-godtar-identitetskobling.both-keys-sign | C1 Begge nøklene signerer samme utfordring | purpose://konferanse-godtar-identitetskobling.conference-accepts-link | domain | conference | Begge eksisterende nøkler signerer én engangsutfordring med to ulike nøkkelfingeravtrykk, mottaker, formål og tid. Samme nøkkel under to UUID-er gir avslag (H3). | test.kobling.accept-same-key-two-uuids | candidate |
| purpose://konferanse-godtar-identitetskobling.domain-admits | C2 Måldomenet sier ja | purpose://konferanse-godtar-identitetskobling.conference-accepts-link | domain | conference | En lenke laget i HAVEN-appen gir ingenting i konferansen før den er godtatt etter konferansens regel (se spørsmål 2: regel satt av administratoren, eller godkjenning per kobling). Brukeren ser alle domener før hen godkjenner (H4). | test.kobling.accept-without-admin | candidate |
| purpose://konferanse-godtar-identitetskobling.link-grants-nothing | C3 Koblingen gir ingen rett i seg selv | purpose://konferanse-godtar-identitetskobling.conference-accepts-link | domain | conference | En godkjent kobling gir gjenkjenning. Data og handlinger kommer fra Agreements gitt til entiteten. Ingen automatisk eierrett, videreutstedelse eller arrangørrett (H1). | test.kobling.link-no-owner | candidate |
| purpose://konferanse-godtar-identitetskobling.revocation-immediate | D Tilbakekalling virker med en gang | purpose://konferanse-godtar-identitetskobling.root | domain | conference | Kjetil 17.12: «ja» til at tilbakekalling må virke med en gang. Når en kobling, et mandat eller en rolleavtale trekkes, avslås neste beslutning. | test.kobling.revoke-* | candidate |
| purpose://konferanse-godtar-identitetskobling.revoke-rechecked-after-wait | D1 Også en beslutning som venter | purpose://konferanse-godtar-identitetskobling.revocation-immediate | domain | conference | En beslutning som venter på nøkkelbevis, slår opp status på nytt før den gir effekt. Trekk under ventingen gir avslag (H6). | test.kobling.revoke-during-wait | candidate |
| purpose://konferanse-godtar-identitetskobling.revoke-pushed | D2 Andre verter får beskjed som hendelse | purpose://konferanse-godtar-identitetskobling.revocation-immediate | domain | conference | En tilbakekalling sendes som Flow-hendelse til verter som har koblingen. Se spørsmål 1 om hva en vert gjør når den ikke kan nå kilden. | test.kobling.revoke-other-host | candidate |
| purpose://konferanse-godtar-identitetskobling.encrypted-per-user-proofs | E Verten lagrer kryptert bevis per bruker | purpose://konferanse-godtar-identitetskobling.root | domain | conference | Kjetil 17.12: «ja» til at verten kan beholde krypterte bevis per bruker. Beviset er bundet til bruker og nøkkel, kryptert ved lagring, og sperres når koblingen trekkes, slik at neste oppslag avslås. Hjemmevault-prinsippet gjelder fortsatt: verten fører bare sine egne bevis, ikke et register for andre verter. | test.kobling.proof-store | candidate |
| purpose://konferanse-godtar-identitetskobling.no-polling | F Lenkeflyten venter på hendelser | purpose://konferanse-godtar-identitetskobling.root | domain | conference | 0 oppvåkninger uten hendelse i appen og på web mens en kobling venter. I dag spør begge hvert 2. sekund (Binding IdentityLinkFlow.swift:455–475, CellScaffold Public/js/identity-link.js:226–242). | test.kobling.zero-idle-wakeups | candidate |

Skiver i rekkefølge: **1 = A** (stenger hullet K1 og krever nøkkelbevis, H7), 2 = B og E (rolleavtaler og delegering), 3 = C, D og F. Skive 1 innfører ikke delegater; de kommer med rolleavtalene i skive 2. Hver skive går til staging før neste starter (regel C).

Regler: nye noder får `purpose://<slug>.<navn>` med status candidate. Hvert bladformål har en test i §5.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke ny entitetsutvidelse. Lenkeseremoni, bærbart bevis og «avtaler følger entiteten» eies av PDD_entitetsutvidelse-som-virker. Her brukes de.
- Ikke nytt delegeringssystem. Mandatet fra scaffold-administratoren eies av PDD_scaffold-admin-delegering. Her brukes det for konferansen.
- Ikke deltakerbeviset (`ConferenceParticipantCredential`), utover at koblingen ikke skal blandes med det.
- Ikke GUI-endring i skive 1. Skive 3 (C2: brukeren ser domenene før godkjenning) får sin egen G1-GUI med rendret bilde.
- Ikke utrulling. Staging og prod går gjennom HAVEN-Deploy.

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Lenke utstedt av en nøkkel som alt er entiteten, avtaler følger entiteten | CP gren `claude/entitetsutvidelse-leveranse-1` 27e3cad | Ikke i main. Jeg melder den inn som avhengighet i hd og ber om bygg i KOORDINERING | ja, for skive 2 og 3. Ikke for skive 1 |
| Scaffold-administrator og mandat med ett ledd | CellScaffold `pdd/scaffold-admin-delegering` bcaf1e5e5 | Bare lokalt på Mac-en siden 09.09, aldri pushet. G3 venter | ja, for skive 2 (delegater). Ikke for skive 1 |
| Arrangørkontrollen | CP main `ConferenceOrganizerAccessModels.swift`, brukt fra CellScaffold og ConferenceScaffold | To kopier av konferansecellene. Rettingen legges i CellBase så begge får den | skive 1 endrer den |
| Hva arrangørkontrollen svarer i dag på to bevis fra fremmed utsteder | — | **Ikke målt.** Første steg etter G2 er én rød test i CellBase som viser hullet | ja |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Rød test som viser K1 på main, grønn etter rettingen | testutdata | TESTRESULT.md#k1 | CP-commit og kjørelogg | nei |
| Arrangørtilgang avslått med bevispar fra fremmed utsteder og med kopiert identitet, godtatt for administratoren med ferskt nøkkelbevis, i konferansen på staging | kjørende flate | staging, syntetisk testpar, CellScaffold med CP-rettingen (versjoner i ACCEPT.md). ConferenceScaffold får pinløft som PR, ingen utsetting i skive 1 | ACCEPT.md#skive1 | nei |
| Kobling fra HAVEN-appen gjenkjent i konferansen uten adminrett, avslått før administratoren har godkjent | kjørende flate | staging (skive 3) | ACCEPT.md#skive3 | nei |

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
- purpose://access.audit.privacy.database-key-custody [candidate] — Eierstyrt kryptering og nøkkellagring for celledata
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://event.participation [draft] — Event participation
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://sdg.food-security-and-nutrition [candidate] — Food Security and Nutrition
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients [candidate] — Recipients and delegation
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://self-determination.data.use-purpose.agreement-declares-purpose [candidate] — Avtalen sier hva tilgangen er til for
- purpose://testflyt-verktoycelle.haven-lenke-begge-veier [candidate] — Tool links visible from both sides

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.kobling.organizer-foreign-issuer | purpose://konferanse-godtar-identitetskobling.organizer-trusted-issuer | XCTest i CellBase: to konsistente arrangørbevis fra en utsteder uten mandat. Forventet avslag med kode. Kjøres rødt på main først | TESTRESULT.md#k1 | venter |
| test.kobling.organizer-pair-closed | purpose://konferanse-godtar-identitetskobling.organizer-trusted-issuer | Bevispar fra administratoren selv: også avslag i skive 1 (grenen er stengt); administratoren med ferskt nøkkelbevis: godtatt | TESTRESULT.md#k1 | venter |
| test.kobling.organizer-no-admin-key | purpose://konferanse-godtar-identitetskobling.organizer-trusted-issuer | Konferanse uten lagret administratornøkkel: avslag med egen kode | TESTRESULT.md#k1 | venter |
| test.kobling.organizer-copied-identity | purpose://konferanse-godtar-identitetskobling.organizer-fresh-key-proof | Kopiert beskrivelse og UUID uten signatur; signatur fra annen nøkkel; signatur over feil handling; feil mottaker: avslag i hvert tilfelle. Riktig nøkkel: godtatt | TESTRESULT.md#h7 | venter |
| test.kobling.organizer-challenge-replay | purpose://konferanse-godtar-identitetskobling.organizer-fresh-key-proof | Samme signerte utfordring brukt to ganger: andre gang avslag | TESTRESULT.md#h7 | venter |
| test.kobling.organizer-codes | purpose://konferanse-godtar-identitetskobling.organizer-proof-purpose | Hvert avslag i A1–A2 gir sin egen kode; ingen faller i samlekoden | TESTRESULT.md#h7 | venter |
| test.kobling.role-agreement | purpose://konferanse-godtar-identitetskobling.role-agreement-decides | Arrangørhandling med og uten rolleavtale, og med bare gammelt bevispar | TESTRESULT.md#b1 | venter |
| test.kobling.role-revoked | purpose://konferanse-godtar-identitetskobling.role-agreement-decides | Trukket rolleavtale og fersk signatur: avslag ved neste handling | TESTRESULT.md#b1 | venter |
| test.kobling.delegate-bounded | purpose://konferanse-godtar-identitetskobling.admin-delegates | Delegat prøver å gi mer enn eget mandat, eller i annen konferanse: avslag | TESTRESULT.md#b2 | venter |
| test.kobling.delegate-revoked | purpose://konferanse-godtar-identitetskobling.admin-delegates | Trukket mandat: neste godkjenning fra delegaten avslås | TESTRESULT.md#b2 | venter |
| test.kobling.accept-same-key-two-uuids | purpose://konferanse-godtar-identitetskobling.both-keys-sign | Samme nøkkel under to UUID-er: avslag. Én nøkkel mangler: avslag. To ulike nøkler: godtatt | TESTRESULT.md#c1 | venter |
| test.kobling.accept-without-admin | purpose://konferanse-godtar-identitetskobling.domain-admits | Gyldig lenke fra appen, ikke godkjent i konferansens domene: ingen gjenkjenning | TESTRESULT.md#c2 | venter |
| test.kobling.link-no-owner | purpose://konferanse-godtar-identitetskobling.link-grants-nothing | Godkjent kobling uten avtale: ingen eierrett, ingen videreutstedelse, ingen arrangørrett | TESTRESULT.md#c3 | venter |
| test.kobling.revoke-during-wait | purpose://konferanse-godtar-identitetskobling.revoke-rechecked-after-wait | Trekk lenke eller rolle mens nøkkelbeviset venter: avslag | TESTRESULT.md#d1 | venter |
| test.kobling.revoke-other-host | purpose://konferanse-godtar-identitetskobling.revoke-pushed | To verter i test: trekk på den ene, neste beslutning på den andre avslås etter hendelsen | TESTRESULT.md#d2 | venter |
| test.kobling.proof-store | purpose://konferanse-godtar-identitetskobling.encrypted-per-user-proofs | Lagret fil kan ikke dekrypteres med feil nøkkel og gir riktig bevis med riktig; etter trekk avslås neste oppslag | TESTRESULT.md#e | venter |
| test.kobling.zero-idle-wakeups | purpose://konferanse-godtar-identitetskobling.no-polling | Tell oppvåkninger i appen og på web i 60 s mens koblingen venter uten hendelse: forventet 0. Pluss diff-sjekk for sleep/Timer/setInterval | TESTRESULT.md#f | venter |
| test.kobling.e2e | purpose://konferanse-godtar-identitetskobling.root | Syntetisk testpar på staging: kobling fra HAVEN-appen, godkjent av delegat, gjenkjent i konferansen, tilgang bare fra avtale, trekk gir avslag ved neste handling | ACCEPT.md#e2e | venter |
| test.build / test.regression | purpose://quality.build-and-regression | swift build --build-tests og swift test på HavenBygg, før og etter | TESTRESULT.md#build | venter |

## 6. Åpne spørsmål til Kjetil

1. **Skal arrangørtilgang med to løse bevis stenges helt nå?** I dag kan noen bli arrangør ved å vise to bevis fra samme utsteder, uten at konferansen sjekker hvem utstederen er. Forslag: steng den veien i første omgang. Da kan bare du som eier og arrangører du har satt fast, gjøre arrangørhandlinger, og hver handling krever signatur med egen nøkkel. Rolleavtaler med delegering kommer i neste omgang og erstatter de løse bevisene. Astra fant at slike bevis bare lages i forhåndsvisningen, og jeg måler at ingen på staging eller prod bruker dem før endringen. Alternativet er å beholde veien og bare kreve at utstederen er deg.
2. **Skal administratoren godkjenne hver kobling, eller sette en regel?** Forslag: administratoren setter en regel for konferansen, for eksempel «koblinger der begge nøklene har signert, godtas», og kan stoppe enkeltkoblinger. Da koster det én handling, ikke én per deltaker. Alternativet er at administratoren eller en delegat godkjenner hver kobling.
3. **Hva skal «med en gang» bety for en annen vert enn den koblingen ble trukket på?** Du godkjente 25.11 at andre verter kan bruke en kobling i opptil ti minutter etter siste sjekk. Forslag: verten som eier koblingen, avslår fra neste handling. Andre verter får beskjed straks det skjer og avslår fra da. Mister en vert forbindelsen, avslår den koblede deltakere til forbindelsen er tilbake. Det betyr at koblede deltakere mister tilgangen hvis nettet på konferansestedet faller ut. Alternativet er å beholde ti minutter som øvre grense, så de klarer seg en kort stund uten nett.

Sier du bare «G1 godkjent», gjelder de tre forslagene, og konsekvensen i 3 (ingen tilgang for koblede deltakere når nettet er nede).

**Avgjort 2026-12-17 11:27Z:** Kjetil skrev «G1 godkjent». De tre forslagene gjelder: (1) arrangørveien med løse bevispar stenges i skive 1; (2) administratoren setter en regel for hvilke koblinger konferansen godtar, og kan overstyre enkeltkoblinger; (3) andre verter avslår straks de får beskjed om tilbakekalling, og avslår koblede deltakere når forbindelsen er borte. Det erstatter timinuttersgrensen (B3) i PDD_entitetsutvidelse-som-virker for koblinger; den PDD-en må oppdateres tilsvarende.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-17 | Opprettet | Losen |
| 1 | 2026-12-17 | Tre fra Kjetils tre svar og Astras funn K1, H1, H3–H7. Skive 1 = K1/H7. Avhengigheter funnet: entitetsutvidelse leveranse 1 og scaffold-admin-delegering ligger utenfor main. | Losen |
| 1b | 2026-12-17 | Uavhengig motlesning (subagent, ikke modellen Astra) fant at en trukket arrangør beholdt tilgangen, at manglende administratornøkkel ikke var dekket, at aksepten lovet delegater som ikke finnes i skive 1, og at «godkjenn hver kobling» ikke var lagt fram som valg. Rettet: bevisparet stenges i skive 1, A2 navngir nøkkel og engangslager, nye tester, §6 skrevet om i vanlig språk. Rettingene er ikke lest av noen uavhengig. | Losen |
| 1 | 2026-12-17 | G1 godkjent av Kjetil 11:27Z. Treet uendret. | Losen |
