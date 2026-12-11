# Formålsspesifikasjon — bokprosjekt deltakercelle

Oppgavemappe: `PDD_bokprosjekt-deltakercelle_2026-12-11` · Opprettet 2026-12-11 · Iterasjon 1 (ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

> «Jeg vil ha en celle hvor jeg kan invitere medlemmer av bokprosjektet til å teste dokumentanalysen som et visuelt verktøy, enkelt skriveverktøy og invitere medlemmer til å diskutere over chat i større eller mindre grupper - og selvføkgelig mulighet til å kjøpte tilgang til modellhjelp. (Dette skal også brukes til master studentene) Hvor er vi i forhold til det nå og hva må vi implementere? Vi må lage en adminflate hvor jeg (kjetil2) kan laste opp regnearket med alle deltagerne i bokprosjektet slik at vi kan invitere alle inn. VI skal også bygge opp et register av entityRepresentasjoner hvor vi legger inn dataene fra regnearket og loggfører all interaksjon vi eller jeg har tilgang til.»
> — Kjetil, prosjekttråd 2026-12-11 11:21Z

Audit mot CellScaffold `origin/main` 208aa91ec og prod-SHA dbbd9611 (tilstand `_tilstand/deploy.json`, ikke sjekket mot verten), CellProtocol `origin/main`, DocumentToolScaffold `main`. Lest 2026-12-11.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Dokumentanalyse som visuelt verktøy finnes | retrieved, delvis | `cell:///TextAnalysisRoom` i prod-SHA (`Sources/App/Cells/TextAnalysis/TextAnalysisRoomCell.swift`): argumentkart, felles chat, kommentarer, modellforslag via AIGateway, Mermaid-eksport. Tar bare txt/md (`acceptedFileExtensions`), maks 8 tekster à 1 MB. Ikke prøvd i prod i denne økten. |
| Argumentkart med docx, nummerering og Mistral | retrieved, ikke merget | CS-gren `pdd/argumentkart-native-analyse-r2` (34760859), 8 commits foran main, ingen PR; PDD_argumentkart-native-analyse_2026-11-18 G3 venter; nøkkel via PR #433 (draft). |
| Enkelt skriveverktøy | retrieved | `RichDocument` i prod-SHA: delt dokument, eksport, skrivehjelp der modellen bare foreslår (`purpose://candidate.skrivehjelp-delte-dokumenter`). Ikke prøvd i prod i denne økten. |
| Chat i større og mindre grupper | retrieved, delvis | Samtaler med invitasjonslenke i prod; ny chat-celle HD-0529 på staging, prod krever Kjetils ja (`_tilstand/chat-grunnmur.json`). Gruppe som medlemsliste finnes ikke på main: CP-gren `claude/cellbase-group-entity` (194 commits foran main), PDD medlemsbevis-gruppe (CPD PR #63, G1 spurt). |
| Kjøp av tilgang til modellhjelp | retrieved, mangler | Ingen kjøpsflyt. PaymentGateCell i ScaffoldKit; PDD velg-sprakmodell-i-chat G2 03.12 under arbeid; CS PR #501 og #527 (DiMy-betalt kvote, studentrolle) er draft. Pilotbeslutning 18.11: DiMy betaler, tak 10 kjøringer per medlem per måned. |
| Adminflate der kjetil2 laster opp regneark | retrieved, mangler | Ingen masseimport eller masseinvitasjon i `Sources/App/Cells/Admin`. Binding har `HavenRelationKit` med `fileImport` (app, ikke admin på web). |
| Register av entitetsrepresentasjoner fra regnearket | retrieved, datamodell finnes | CellBase `EntityRelationRecordV1`: opphav `file-import` med `batchID` og `context` («Bok: …»), roller, grupper, kanaler uten rå adresse, interaksjonssammendrag med `chronicleRef`. `EntityRepresentation` (PerspectiveNode) finnes. Ingen celle fyller det fra et regneark. Beslutning 18.11: ett uuid-register ved roten (CP-gren `claude/entity-register-20261118`, bare dokumentasjon). |
| Loggføre all interaksjon «vi eller jeg har tilgang til» | retrieved, delvis + avgrenses | `EntityRelationRecord.applying(_:chronicleRef:)` folder hendelser inn i sammendraget; Flow er signert. Det finnes ingen felles logg for celle-interaksjoner per deltaker. Avgrenses til interaksjon i denne cellen (se §2). |
| Masterstudentene skal bruke det samme | recalled | PDD_invitasjon-med-kontekstcelle (student først) og MasterHAVEN26; kull/rolle i PR #527. |
| DocumentTools (lesing av fem formater) kan brukes | retrieved, ikke koblet | Digipomps/DocumentToolScaffold PR 1 merget 19.11; ikke i CellScaffold `Package.swift`. |

## 1. Formålstre

| purposeRef | Tittel | Forelder | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|
| purpose://candidate.bokprosjekt-deltakercelle.root | Bokprosjektets deltakere samlet i én celle | — | Kjetil (kjetil2) kan ta deltakerlista fra regnearket inn i HAVEN, invitere alle, og en deltaker som sier ja når analyse, skriving og chat fra én inngang, mens Kjetil ser hvem som er med og hva de har gjort i cellen. | Akseptprøve med syntetisk regneark og det syntetiske testparet på staging (§3 rad 1–6) | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.register | Deltakerregister fra regnearket | purpose://candidate.bokprosjekt-deltakercelle.root | Hver rad i regnearket blir én relasjonspost (`EntityRelationRecordV1`, opphav `file-import`, felles `batchID`, kontekst «Bokprosjekt: Innovasjonsledelse») i kjetil2s entitet. | test.bok.import-count | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.register.import | Last opp og tilordne kolonner | purpose://candidate.bokprosjekt-deltakercelle.register | kjetil2 laster opp xlsx eller csv på adminflaten, ser en forhåndsvisning med kolonnetilordning og antall nye, like og feilrader, og ingenting lagres før han bekrefter. | test.bok.import-preview, test.bok.import-count | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.register.privacy | Personopplysninger holdes inne | purpose://candidate.bokprosjekt-deltakercelle.register | Regnearket og radene lagres bare kryptert i kjetil2s entitet, ikke i repo, logg, flow-innhold eller modellkall; bare kolonnene han tilordner beholdes; en person og en hel import kan slettes. | test.bok.no-leak, test.bok.delete | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.register.inform | De registrerte får vite det | purpose://candidate.bokprosjekt-deltakercelle.register | Første invitasjon sier hvem som har registrert dem, hvorfor, hvilke opplysninger, og hvordan de ser, retter eller sletter dem; svaret «aldri» sletter posten og stopper nye invitasjoner. | test.bok.inform-text, test.bok.never-deletes | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.invite | Invitere alle inn | purpose://candidate.bokprosjekt-deltakercelle.root | kjetil2 velger alle eller et utvalg i registeret og sender personlige invitasjoner; status per person (sendt, åpnet, ja, ikke nå, aldri) vises på adminflaten. | test.bok.invite-batch | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.invite.join | Ny deltaker kommer inn | purpose://candidate.bokprosjekt-deltakercelle.invite | En person uten HAVEN-konto åpner invitasjonen, lager passkey, og står etterpå som medlem i cellen med relasjonsposten koblet til sin identitet. | test.bok.join-staging | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.room | Én inngang til verktøyene | purpose://candidate.bokprosjekt-deltakercelle.root | Et medlem ser én flate for bokprosjektet med veier til analyserommet, det delte dokumentet og samtalene, og hver vei åpner verktøyet med prosjektets kontekst. | test.bok.room-ways-in, test.skeleton.purpose-actions-reachable | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.room.analysis | Teste dokumentanalysen | purpose://candidate.bokprosjekt-deltakercelle.room | Et medlem kan legge inn en tekst og se argumentkartet i analyserommet. docx og Mistral-analyse kommer når argumentkart runde 2 er merget (avhengighet, §2). | test.bok.analysis-opens | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.room.writing | Skrive sammen | purpose://candidate.bokprosjekt-deltakercelle.room | Et medlem kan åpne et delt dokument i prosjektet, skrive og be om skrivehjelp innenfor kvoten. | test.bok.writing-opens | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.room.chat | Diskutere i store og små grupper | purpose://candidate.bokprosjekt-deltakercelle.room | Det finnes én samtale for alle medlemmer, og kjetil2 eller et medlem kan lage en mindre gruppe av valgte medlemmer; bare medlemmer av gruppen ser den. | test.bok.chat-groups | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.log | Interaksjonslogg per deltaker | purpose://candidate.bokprosjekt-deltakercelle.root | Hver handling et medlem gjør i cellen (bli med, åpne verktøy, skrive, kommentere, sende melding, kjøre analyse) føres som hendelse på relasjonsposten med type, tid og referanse; kjetil2 ser loggen per deltaker, og deltakeren ser sin egen. | test.bok.log-events, test.bok.log-own-view | candidate |
| purpose://candidate.bokprosjekt-deltakercelle.model-access | Modellhjelp med tak | purpose://candidate.bokprosjekt-deltakercelle.root | Et medlem får modellhjelp i analyse og skriving innenfor pilottaket (DiMy betaler, 10 kjøringer per måned), og ser hvor mye som er igjen. Kjøp utover taket er egen PDD. | test.bok.quota | candidate |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://candidate.…` og navngis her, aldri av en modell.
Mulige foreldre i Book 23 (leksikalsk forslag, ikke bekreftet): `purpose://contact.communication`, `purpose://access.audit.privacy`.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke kjøp av modellhjelp med betaling. Det blir egen PDD med `dimy-payment-regulatory-guardrails` (ikke-overførbar brukskvote via PaymentGateCell). Denne skiven bruker pilottaket.
- Ikke logging av noe utenfor cellen. «All interaksjon vi eller jeg har tilgang til» avgrenses til handlinger i denne cellen og invitasjonsstatus. E-post, andre kanaler og andre scaffolds logges ikke.
- Ikke innholdet i meldinger og dokumenter i loggen (anbefaling, §6 spm. 2): loggen peker til hendelsen, innholdet blir der det er.
- Ikke en egen kopi av analyserommet, dokumentet eller chatten. Cellen setter sammen det som finnes.
- Ikke masterstudentenes kull ennå; cellen lages slik at et nytt kull er en ny instans med egen import (§6 spm. 5).

Kapabiliteter og avhengigheter oppgaven bygger på:
| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Analyserom | CS `Sources/App/Cells/TextAnalysis/TextAnalysisRoomCell.swift` | txt/md, 8 tekster, ikke prøvd i prod | ja (room.analysis) |
| Argumentkart runde 2 (docx, Mistral) | CS-gren `pdd/argumentkart-native-analyse-r2` | umerget, G3 venter | nei; utvider room.analysis senere |
| Delt dokument med skrivehjelp | CS `Sources/App/Cells/RichDocument/` | ikke prøvd i prod | ja (room.writing) |
| Samtaler / chat-celle | CS Samtaler (prod), HD-0529 (staging) | gruppe som medlemsliste mangler | ja (room.chat) |
| Gruppeentitet / medlemsbevis | CP-gren `claude/cellbase-group-entity`, CPD PR #63 | umerget, G1 spurt | avklares i G2: bruke den eller enkel medlemsliste i cellen |
| Invitasjon (person, utløp, ja/ikke nå/aldri) | CellBase `Invitation`, PDD_invitasjon-med-kontekstcelle | G3 venter, R5 ikke kjørt | ja (invite) |
| Relasjonspost med opphav og interaksjoner | CellBase `PersistingCells/EntityRelationRecordV1.swift` | ingen celle fyller den fra regneark | ja (register, log) |
| Modellkvote DiMy-betalt | PDD velg-sprakmodell-i-chat (G2), CS PR #501/#527 (draft) | draft, ikke merget | ja (model-access) |
| Lesing av xlsx | DocumentToolScaffold (ikke i CS Package.swift) eller ny leser | avklares i G2 | ja (register.import) |
| Syntetisk testpar på staging | Fast regel E, Deploy-eier | brukes aldri i prod | ja (invite.join) |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| 1. Adminflate «Deltakere»: tom, forhåndsvisning med kolonnetilordning, feilrader | bilde, så kjørende flate | images/, staging admin (kjetil2) | images/admin-deltakere-{tom,forhandsvisning,feil}-v1.png | nei |
| 2. Registeret: liste med status per deltaker og slett person / slett import | bilde, så kjørende flate | images/, staging | images/admin-register-v1.png | nei |
| 3. Invitasjon som deltakeren får, med informasjonsteksten | bilde, så kjørende flate | images/, staging | images/invitasjon-v1.png | nei |
| 4. Bokprosjekt-rommet: én inngang til analyse, dokument og samtaler | bilde, så kjørende flate | images/, staging | images/rommet-v1.png | nei |
| 5. Samtaler: alle + mindre gruppe | bilde, så kjørende flate | images/, staging | images/samtaler-grupper-v1.png | nei |
| 6. Logg per deltaker (kjetil2) og «min logg» (deltaker) | bilde, så kjørende flate | images/, staging | images/logg-{admin,egen}-v1.png | nei |
| 7. Akseptkvittering: syntetisk regneark (40 rader) → 40 poster → invitasjon → testparet blir med → 5 handlinger → 5 logghendelser | testutdata | ACCEPT.md, TESTRESULT.md | — | nei |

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
    - purpose://quality.tests-guard-current-rules: Ingen test i endringen påstår en forlatt regel, venter på tid i stedet for på en hendelse, skjuler feil som skip, bruker tilgangsbypass eller avhenger av en produksjonsstandard eieren kan endre.
        - test test.rule-change-updates-tests [inspection]: Hver regel endringen endrer har sine gamle tester funnet og endret. → TESTRESULT.md#rules
        - test test.no-time-only-waits [command]: Ingen fast sleep før påstand og ingen negative tidsvinduer med ekte hendelser i endrede tester. → TESTRESULT.md#waits
        - test test.no-hidden-skips [command]: XCTSkip bare for manglende miljø. → TESTRESULT.md#skips
        - test test.no-access-bypass [command]: Ingen tilgangsbypass i nye eller endrede tester. → TESTRESULT.md#bypass
        - test test.unstable-repeated [command]: Omskrevne ustabile tester er grønne i gjentatte serielle kjøringer. → TESTRESULT.md#repeat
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
    - purpose://gui.butler-access-on-every-surface: Brukeren kan nå Butleren fra hver flate gjennom en synlig, navngitt knapp eller en innebygd Butler-komponent.
        - test test.gui.butler-access [inspection]: Alle leverte flater har en fungerende Butler-inngang. → BUTLER_ACCESS.md; TESTRESULT.md#butler-access
    - artefakt images/ (port G1-GUI): Godkjente referansebilder, ett per flate og tilstand.
    - artefakt skeleton/ (port G1-GUI): CellConfiguration/skeleton-JSON som bildet er rendret fra. Er bildet en mockup i stedet for Porthole-preview, kreves i stedet en renderingserklæring i images/README.md som lister hva skjelettet ikke kan rendre.
    - artefakt BUTLER_ACCESS.md (port G3): Komplett inventar over leverte flater med inngang, revisjon, faktiske Butler-prøver og åpne avvik. Filens eksistens er ikke funksjonell aksept.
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
- **lesson.plan-instead-of-delivery** (2026-08-21, major): Kjetil ba om en leveranse flere ganger og fikk planer/dokumenter om leveransen i stedet.
    - forebygging: G1 godkjenner formål, ikke arbeid; etter G2 telles bare artefakter listet i §3 'Det du kommer til å se' som fremdrift. Et dokument om leveransen teller aldri som leveransen.
- **lesson.undocumented-plan-switch** (2026-08-24, major): Tre produktive døgn (22.–24.08) så tomme ut i alle statusdokumenter fordi planbyttet fra bølge 1–3 til deploy-seremonien aldri ble skrevet ned.
    - forebygging: STATUS.md i oppgavemappen oppdateres ved hvert planbytte med dato og hvorfor; sjekkes i test.status-current.
- **lesson.planned-documented-as-implemented** (2026-08-24, major): Book/05_Flows_Lifecycle.md beskrev sekvensnummer, signatur og replay som ikke finnes i structen.
    - forebygging: Docs-diff i samme endring, med 'Last verified against code'-dato; planlagt oppførsel merkes eksplisitt.
- **lesson.bridge-inferred-architecture-from-one-use** (2026-08-09, major): En kodeassistent sluttet fra én observert bruksmåte av bridge til en egenskap ved arkitekturen og konkluderte feil.
    - forebygging: Erklær hver kapabilitet oppgaven bygger på som eget formål med kilde og Avgrensning (pkg.std.cell-combination).
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.purpose-never-grants-rights** (2026-08-03, blocker): Risiko for at formålsmatch tolkes som tilgang.
    - forebygging: Et formål kan innsnevre en rettighet, aldri opprette, utvide eller arve en; exact match; purpose://prompt.unknown feiler lukket.
- **lesson.corr-approval-surfaces-timed-out** (2026-08-30, major): Corr-godkjenningen (Vegar) er utestet fordi flater/godkjenninger timet ut før testing rakk å skje.
    - forebygging: FORMAALSSPEC.md §2 lister avhengigheter som egne formål med verifier; pkg.std.everything-works og gui.surface-loads-in-time må være grønne før den egentlige testen kjøres.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.test-corpus-is-not-shipped-corpus** (2026-09-05, major): Rot-probe-testen, lastetidstesten og finnbarhetsauditen var gronne i to uker mens Relasjoner-flaten var tom.
    - forebygging: Enhver flate-test skal bygge korpuset fra det som faktisk sendes ut (menykonfigurasjoner + navigasjonsdestinasjoner + verifiseringshjelperen), dedupliseres, og feile hvis korpuset er mindre enn appens egen meny.
- **lesson.tested-a-different-path-than-production** (2026-09-05, major): Rot-probene leste relations.state.* gjennom porthole.get og var gronne, mens rendereren aldri fikk de samme dataene.
    - forebygging: Naar en test skal si noe om hva brukeren ser, maa den bruke produksjonens egen kodevei - helst produksjonens egen funksjon med produksjonens egne inndata (SkeletonReachabilityAudit kaller condition.evaluate(root: nil, ...) nettopp derfor).
- **lesson.findability-is-not-usability** (2026-09-05, major): Flatene ble kalt validert fordi de bestod en beskrivelsesaudit; de var samtidig ubrukelige.
    - forebygging: En formaalssjekk maa navngi handlingene eieren skal kunne utfore, og testes mot SkeletonReachabilityAudit.reachableActionKeypaths - ikke mot hvor godt formaalet er formulert.
- **lesson.paste-command-instead-of-queue** (2026-09-07, major): Kjetil fikk et innlimingsskript for å starte Codex; flagget --full-auto finnes ikke på `codex exec`, og kjøringen feilet ved første linje.
    - forebygging: Før enhver Codex-kjøring fra Cowork: `ls HAVEN/_losen-queue/inbox running; tail logs/runner.log`, legg jobben som <id>.job + <id>.prompt.md. Aldri gi Kjetil kommandoer å lime inn. Gyldige `codex exec`-flagg: --sandbox, --skip-git-repo-check, -C.
- **lesson.baseline-count-from-report-not-run** (2026-09-07, minor): PLAN.md sa «48 tester grønne»; baseline-kjøringen viste 68 tester med 3 røde.
    - forebygging: WP0/S0 baseline er alltid en ekte kjøring før endring; PLAN oppgir testtall som «forventet ≈ N (fra <kilde, dato>)», og et rødt baseline stopper ikke arbeidet men registreres som eget avvik med årsak.
- **lesson.codex-sandbox-cannot-reach-docker** (2026-09-07, major): S10 (docker compose build/up) endte i `permission denied … docker.sock` i Codex-sandkassen; deploy-slicen ble blocked.
    - forebygging: Deploy-/image-steg planlegges aldri som Codex-slice; de registreres som HAVEN-Deploy-post med eier Kjetil (eller en dispatcher-adapter med eksplisitt docker-rettighet når arbeidskø-PDD-en er levert). Se HD-0012.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.codex-workspace-write-cannot-build-cellscaffold** (2026-09-09, major): WP0-baselinen i køen ble blocked: `sandbox-exec: sandbox_apply: Operation not permitted`. Testkommandoen brukte 1 604 sekunder uten at én eneste test startet.
    - forebygging: Lange bygg og testkjøringer legges ikke som `workspace-write`-køjobb. De kjøres som detached skript startet via Codex med `danger-full-access` og python Popen(start_new_session=True), med logg i en montert mappe som Cowork kan polle — samme mønster som produserte den notariserte HavenAgentD-pakken 2026-09-08. Køjobber brukes til analyse, kontrakter, dokumentasjon og korte kommandoer.
- **lesson.baseline-measured-another-pdds-branch** (2026-09-09, major): WP0 målte `pdd/tillitspakke-agentflaate` med 181 skitne oppføringer, ikke et rent utgangspunkt for sin egen PDD. En regresjonsbaseline derfra sier ingenting om hva denne PDD-en endrer.
    - forebygging: WP0 måler en ren eksport av den revisjonen arbeidet skal gå ut fra (`git archive <rev> | tar -x -C <scratch>`), ikke det delte arbeidstreet. Er arbeidstreet opptatt av en annen PDD, er det en planopplysning som hører i STATUS, ikke noe implementeringen skal jobbe rundt.
- **lesson.worktree-created-from-vm-has-unusable-gitdir** (2026-09-09, major): WP1 ble blocked etter ett minutt: `fatal: not a git repository: /sessions/<sesjon>/mnt/CellScaffold/.git/worktrees/_wt-sad-20260909`, exit 128. Branch og HEAD kunne ikke bekreftes.
    - forebygging: Opprett worktrees fra macOS (Codex), ikke fra VM-en. Er det allerede gjort fra VM-en: skriv om begge pekerfilene til macOS-stien og verifiser `branch --show-current` + `rev-parse HEAD` **fra macOS** før noen jobb legges i køen. En jobb skal aldri være første stedet en sti blir prøvd.
- **lesson.cellbase-decodingerror-shadows-swift** (2026-09-09, minor): WP1s nye celle ga 50 kompileringsfeil: `type 'DecodingError' has no member 'dataCorruptedError'` og `cannot infer contextual base in reference to member 'registry'`, alle fra én linje.
    - forebygging: I App-modulen: skriv `Swift.DecodingError` når du vil ha standardbibliotekets. Gjelder generelt for typenavn CellBase også definerer — sjekk med `grep -rn "enum <Navn>" CellProtocol::Sources/CellBase` før du antar at et kjent Foundation-navn er Foundations.
- **lesson.valuetype-equality-false-for-objects** (2026-09-09, major): Fire av sju WP1-tester feilet på `XCTAssertEqual` mellom to `ValueType.object` som hadde identisk innhold. Feilmeldingen viste samme nøkler og verdier på begge sider, i ulik rekkefølge.
    - forebygging: Aldri assert på hele sammensatte `ValueType`-verdier. Sammenlign kanonisk JSON (`JSONEncoder` med `.sortedKeys`) eller pakk ut og sammenlign felt for felt. Skalarer (`.string`, `.integer`, `.bool`, `.null`) sammenlignes trygt. Merk: dette er et funn i CellBase, ikke bare en testregel — App-kildene destrukturerer riktignok før sammenligning, men en fremtidig `==` på hele verdier vil stille behandle like verdier som ulike. Ikke revidert utover App-kildene.
- **lesson.syntax-check-reported-as-delivered** (2026-09-09, major): WP1 ble rapportert som «kode og 7 tester levert, syntakssjekken bestod». Et faktisk bygg ga 50 kompileringsfeil, og testene feilet 4 av 7 da de først kunne kjøre.
    - forebygging: En implementeringsslice er ikke levert før et detached bygg med `danger-full-access` er kjørt mot arbeidstreet og både bygg og de nye testene er grønne. Legg byggejobben klar FØR slicen kjøres, og skriv i prompten at slicen skal rapportere «skrevet, ikke verifisert» — ikke «levert».
- **lesson.cellbase-internal-members-look-public** (2026-09-09, minor): WP2 stoppet på `'fullPermissionString' is inaccessible due to 'internal' protection level`. Medlemmet finnes og brukes i CellBase selv, så det så ut som et gyldig API.
    - forebygging: Sjekk tilgangsnivå og faktisk returverdi før du bruker et CellBase-medlem fra App: `grep -n "var <navn>" CellProtocol::Sources/CellBase/...`. Et medlem som brukes internt i CellBase er ikke automatisk en del av API-et, og navnelikhet betyr ikke verdilikhet.
- **lesson.entityanchor-keypaths-are-registered** (2026-09-09, minor): WP2-testen skrev en sentinel til `profile` på abonnentens EntityAnchor og fikk `notFound` ved gjenlesing. Skrivingen ga ingen feil.
    - forebygging: Skriv aldri testdata til en oppdiktet keypath på en celle. Finn en keypath cellen faktisk registrerer, helst en annen test som allerede bruker den. At et `set` går gjennom er ikke bevis på at keypathen finnes.
- **lesson.new-cell-must-declare-its-provisioning-mode** (2026-09-09, major): To nye celler i CellScaffold ga tre nye regresjoner: `OrchestratorPersistenceTests testRequireExistingModeRejectsFreshStorageWithoutCreatingBootstrapCells` (opprettet en celle i require-existing-modus mot fersk lagring) og to `TopUpCheckoutTests` som teller celler i provision-only-modus (5 mot forventet 4).
    - forebygging: Enhver ny persistert celle i CellScaffold må eksplisitt svare på tre spørsmål før den registreres: (1) skal den opprettes i require-existing mot fersk lagring? Nei, med mindre den er kanonisk bootstrap. (2) Er den en av de kanoniske eager-bootstrap-cellene som provision-only skal lage? Nesten alltid nei — TopUpCheckoutTests teller dem eksplisitt. (3) Er den en Porthole-publisert flate? Bare da hører den i `reconcilePortholePublishedCellResolves`. Scaffold-intern tilstand registreres i egen funksjon, gated på policy OG provisionOnly, med gjenkjenning av eksisterende mapping.
- **lesson.test-the-representation-not-the-issuance-flow** (2026-09-09, minor): Alle fire WP4-rolletestene feilet i oppsettet, ikke i det de skulle teste: `deniedNoGrant` på `requestEntry` mot `cell:///AdminEntry`. Testen fikk aldri gitt identiteten rollen.
    - forebygging: Skille to spørsmål: «hvordan får noen rollen» og «hva gir rollen». Tester du det andre, installer rollen på husets etablerte måte og test virkningen. Let alltid etter en eksisterende `*TestSupport`-hjelper før du bygger oppsettet selv — `grep -rn "TestSupport" CellScaffold::Tests` — og se hvilke argumenter de andre testene gir den.
- **lesson.branch-is-empty-after-eight-work-packages** (2026-09-09, major): Åtte arbeidspakker rapportert utført og verifisert, ACCEPT.md skrevet — men `git branch -v` viste at `pdd/scaffold-admin-delegering` fortsatt pekte på samme commit som `main` (`e1f3e22f`). All koden lå ucommittet i et worktree som bare finnes på én maskin. Ett tapt worktree = 2 750 linjer kode og test borte, med full dokumentasjon på at arbeidet var «levert».
    - forebygging: Skill «filene finnes» fra «branchen har dem». Sjekk `git rev-parse <branch>` mot `git rev-parse <base>` som del av hver verifikasjon som påstår at noe ligger på en branch; er de like, er branchen tom. Legg en commit-pakke inn i planen etter første grønne bygg, ikke etter siste arbeidspakke. Når worktreet bare kan leses fra macOS, kjør sjekken der — ikke hopp over den fordi verktøyet svarer feil.
- **lesson.ciphertext-field-held-plaintext-hash** (2026-09-10, blocker): Losen fortalte Kjetil at lyd allerede var kryptert i lagring. Det var feil: filene i prod begynner med ID3 og er vanlig MP3. To ting forte dit. (1) Krypteringskoden som ble lest tilhorer MusicIngestCell paa /mvp/ingest/local, mens Butterpop publiserer gjennom MusicAssetStoreCell.storeLocalAsset, som skriver bytene slik de kommer. (2) storeLocalAsset setter ciphertextSHA256 = plaintextSHA256 = sha256(data), saa manifestet ser kryptert ut selv naar encryptionPolicy er none.
    - forebygging: En paastand om at noe er kryptert, signert eller verifisert skal bekreftes paa artefaktet - les bytene, ikke feltet. Et felt som heter ciphertext* skal ikke settes naar encryptionPolicy er none; enten utelates det, eller navnet sier hva det er. Kan bli derivedTest: manifest med encryptionPolicy none har ingen ciphertext-verdi.
- **lesson.local-main-is-not-main** (2026-09-11, major): WP0-baselinen var rød og ble meldt som «main bygger ikke». Det var feil. Den commiten baselinen ble målt mot, `ba14895`, lå bare på den LOKALE main-grenen og var aldri pushet; den avhang av CellBase-kode som heller ikke var pushet. origin/main lå fire commits lenger fram, pinnet CellProtocol til en revisjon som ER på CellProtocol sin main, og hadde grønn CI hele tiden. Et helt døgns arbeid ble bygget oppå den lokale commiten.
    - forebygging: Før du måler en baseline eller sier at main er rød: `git fetch origin main` og sammenlign. Er lokal main foran origin/main, er de commitene ikke main for andre — bygg aldri videre på dem. Se på CI for origin/main før du konkluderer. `swift package edit` skal aldri være på når noe måles eller meldes verifisert. Og den eneste sjekken som virkelig avgjør: klon fra GitHub til en tom katalog og bygg der. HavenAgentD::Scripts/preflight_before_landing.sh stiller alle fire spørsmålene.
- **lesson.a-new-red-test-needs-a-repeated-baseline** (2026-09-10, minor): Første fulle kjøring med nye endringer viste to røde i stedet for baselinens én, og den nye lå i en fil jeg hadde endret. Det så ut som en regresjon jeg hadde innført.
    - forebygging: Når en ny rød dukker opp: kjør basen på nytt, i et eget rent worktree, **flere ganger** (tre holder som regel), før du enten tar på deg feilen eller avfeier den. Skriv resultatet av gjentakelsen i TESTRESULT — «2 av 3 på ren base» er et svar, «den er nok flaky» er ikke. Det koster ti minutter og avgjør om du bruker natten på å jage din egen feil eller andres.
- **lesson.swift-test-exit-code-lies-in-havenagentd** (2026-09-10, minor): `swift test` i HavenAgentD avslutter med 1 selv når samtlige 212 tester passerer. Et skript som leser `$?` melder rødt på et helt grønt tre.
    - forebygging: Les resultatet fra linjen `Test run with N tests in M suites passed/failed`, ikke fra exitkoden, i alle skript og køjobber for dette repoet. Og fjern det tomme XCTest-målet, eller bygg det for riktig arkitektur, før noen setter opp CI her — ellers vil CI være rød uansett hva som gjøres.
- **lesson.pin-must-be-on-their-main** (2026-09-11, major): En revisjonspin i Package.swift pekte på en CellProtocol-revisjon som ikke lå på CellProtocol sin main. Koden bygde bare på den ene maskinen som hadde revisjonen liggende lokalt.
    - forebygging: Å pinne er riktig — det er det som gjør bygget reproduserbart. Kravet er at revisjonen er en forfar av avhengighetens egen main. Da er «bygg fra andres main» og «reproduserbart bygg» samme krav. HavenAgentD::Scripts/assert_dependencies_are_on_their_main.sh håndhever det, og CI kjører den. Lander du en klient før cellen den bruker er på den andres main, har du laget et repo som bare bygger hos deg.
- **lesson.a-red-baseline-is-a-question-not-an-answer** (2026-09-11, major): En rød baseline ble behandlet som en opplysning om prosjektet, og arbeidet gikk videre med et tiltak som gjorde den grønn. Tiltaket skjulte årsaken i stedet for å fjerne den.
    - forebygging: Svar på tre spørsmål før du gjør noe med en rød baseline: er utsjekket mitt likt origin? er CI grønn på origin/main? hvilken commit gjorde den rød, og hvem eier den? Først når svaret er «prosjektet er faktisk rødt» er det riktig å jobbe rundt det — og da som en egen, navngitt sak, ikke som en stille lokal omgåelse.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
- **lesson.read-origin-main-before-writing-a-mechanism** (2026-09-22, major): Runde 1 av PDD_entitetsdata skrev en egen resolver for lenkede identiteter (EntityLinkAuthorizer, ny CellAuthorizationPath.linkedIdentity, ny hook pa GeneralCell). Da patchen ble lagt mot origin/main viste det seg at IdentityLinkRegistry og GeneralCell.authorizationEvidence allerede gjorde det samme, landet av en annen oppgave (purpose://candidate.entity-link.resolver-honours-link). Hele resolveren ble forkastet.
    - forebygging: Brief-audit skal si HVILKEN revisjon noe ble lest fra, og for et formal som skal endre en mekanisme skal kilden vaere origin/main (git show origin/main:<fil>), ikke utsjekket. Preflight-skriptet sjekker na at patchen passer mot origin/main i et eget worktree for noe legges pa. Og: for du skriver en mekanisme, grep pa main etter navnet pa det den skal gjore (her: sameEntity, linkedIdentity) - ikke bare etter typen du planlegger a lage.
- **lesson.method-lived-only-on-one-machine** (2026-09-24, major): Metoden selv — Book 35 (PDD-arbeidsflyten), Book 36, lærdomsregisteret med 50 lærdommer, formålspakkene, purpose_dev.py — lå bare i ett utsjekk på Kjetils Mac på grenen codex/docs-cleanup-20260810, aldri på main; derfor verken i HAVEN eller hos andre utviklere.
    - forebygging: Metodeartefakter landes som kode: PR til main og pin-oppdatering i HAVEN. Test: git cat-file -e origin/main:<fil> for hver metodefil.
- **lesson.downstream-pin-must-come-from-the-consumer** (2026-09-24, major): Nedstrøms-baselinen for CellScaffold var rød 22.09 («cellprotocol krever swift-crypto 4.5.2, dimymint krever 3.x») og ble rapportert som prosjektets blokkering. CellScaffold main pinnet DiMyMint af41630, som løser swift-crypto 4.x; skriptet hadde hardkodet en eldre revisjon (1718fda).
    - forebygging: Et nedstrøms-skript leser alle transitive pinner fra forbrukerens egen Package.swift/Package.resolved på origin/main ved kjøring, og logger dem. En rød avhengighetsoppløsning i et skript med hardkodede pinner er ikke et funn før pinnene er bekreftet mot forbrukerens resolved.
- **lesson.disposable-worktree-must-be-reset-before-checkout** (2026-09-24, minor): pdd-check/Binding ble stående på 72f6a6c9 i to kjøringer selv om skriptet ba om origin/main: «Your local changes to project.pbxproj would be overwritten by checkout». Baselinen målte feil Binding-revisjon uten å si fra.
    - forebygging: Engangs-worktrees resettes hardt (`git reset --hard` + fjern Package.resolved) før hver utsjekk, og skriptet skriver ut revisjonen den faktisk står på — en avvikende revisjon skal stoppe kjøringen, ikke logges forbi.
- **lesson.report-the-commit-you-pushed-not-the-one-you-planned** (2026-09-24, minor): TESTRESULT og PLAN sa «commit ebb0b7f». Branchen sto på e66b7f1 — commit.sh hadde laget en ny hash — og var ikke pushet. Push-skriptets EXPECT måtte rettes før det kunne kjøre.
    - forebygging: Etter hver commit/push: les `git rev-parse --short HEAD` og `git ls-remote --heads origin <branch>` og lim inn utdataene i STATUS/TESTRESULT. Sjekk også for remote-tracking ref før du sier «pushet» (lesson.branch-is-empty-after-eight-work-packages, samme familie).
- **lesson.lookup-again-when-a-surface-is-added** (2026-09-24, major): De nye seksjonene i «Utvid entiteten» (B10) var portet på synlighet med rot-scope, og listen med verktøyets forespørsel forsvant — samme feil som lesson.unresolvable-condition-is-invisible fra 05.09.
    - forebygging: For hver ny eller endret skjelettflate: kjør `purpose_dev.py lookup --tags skeleton gui` før utformingen, og `BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` + `testPersonalCopilotLocalSurfacesLoadWithoutReferenceFailures` før flaten vises eller committes.
- **lesson.picker-state-keypath-is-read-and-written** (2026-09-24, minor): Velgeren «Verktøy» i «Gi tilgang» sto på «Velg verktøy» selv om cellen hadde valgt verktøyet.
    - forebygging: `selectionStateKeypath` skal være en nøkkel cellen både leser (`{selected}`) og skriver; test rundturen (`pickerSelectionRoundTrips`).
- **lesson.pairing-can-outlive-the-identity** (2026-09-24, major): Agenten var paret med en HAVEN-identitet fra 4. mai («Binding Local Session», nøkkel 13BF…), mens HAVEN brukte en annen privat identitet (D362…, identitetsfilen skrevet 18.09). Svar fra HAVEN ville blitt avvist; ingen test i noen av endene kunne se det.
    - forebygging: En flate som ber eieren signere for agenten sammenligner egen nøkkel med agentens forankring og viser forskjellen før signering, med vei til ny paring (test: `offerIsRefusedHereWhenThisHavenHoldsAnotherKey`, `theOwnerNeverSignsWhatFailedTheCheck`). Sjekk nøkkelkontinuitet før live-test av noe som signeres.
- **lesson.screencapture-from-runner-can-fail** (2026-09-24, minor): `screencapture -l <vindu>` fra jobbløperen ga «could not create image from window» for HAVEN-vinduet, med samme vindus-ID som computer use så.
    - forebygging: Ta bilder av flater med computer use (eller be Kjetil), og ikke planlegg bevis som avhenger av `screencapture` fra løperen før det er målt at det virker den dagen.
- **lesson.sketch-assumed-a-renderer-it-did-not-have** (2026-09-25, major): Skissen v2 (HTML) var venstrestilt, men «Utvid entiteten» i HAVEN viste all tekst sentrert, også etter at hAlignment «leading» var satt.
    - forebygging: Før en skisse godkjennes: finn CellProtocol-committen HAVEN-bygget bruker, les hvordan Text/VStack/HStack rendres der, og list i §3 hva den ikke kan (her: venstrestilt tekst). Et HTML-bilde er ikke bevis for at rendreren kan det samme.
- **lesson.maxwidthinfinity-also-stretches-height** (2026-09-25, minor): En tekst i en listerad ble kuttet med «…» etter fem linjer når en HStack med wrap og maxWidthInfinity sto i samme rad; uten maxWidthInfinity ble teksten hel.
    - forebygging: Ikke sett maxWidthInfinity på elementer i listerader. Se etter «…» i skjermbildet av hver rad med lang tekst, i et smalt vindu.
- **lesson.wrap-gives-each-item-its-ideal-width** (2026-09-25, minor): Knappen «Par agenten med denne HAVEN-en» gikk ut over kortet og ble klippet i et smalt vindu.
    - forebygging: Knapper i vanlig HStack, som kan krympe og bryte teksten; wrap bare for korte merkelapper. Se på flaten i et smalt vindu før den vises fram.
- **lesson.empty-list-keeps-its-slot** (2026-09-25, minor): Tomme lister og tomme tekster ga store hull i «Utvid entiteten».
    - forebygging: Én liste per kort, der cellen bestemmer radene (`kind`) og en rad med en kort linje står der det ellers ville vært tomt. Ingen faste høyder på lister, og ingen tekst på toppnivå som kan bli tom.
- **lesson.pgrep-pattern-must-allow-arguments** (2026-09-25, minor): Byggejobben avsluttet ikke HAVEN, og `open` hentet bare fram det gamle bygget (startet 24.09 17:29) i stedet for å starte det nye.
    - forebygging: Bruk 'HAVEN( |$)' i mønsteret, og skriv ut prosessens starttid etter omstart og sammenlign den med byggetiden før noe vises fram.
- **lesson.computer-use-image-is-not-a-file** (2026-09-25, minor): Skjermbildene av den nye flaten kunne ikke sendes til Kjetil som fil; vinduet var i tillegg på et annet skrivebord og kunne ikke gjøres større i bakgrunnen.
    - forebygging: Planlegg bildebeviset med en vei som gir en fil (Kjetils eget skjermbilde, eller skjermopptakstilgang for løperen), og si det før arbeidet, ikke etter.
- **lesson.text-field-sends-a-string** (2026-09-25, major): Adressefeltet i «Utvid entiteten» kunne aldri starte en forespørsel: Enter ga alltid «Si hvilket scaffold dette gjelder — `audience` …».
    - forebygging: For hvert tekstfelt: en kontraktstest som sender feltets egen payload (.string) til targetKeypath og venter et svar som ikke er feil.
- **lesson.green-gate-must-read-the-last-summary-line** (2026-09-26, major): runde2.sh committet og pushet 399f6d2 med 4 røde tester. Porten grep'et «Executed … with 0 failures» i hele loggen og traff en grønn suites linje lenger opp; siste linje sa «1262 tests, with 2 tests skipped and 8 failures».
    - forebygging: En grønn-port leser bare den siste «Executed»-linjen (tail -1) og krever « 0 failures (0 unexpected)». Sammenligningen gjøres uten pipe (POSIX case), fordi `echo | grep -q` under pipefail kan gi rødt på grønt (SIGPIPE). Porten skriver ut nøyaktig hva den sammenlignet.
- **lesson.module-and-type-share-a-name-in-cellprotocol** (2026-09-26, minor): `CellApple.EntityAnchorCell` og `CellVapor.EntityAnchorCell` kompilerte ikke: «type 'CellApple' has no member 'EntityAnchorCell'». Begge modulene har en type med samme navn som modulen.
    - forebygging: Én fil per modul som importerer bare den ene og gir typen et unikt typealias (TestSupport/AppleEntityAnchorAlias.swift, VaporEntityAnchorAlias.swift). Testfilen importerer ingen av modulene direkte.
- **lesson.host-mutation-without-reading-the-coordination-file** (2026-10-02, major): 30.09 satte en Claude-tråd ut en gren-commit på staging og byttet invitasjonene, med Kjetils ja, men uten claim. En Codex-tråd hadde claim på samme container (HD-0141), staging var reservert for 2026.9.4, og deploykøen trodde i to døgn at staging kjørte forrige utgivelse.
    - forebygging: Før enhver vertsmutasjon: les `_losen-queue/KOORDINERING.md`, kjør `hd coord status`, ta egen claim på en HD-oppgave, og før utsettingen inn i køen etterpå. Test: jobbloggen for utsettingen viser `hd coord status` uten annen claim på samme tjeneste, og egen claim, før første kommando mot verten. Eierens ja til å sette ut erstatter ikke sjekken.
- **lesson.remembered-install-state-is-not-measured** (2026-10-02, minor): En plan sa at agenten på Macen var bygget fra en bestemt gren, og bygde grenvalg og et åpent spørsmål til eieren på det. Agenten var installert på nytt fra `main` av en annen tråd seks dager tidligere.
    - forebygging: Hva som er installert, måles før en plan bygger på det: dato og navn på binærene og sikkerhetskopiene i `bin/`, `launchctl print`, og om commiten er på `origin/main`. Test: påstandstabellen merker installasjonstilstand som hentet med måletidspunkt, aldri som husket.
- **lesson.own-committed-tests-changed-without-asking** (2026-10-03, major): Ti tester tråden selv hadde committet tidligere samme dag, ble endret uten å spørre: tretten endringer, og sju av dem snudde eller fjernet noe en test krevde godtatt.
    - forebygging: En committet test er eksisterende, uansett hvem som skrev den og når. Før hver commit leses testendringene rett fra git; en endring i en committet test er et spørsmål til eieren. Test: skriptet som lister testendringer fra git, viser ingen endring i en committet test uten en godkjenning ført i STATUS.md.
- **lesson.accept-written-from-memory-had-27-errors** (2026-10-03, major): Første utkast til ACCEPT.md og TESTRESULT.md hadde 27 feil da en uavhengig tråd holdt det mot bevisfilene; ett av dem var påstanden om at hver frosset utgave ble angrepet etter at den var satt ut.
    - forebygging: Tall, klokkeslett, commit-numre og sitater i ACCEPT.md og TESTRESULT.md fylles inn fra bevisfilene av kode, og en uavhengig tråd holder hver påstand mot bevisene før eieren får dokumentene. Test: rapporten fra kontrollen ligger blant bevisene, med en dom per påstand.
- **lesson.red-first-claimed-for-tests-that-were-not** (2026-10-04, minor): TESTRESULT.md sa at hver ny eller endret test var kjørt rød først. Tolv endringer i tester som alt fantes, og ti av de 24 nye i første runde, kom inn sammen med koden og var aldri kjørt røde.
    - forebygging: En påstand om alle tester føres per test: «rød først» listes med hvilke tester som fantes i den røde kjøringen, og hvilke som kom til etterpå. Test: antall tester i den røde og i den grønne kjøringen står i TESTRESULT.md, og differansen er forklart.
- **lesson.estimate-assumed-one-attack-round** (2026-10-04, minor): Planen sa «rundt tre og en halv time etter G1». Den siste utgaven var målt på nett 34 timer og 50 minutter etter.
    - forebygging: Et anslag for arbeid som skal angripes av en uavhengig tråd, oppgis per runde, og sier at antall runder er ukjent til første angrep er målt. Test: planen har tid per runde, ikke en sluttid.
- **lesson.full-path-rule-broken-in-short-references** (2026-10-05, major): Kjetil måtte for tredje gang si at filer skal stå med hele stien («Du må legge med hele banen til filer som dette: ACCEPT.md»): meldingene og spørsmålene ved G3 hadde bare filnavnet.
    - forebygging: Hver melding til eieren kontrolleres maskinelt før den sendes: et ord som ender på en filendelse og ikke begynner med en rot, stopper sendingen. Det gjelder hver gang en fil nevnes, også i spørsmål. Test: skriptet som kontrollerer meldinger, gir null funn på hver melding som ber om en port.
- **lesson.file-copied-to-the-mac-was-the-previous-version** (2026-10-05, major): En commit gikk ut med testen, men uten endringen den prøvde: filkopien fra skyøkten til Macen meldte «written», og fila på Macen var forrige utgave. To skript mistet dessuten kjørbar-biten på veien.
    - forebygging: Hver utgave som skal til Macen, legges under et nytt filnavn i utdatamappen. Sjekksummen på Macen sammenlignes med den i skyen i et eget steg, og neste steg (commit eller køjobb) startes ikke i samme kommando. Test: commit-jobben viser «git diff --cached --stat --summary» før commit, og lista over filer og moduser sammenlignes med det som skulle med.
- **lesson.pr-opened-without-reading-the-base-branch-ci** (2026-10-05, minor): PR #30 ble opprettet uten at CI-tilstanden på main var lest: løpet sto til tidsgrensen på 25 minutter av en grunn som hadde stått på main i seks dager, og den første lesningen av loggen, at det stoppet før PR-ens tester hadde startet, ble felt av den uavhengige kontrollen.
    - forebygging: Før en PR opprettes, listes løpene for basisgrenen; har hodet ikke noe grønt løp med samme testskript, rettes det først, eller rettelsen tas med. Før en årsak skrives ned for et rødt løp, leses avsnittet om CI i skillen, og siste linje i en logg kalles ikke stedet det stoppet. Test: skriptet som oppretter en PR, viser siste løp på basisgrenen og stopper når det er rødt.
- **lesson.status-message-sent-before-the-documents-were-checked** (2026-10-06, minor): Dokumentene og meldingen til eieren 06.10 om kvelden skrev slutninger som målinger («haven-deploy ville blitt kjørt med umask 077», «skallet ventet fem sekunder: målt»), gjenga kontrollenes merknader som «en feil» og «alle rettet», utelot ett av fire svar der en vakt ble beskrevet, og ga et klokkeslett for når en kjøring ville være ferdig, uten grunnlag. Meldingen var sendt et kvarter før kontrollen av dokumentene.
    - forebygging: Dokumenter, LES-MEG ved siden av et skript og meldingen til eieren kontrolleres mot kildene av en som ikke har skrevet dem, før meldingen sendes. Ved hver påstand står det om den er målt, lest eller sluttet, og et tidsanslag gis som et spenn med grunnlaget. Test: kontrollrapporten er eldre enn meldingen, og rettelser gjort etter kontrollen er merket som ukontrollert.
- **lesson.commit-file-built-on-a-stale-copy-and-the-check-got-the-same-copy** (2026-10-06, major): README.md i commiten `c5058f49` fikk 172 endrede linjer (104 ut, 68 inn) der rundt 50 nye var ventet: tekst fra tre tidligere commiter falt ut.
    - forebygging: Hver fil i en commit-pakke bygges på git-objektet i foreldercommiten, og skriptet som committer, krever ventet antall linjer inn og ut per fil og stopper ellers. Kontrolltråden får commiten og finner grunnlaget selv. Test: skriptet stopper når forskjellen mot forelderen ikke er den ventede.
- **lesson.brake-file-written-after-the-chain-had-passed-the-brake** (2026-10-06, minor): Bremsefilen ble lagt 13 sekunder etter at kjedeskriptet hadde passert bremsesjekken foran pushen, så en commit med en kjent feil ble pushet.
    - forebygging: Et tall et menneske må lese før neste steg som ikke kan angres, deler kjeden i to jobber, eller skriptet krever tallet selv. Test: kjeden stopper foran pushen når commitens linjetall avviker fra det ventede.
- **lesson.check-ran-before-the-last-numbers-and-did-not-read-the-message** (2026-10-06, minor): Kontrollen av akseptdokumentet ble gjort før de 27 siste kallene var målt, og meldingen til eieren var ikke med. En ny kontroll rett før sending fant åtte ting, blant annet at meldingen la en svakhet til angrepet alene der råsvarene fra nett viste det samme.
    - forebygging: Den siste uavhengige kontrollen kommer etter at siste tall er ført inn, regner tallene på nytt fra råfilene og leser meldingen eieren får. Test: kontrollrapporten er yngre enn siste bevisfil og eldre enn meldingen.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.early-return-rule-changed-what-happens-when-the-lookup-is-down** (2026-10-06, minor): Et spørsmål med et ord fra ordlisten får henvisningen (HTTP 200) også når oppslaget ikke kan nås, der andre spørsmål får 503 eller 403. Det sto verken i spesifikasjonen eller i en test.
    - forebygging: For hver regel som svarer før en avhengighet spørres, sier spesifikasjonen hva som skjer når avhengigheten er nede, og en test holder det fast. Test: en test der avhengigheten er tatt bort, med ventet svar for begge grener.
- **lesson.way-back-was-called-a-way-back-after-dry-runs-only** (2026-10-06, minor): Veien tilbake fra utsettingen er tørrkjørt to ganger, men selve byttet tilbake er aldri kjørt, der spesifikasjonen krever en vei som virker også når siden er nede.
    - forebygging: En vei tilbake er vist når byttet er kjørt, for eksempel mot en egen container med samme image. Ellers står den som «ikke vist» i planen eieren godkjenner. Test: bevis for et gjennomført bytte, eller linjen «ikke vist» i planen.
- **lesson.order-of-steps-changed-to-keep-a-promised-time** (2026-10-06, minor): Utgaven ble satt ut før rettelsen av README.md var committet, mot planen, fordi kontrollen av rettelsen tok 28 minutter der 15 var ventet.
    - forebygging: Planen sier hvilke steg som kan bytte plass når noe tar lengre tid, og kontroller får en hard tidsgrense. Test: hvert planbytte har en linje i STATUS.md med hva som tapes.
- **lesson.correction-to-a-list-removed-words-it-already-caught** (2026-10-06, minor): To rettelser i ordlisten ga nye hull: et unntak som ble sammenlignet etter at ø var brettet til o, tok bort «nøtte», og en innsnevring tok bort «tolererer».
    - forebygging: Hver utgave av en liste kjøres mot alle tidligere eksempler, både ord som skal treffe og ord som ikke skal, og eksemplene ligger som fikstur. Test: en fikstur med ett eksempelord per oppføring og en liste med ord som ikke skal treffe.
- **lesson.rewritten-draft-got-new-errors-where-it-was-rewritten** (2026-10-06, minor): Seks utkast til spesifikasjonen ble lest i fem kontrollrunder som fant 110 ting til sammen. Hver runde fant feil i det som var skrevet om etter den forrige.
    - forebygging: Etter en omskriving kontrolleres det omskrevne på nytt, og eieren får vite når siste utgave ikke er kontrollert. Tall fylles inn av kode. Test: dokumentet sier hvilken utgave kontrollen leste.
- **lesson.known-pitfall-repeated-in-a-small-follow-up-without-lookup** (2026-10-06, minor): Testen for avvik 4 sammenlignet to like svarkonvolutter med `XCTAssertEqual` og var rød mot riktig kode. Den grønne kjøringen fanget det før commit.
    - forebygging: `lookup` kjøres for hvert steg som skriver kode eller tester, også små oppfølginger, og oppgaven til kontrolltråden ber den holde testen mot lærdommene for taggene. Test: commit-trinnet stopper uten grønt bevis for nettopp filene som committes.
- **lesson.full-path-rule-passed-the-checker-in-descriptions-and-file-cards** (2026-10-06, minor): Meldingen som ba om G3, gikk gjennom kontrollskriptet for hele banen, men fem filer ble sendt som kort uten bane i sendingen, og dokumenter ble nevnt med en beskrivelse («akseptdokumentet») før banen sto.
    - forebygging: Hver fil som leveres i samtalen, står med hele banen i meldingen som følger med, og en beskrivelse av en fil får banen ved første nevning. Test: antall leverte filer er lik antall baner i meldingen.
- **lesson.status-did-not-say-status-or-what-to-do** (2026-10-06, major): Eieren 06.10 om statusen han fikk: «Dette sier meg ingenting om hva status er eller hva jeg skal gjøre.» Han skrev selv formålet og spurte hva som gjensto for å få prøvd med de to mottakerne.
    - forebygging: En statusmelding åpner med hvor formålet står for dem det gjelder, så det eieren skal gjøre i nummererte punkter, så leddene som gjenstår. Arbeid på et sidespor kalles et sidespor. Test: kontrolløren får eierens ord fra §0 og svarer på om første avsnitt sier hva mottakerne har fått.
- **lesson.few-steps-was-counted-for-the-recipient-and-not-for-the-owner** (2026-10-07, minor): Utkastet til G1 talte tre håndgrep for mottakeren og skrev «én gang per person» for eieren («ett trykk» i spesifikasjonen bak). Bildet viste to Touch ID per person og en kode å sammenligne, og rekkefølgen på eierens steg sto feil. Kontrollen før framlegget fant det.
    - forebygging: Der «få håndgrep» er et formål, telles håndgrepene for hver part, eieren først, per person og per runde, fra bildene og i rekkefølgen de skjer. Et steg som følger av et forslag, merkes som forslag. Test: et opptak på en ren maskin der håndgrepene er telt.
- **lesson.a-second-safeguard-hid-that-the-first-had-no-test** (2026-10-06, major): Én av 145 innsatte feil, kalt nr. 100 i filnavnene for omkjøringen («fila legges tilbake mens haven-deploy kanskje går»), ble ikke fanget, og alle 133 testene var grønne med den.
    - forebygging: To vern foran samme handling får hver sin test der det andre ikke kan svare. En innsatt feil som ingen test fanger, leses i utskriften før den regnes som ufarlig. Test: for hvert vern finnes et tilfelle der bare det vernet står mellom skriptet og handlingen.
- **lesson.deadline-request-left-out-what-follows-when-it-passes** (2026-10-06, minor): Utkastet til meldingen etter byttet ba eieren godkjenne to forespørsler innen 24 timer, uten å si at invitasjonen da er brukt opp og at en ny trengs (etter kontrollørens lesning: nytt bytte og ny omstart av staging), og uten steget etter: hans godkjenning av mottakernes egne forespørsler. Kontrollen før sending fant det.
    - forebygging: En forespørsel med frist sier hva som skjer når fristen går ut, og nevner hvert senere steg som er eierens. Test: kontrolløren spør for hver frist i meldingen «hva følger hvis den ikke holdes?» og «hva er hans neste steg etter dette?».
- **lesson.question-used-the-repos-words-and-came-back-as-a-question** (2026-10-07, minor): To av fem nummererte punkter til eieren kom tilbake som spørsmål: «Hva gjør assistentidentiteten?» og «Hva mener du med at vedlegg kan gå til main? Vi skal ikke lagre vedlegg i git så forklar hva du mener.»
    - forebygging: Et spørsmål til eieren bruker hans ord og sier hva en ting gjør før det spør om den. Test: kontrolløren leser hvert spørsmål, slik det blir sendt, som en som ikke kjenner repoet, og sier hvilke ord som må forklares.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.shared-swiftpm-cache-lost-its-ownership-marker** (2026-10-08, minor): Første bygg i et nytt CellProtocol-arbeidstre stoppet etter 4 s: haven-swiftpm.sh exit 64, «existing cache lacks the required ownership marker: …/T/haven-swiftpm-bounded/caches/90c10549…».
    - forebygging: Byggeskript for en PDD setter HAVEN_SWIFTPM_CACHE_KEY=<pdd-slug> (egen cache) i stedet for å reparere den delte; koster ett kaldt bygg (6 min for CellProtocol). Test: skriptet skriver cache-key i rapporten.
- **lesson.xctest-stdout-export-interleaves-with-its-own-log** (2026-10-08, minor): En test printet 49 kB JSON til stdout mellom markører for at byggeskriptet skulle klippe den ut; fila ble ugyldig ved byte 49156 — XCTests egen «Test Case '…' passed»-linje lå midt inne i JSON-en.
    - forebygging: En test som skal levere data til et skript, skriver til en fil (NSTemporaryDirectory()) og printer bare stien; skriptet validerer JSON før det kopierer. Og: /usr/local/bin/python3 på Kjetils Mac er en x86-binær («Bad CPU type in executable») under launchd — bruk /usr/bin/python3 eller node i skript.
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
- **lesson.test-asserts-abandoned-rule** (2026-11-16, major): En utdatert test nesten stoppet en riktig retting: den forventet at klient nr. to for samme profil ble avvist, etter at regelen var endret til at den starter. En annen test krevde at standardgrensen 12 signeringer per 60 s slo til, tok 22 minutter og ville feile når grensen heves.
    - forebygging: Når Kjetil endrer en regel: søk i testene etter den gamle verdien, feilen eller kommandoen og endre dem i samme endring. Tester setter selv grenser, kvoter og levetider de trenger.
- **lesson.time-based-test-waits** (2026-11-16, major): Sju tester feilet av og til uten kodeendring: negative påstander over 2,1 s med ekte FSEvents, korte frister (3–5 s) under last, ESRCH-sjekk mot barn som var avsluttet men ikke ryddet, og global tilstand delt i parallelle kjøringer. 32 tester hoppet over i stedet for å bli røde.
    - forebygging: Test filteret eller beslutningen direkte, eller injiser en falsk hendelseskilde. Vent på betingelsen med romslig grense (30 s). Godta zombie som avsluttet. XCTSkip bare for manglende miljø.
- **lesson.alternative-presented-without-searching-for-decisions** (2026-11-18, major): G1-siden for ønskelisten la frem «gruppeeid celle» som et alternativ som ikke fantes og der omfanget ikke var utredet. Kjetil valgte det («Vent på gruppeeierskap»). Først etterpå ble det funnet at han hadde besluttet gruppemodellen to ganger (8.10.2026 og D6 9.11.2026), og at regelmotoren lå på origin/main.
    - forebygging: Når bestillingen navngir et begrep (gruppe, fullmakt, hvelv …): søk etter beslutninger om begrepet i CellProtocol/Docs og i alle PLAN.md/STATUS.md under Deliverables før alternativene skrives. Briefen til lesetråden skal spørre både «hva gjør koden» og «hva er besluttet eller forsøkt», med norske og engelske ord for begrepet.
- **lesson.rgba-getbbox-compares-alpha-only** (2026-11-18, minor): Tre bilder med endret tekst ble slettet som «uendret»: ImageChops.difference(a.convert('RGBA'), b.convert('RGBA')).getbbox() ga None for to rendringer med ulik tekst (Pillow 11.1.0). Med RGB ga samme par en boks.
    - forebygging: Sammenlign piksler i RGB: a.size == b.size and ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox() is None. Prøv sammenligningen på et par som skal være ulikt før den brukes til å slette eller godkjenne noe.
- **lesson.g1-gui-sample-text-drifted-from-cell-text** (2026-11-18, major): G3 ble gitt på en paritetstabell med «0 avvik». I RGB avvek tre av fire bilder: hjelperens melding etter «Prøv» og suffikset «vises nå» sto annerledes i det godkjente bildet enn det cellen faktisk skriver, og plassholderbildet i forhåndsvisningen var et annet enn Playwright-testene bruker.
    - forebygging: G1-GUI-bilder rendres fra den samme eksempeldatafilen som paritetstesten bruker (én fil, i repoet). Tekst som cellen genererer (meldinger, statusrader) kopieres fra cellekoden eller fra en kjøring, ikke formuleres i bildet. Før G3: sammenlign i RGB og se på utsnittet av hvert avvik.
- **lesson.try-await-inside-xctassert-autoclosure** (2026-11-18, minor): 23 kompilefeil i nye AppTests på Macen: `try await` inne i XCTAssertEqual/XCTAssertTrue/XCTUnwrap, pluss `String?` fra sandboxCode brukt som String og to variabler med samme navn i én test. Kostet to ekstra byggerunder i agentkøen (ca. 10 min hver) før push.
    - forebygging: Bind resultatet først (`let value = try await …`) og assert på variabelen; `try XCTUnwrap(value)` etter en egen await. Les nye tester med dette for øye før første Mac-jobb, siden hver runde koster byggetid.
- **lesson.one-element-purpose-per-action-for-the-purpose-driver** (2026-11-18, minor): Planen ga fire knapper (−, +, Neste farge, Prøv) ett felles bladformål. Formålskjøreren klikker første knapp per purposeRef, så bare «−» ville blitt kjørt; de tre andre hadde stått som dekket uten å være prøvd.
    - forebygging: I manifestet får hver handling sitt eget elementformål under bladet (`…try-without-model.nudge-number/.next-color/.try`). Treet i FORMAALSSPEC §1 beholdes; avviket føres i ACCEPT.md.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://contact.communication [draft] — Contact and communication
- purpose://event.participation [draft] — Event participation
- purpose://event.privacy-preserving-networking [draft] — Privacy-preserving event networking
- purpose://questionnaire.campaign.complete [active] — Complete questionnaire campaign
- purpose://questionnaire.admin.authoring [active] — Questionnaire admin authoring
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance
- purpose://governance [active] — Governance
- purpose://access.audit.privacy [active] — Access, audit and privacy
- purpose://questionnaire.access.audit [active] — Questionnaire access audit
- purpose://candidate.game-workshop.project [candidate] — Prosjektadministrasjon for spillene

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.build | purpose://quality.build-and-regression | Prosjektets byggkommando (xcodebuild / swift build / pytest) — angis i PLAN.md. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Prosjektets testkommando; sammenlign antall tester før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Les diff; kryss av i ACCEPT.md. | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.rule-change-updates-tests | purpose://quality.tests-guard-current-rules | For hver endret regel: grep testene for den gamle verdien/feilen/kommandoen; list treff og hva som ble gjort. | TESTRESULT.md#rules | venter |
| test.no-time-only-waits | purpose://quality.tests-guard-current-rules | git diff -U0 | grep -nE 'Task\\.sleep|usleep|Thread\\.sleep' og les hvert treff. | TESTRESULT.md#waits | venter |
| test.no-hidden-skips | purpose://quality.tests-guard-current-rules | git diff -U0 | grep -n XCTSkip og les grunnen i hvert treff. | TESTRESULT.md#skips | venter |
| test.no-access-bypass | purpose://quality.tests-guard-current-rules | git diff -U0 | grep -n 'debugValidateAccessForEverything = true'. | TESTRESULT.md#bypass | venter |
| test.unstable-repeated | purpose://quality.tests-guard-current-rules | swift test --skip-build --no-parallel --filter '<suiter>' minst 10 ganger; tell grønne. | TESTRESULT.md#repeat | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot FORMAALSSPEC.md §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Screenshot fra Porthole/Binding i samme viewport som referansen; lim inn i ACCEPT.md. | ACCEPT.md#parity | venter |
| test.gui.load-time | purpose://gui.surface-loads-in-time | Stoppeklokke/logg-tidsstempel; noter alle tre tider. | TESTRESULT.md#load-time | venter |
| test.skeleton.no-unreachable-elements | purpose://gui.ways-in-are-reachable | xcodebuild -only-testing:BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | purpose://gui.ways-in-are-reachable | Sammenlign §3-radene mot SkeletonReachabilityAudit.reachableActionKeypaths(skeleton). | ACCEPT.md#ways-in | venter |
| test.gui.butler-access | purpose://gui.butler-access-on-every-surface | Bygg inventaret fra faktiske menyer, ruter, konfigurasjoner og direkte innganger. Åpne hver flate og viktige tilstander (tom, fylt, feil, modal/fullskjerm), aktiver Butler med mus/tastatur/touch, prøv tilbakevei og bevaring av utkast. Prøv autentisert, utlogget og utilgjengelig tjeneste; kontroller identitet og at åpning ikke sender sideinnhold. Registrer forventet/observert antall, revisjon, resultat og bevis per rad. Manglende/ikke prøvde flater er ikke bestått. | BUTLER_ACCESS.md; TESTRESULT.md#butler-access | venter |
| test.cell.contract-fixtures | purpose://cell.contract-explicit | python3 checks/validate_contract.py | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | purpose://cell.authorization-honours-keypath | Tre enhetstester navngitt etter tilfellet. | TESTRESULT.md#auth | venter |
| test.cell.stub-scan | purpose://cell.no-empty-stubs | Søk i berørte filer; skriv listen i ACCEPT.md. | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | purpose://cells.dataflow-declared | Tabell kant→kontrakt i PLAN.md. | PLAN.md#dataflow | venter |
| test.cells.capability-audit | purpose://cells.capabilities-declared-with-boundary | Tabell i FORMAALSSPEC.md §0. | FORMAALSSPEC.md#audit | venter |
| test.bok.import-preview | purpose://candidate.bokprosjekt-deltakercelle.register.import | Syntetisk xlsx og csv (40 rader, 3 duplikater, 2 feilrader); forhåndsvisning viser 35/3/2 og lagrer 0 poster før bekreft. | TESTRESULT.md#import | venter |
| test.bok.import-count | purpose://candidate.bokprosjekt-deltakercelle.register | Etter bekreft: antall `EntityRelationRecordV1` med opphav `file-import` og batchID = antall gyldige rader. | TESTRESULT.md#import | venter |
| test.bok.no-leak | purpose://candidate.bokprosjekt-deltakercelle.register.privacy | Syntetiske markører i regnearket; grep server-logg, flow-innhold, repo og modellkall-logg etter markørene: 0 treff. | TESTRESULT.md#privacy | venter |
| test.bok.delete | purpose://candidate.bokprosjekt-deltakercelle.register.privacy | Slett én person og én import; postene og regnearket er borte, også fra lagret objekt. | TESTRESULT.md#privacy | venter |
| test.bok.inform-text | purpose://candidate.bokprosjekt-deltakercelle.register.inform | Invitasjonen inneholder behandlingsansvarlig, formål, kategorier, kilde, rett til innsyn/retting/sletting/protest. | ACCEPT.md#inform | venter |
| test.bok.never-deletes | purpose://candidate.bokprosjekt-deltakercelle.register.inform | Svar «aldri» → posten slettes og ny invitasjon til samme person nektes. | TESTRESULT.md#invite | venter |
| test.bok.invite-batch | purpose://candidate.bokprosjekt-deltakercelle.invite | Inviter 5 av 40; status per person går sendt → åpnet → ja/ikke nå/aldri. | TESTRESULT.md#invite | venter |
| test.bok.join-staging | purpose://candidate.bokprosjekt-deltakercelle.invite.join | Det syntetiske testparet åpner invitasjonen på staging uten konto, lager passkey og står som medlem. | ACCEPT.md#join | venter |
| test.bok.room-ways-in | purpose://candidate.bokprosjekt-deltakercelle.room | Hver av de tre veiene åpner riktig verktøy innen 5 s, tre forsøk. | TESTRESULT.md#room | venter |
| test.bok.analysis-opens | purpose://candidate.bokprosjekt-deltakercelle.room.analysis | Medlem limer inn tekst, argumentkartet vises. | ACCEPT.md#analysis | venter |
| test.bok.writing-opens | purpose://candidate.bokprosjekt-deltakercelle.room.writing | Medlem skriver i delt dokument; det andre medlemmet ser endringen. | ACCEPT.md#writing | venter |
| test.bok.chat-groups | purpose://candidate.bokprosjekt-deltakercelle.room.chat | Alle-samtale + gruppe med 2 av 3; tredje medlem ser ikke gruppen (negativ test). | TESTRESULT.md#chat | venter |
| test.bok.log-events | purpose://candidate.bokprosjekt-deltakercelle.log | Testmedlem gjør 5 handlinger → 5 hendelser med type, tid, referanse, uten innhold. | TESTRESULT.md#log | venter |
| test.bok.log-own-view | purpose://candidate.bokprosjekt-deltakercelle.log | Medlem ser sin egen logg og ikke andres (negativ test). | TESTRESULT.md#log | venter |
| test.bok.quota | purpose://candidate.bokprosjekt-deltakercelle.model-access | Kjøring 11 i samme måned nektes med forklaring; teller vises. | TESTRESULT.md#quota | venter |

## 6. Åpne spørsmål til Kjetil

Bare spørsmål som endrer treet. Anbefaling først.

1. **Kjøp av modellhjelp: egen skive?** Anbefaling: ja. Denne skiven bruker pilottaket (DiMy betaler, 10 kjøringer per medlem per måned, beslutning 18.11). Kjøp krever betalingsleverandør og regulatorisk vurdering, og ville forsinke invitasjonene.
2. **Hva loggen tar med.** Anbefaling: bare metadata (hvem, hvilken handling, når, hvor), ikke innholdet i meldinger og dokumenter. Innholdet ligger allerede i samtalen og dokumentet, med deres egne tilganger.
3. **Rettslig grunnlag og informasjon.** Anbefaling: berettiget interesse for å ha lista (de er allerede deltakere i bokprosjektet), informasjon i første invitasjon, og «aldri» sletter. Er det noen på lista som ikke vet at de er med i bokprosjektet, må vi tenke om igjen.
4. **Kolonnene i regnearket.** Hvilke kolonner har det (for eksempel navn, e-post, institusjon, rolle, kapittel)? Bare overskriftene, ikke innhold. Det avgjør tilordningen og om vi kan lage grupper per kapittel automatisk.
5. **Masterstudentene.** Anbefaling: samme celletype, egen instans per kull med egen import og egen logg, slik at bokprosjektet og studentene ikke ser hverandre.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-11 | Opprettet | purpose_dev.py |
| 1 | 2026-12-11 | §0 audit mot repoene, §1 tre med 13 formål, §2 avgrensning (kjøp ut, logg avgrenset til cellen), §3 sju leveranser, §5 15 tester, §6 fem spørsmål | Claude (prosjekttråd «Bygg celle for bokprosjektets deltakere») |
