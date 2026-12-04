# ACCEPT: G3 for Informasjonssystemer som gruppeentitet

Kontrollert av en uavhengig gjennomgang 2026-12-04; rettinger etter kontrollen er ikke kontrollert på nytt.

Skrevet 2026-12-04. Revisjoner som er testet: CP `81c6223`, PY `9675bba`, GO `6c5f95a`, CS `a4624f42`. Bildene av de faktiske flatene er laget med CP `a6cbdfc`, som bare legger til testen `GroupAcceptStatesWriterTests` oppå `81c6223` (`images/accept/README.md`, punkt 1; `git log` i `/home/user/cpwt/group-entity` viser `a6cbdfc` over `81c6223`, og `git status` er tom). Bevis for hver rad står i `accept-evidence.json` (49 rader: 8 kontraktrader, 41 tester). Det som ikke har bevis i en fil eller en kommando, er merket «uten bevis».

## 1. Hva du kan godkjenne nå

G3 er ikke klar til godkjenning. Ingen av de 8 radene i forventningskontrakten (§3) er oppfylt: 5 er delvis og 3 er ikke oppfylt. Av de 41 avledede testene (§5) er 18 oppfylt, 12 delvis, 10 ikke oppfylt og 1 blokkert (opptelling av `accept-evidence.json`). De 18 er oppfylt bare på Linux. Ingenting av iterasjon 5 og 6 er kjørt på Mac-en, og ingenting ligger på staging. Begge deler er oppgitt av orkestratoren, og ingen fil bekrefter eller avkrefter dem (uten bevis), og det finnes ingen PR-er for grenene fra iterasjon 6 (`accept-evidence.json`, `contract.prs`). Flatene er heller ikke like de godkjente v2-bildene (avsnitt 3).

**Anbefaling:** Godkjenn ikke full G3 nå. Vil du ha en delport, kan du si ja til «bygget og testet på Linux» for logikken: de 18 testene i avsnitt 4 som er merket oppfylt. Den delporten dekker ikke flatene, Mac, staging eller PR-er. Full G3 kommer etter at forskjellene mot v2 er rettet eller godtatt av deg, Mac-vinduet (I6-9) er kjørt, og gruppa er prøvd på staging (avsnitt 6).

### Testkjøringer

| Kjøring | Revisjon | Resultat | Bevis |
|---|---|---|---|
| Swift 6.1, hele Linux-porten | CP 81c6223 | 989 tester, 1 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-whole-rule.log:2544` |
| Swift 6.4, hele Linux-porten | CP 81c6223 | 989 tester, 1 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test64-whole-rule.log:2543` |
| Swift 6.1, filteret `ge-filter-full.txt` | CP 81c6223 | 599 tester, 1 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-full-rule.log:1409` |
| pytest, kjørt på nytt 4.12 | PY 9675bba | 568 bestått | `bevis/py-g3.log` (siste linje) |
| go test, kjørt på nytt 4.12 | GO 6c5f95a | 121 PASS, 0 FAIL, 1 SKIP (toppnivå) | `bevis/go-g3.log` |
| CellScaffold-riggen, Swift 6.1 | CS a4624f42 | 85 tester, 0 feil | `/home/user/orgrig/rule-t61.log:769` |
| Skriving av flatetilstand (`HAVEN_WRITE_ACCEPT_STATES=1`) | CP a6cbdfc | 1 test, 0 feil, 4,7 s | `images/accept/tilstander/test61-accept-states.log` |

Den hoppede Swift-testen er `InteropFixturesV1Tests.testWriteInteropFixturesV1` (TESTRESULT.md, avsnittet `v2-rule-line`). Python- og Go-loggene er kopiert til `bevis/`.

## 2. Forventningskontrakten (§3), rad for rad

| # | Forventet | Faktisk | Bevis | Status |
|---|---|---|---|---|
| 1 | Eierflaten «Informasjonssystemer», fylt (to eiere, tre roller utstedt) | Samme flate rendres fra den ekte cellen, men innehavere vises som `did:key:…`, journalen har 19 rader mot 3, trukket rad mangler dato og hvem som trakk. CS App-målet er ikke bygget. | `images/accept/README.md` (gruppe-eier-fylt); TESTRESULT.md:323, 406-407 | Delvis |
| 2 | Eierflaten med ventende forslag («Petter som eier, trenger din godkjenning») | Kravlinja er lik v2. Tittel, sammendrag, innehaver og journal avviker. | TESTRESULT.md:397, 404-405; `images/accept/README.md` (gruppe-forslag); `images/accept/tilstander/sjekk-v2-mot-faktisk.json` | Delvis |
| 3 | Gi rolle til en student | Felt, valg, regellinje og knapper er like. «Ref. …», «, har akseptert invitasjonen» og kort gruppenavn mangler. | TESTRESULT.md:399, 408; `images/accept/README.md` (gi-rolle) | Delvis |
| 4 | Studentens visning av egen rolle, gyldig og tilbaketrukket | Flaten «Mine roller» finnes ikke. Cellen har ingen tilstand under `myRole.*`; `credentials.mine` gir bare rå bevis. | TESTRESULT.md:409; `images/accept/tilstander/credentials-mine.faktisk.json` | Ikke oppfylt |
| 5 | Gruppa finnes på staging med policy v1 (Kjetil) og v2 (Kjetil + Petter) | Ingenting på staging (uten bevis i fil). Ingen seksjon `e2e` i TESTRESULT.md. Porten I6-8 er ikke kjørt. | `accept-evidence.json` (`contract.staging`); PLAN-TILLEGG_ITERASJON6.md:169-181 | Ikke oppfylt |
| 6 | Samme vilkår, samme svar i Swift, Python og Go (3 × 5) | Felles tabell med 7 scenarioer, grønn i alle tre. «Fremmed» er ikke egen rad, og det finnes ingen seksjon `condition-interop` med 3 × 5-tabellen. | TESTRESULT.md:57, 60; py-g3.log; go-g3.log (`TestAccessMatrixMatchesSharedTable`) | Delvis |
| 7 | (Iterasjon 6) Merkelapper per språk, aldri rå id; bilder `*-v2.png` | Merkelappene er testet (`GroupLocalizedLabelsTests` 15 tester, 0 feil), men ikke vist på en kjørende flate. Raden i §3 sier fortsatt «ikke rendret», men v2-bildene ble rendret og godkjent 3.12. | `/home/user/cpwt/ge-gate/test61-whole-rule.log:1410`; STATUS.md:8; FORMAALSSPEC.md:135 | Delvis |
| 8 | PR-er: CellProtocol, CellScaffold, Binding, PyCellProtocol og GoCellProtocol | Ingen PR for grenene fra iterasjon 6. CP 81c6223 har 0 check-runs. Binding-repoet ga HTTP 403 i økta. | `accept-evidence.json` (`contract.prs`, gh api 4.12) | Ikke oppfylt |

<a id="parity"></a>
## 3. Flatene side om side med v2

Venstre side i hvert bilde er det godkjente v2-bildet, høyre side er det den ekte gruppecellen viser. Cellens egne skjeletter er byte-like med `skeleton/gruppe.v2.json` og `skeleton/gi-rolle.v2.json` (`cmp`, `images/accept/README.md` punkt 5), så alle forskjeller kommer fra tilstanden cellen lager. Tidene er testklokkas (start 2026-12-02 12:00 UTC).

Merking: **rettes** betyr at jeg vil gjøre flaten lik v2. **trenger ditt ja** betyr at avviket enten ikke kan gjøres likt, eller at jeg foreslår å beholde det. **rettet** betyr at det er gjort, med bevis i `TESTRESULT.md` #g3-rettinger og bildene laget på nytt fra CellProtocol `4b8d851` (etter gjennomgangen av `df93642`; avsnittet «Etter gjennomgangen» i #g3-rettinger).

`render-files.js` stopper nå også når en tekstnode går utenfor boksen sin, blir klippet eller går forbi sidekanten (`images/accept/README.md` punkt 6). Alle 10 faktiske bilder går gjennom. Den varsler også (uten å stoppe) når et tidspunkt brytes over to linjer på laptop; det skjer i ett faktisk bilde og i ingen v2-bilder (gruppe-eier-fylt under). Ingen forbudt tekst fra `sjekk.v2.json` ble funnet (`images/accept/tilstander/sjekk-v2-mot-faktisk.json`).

### gruppe-forslag

Bilder: `images/accept/gruppe-forslag-laptop-side-om-side.png`, `images/accept/gruppe-forslag-iphone-side-om-side.png`

| Forskjell | Merking |
|---|---|
| Tittel: var «Endre policy (v2)». Nå «Legg til Petter Nielsen som eier (policy v2)», som v2. Egne tittelkoder for eier lagt til, eier fjernet og avtale byttet (`proposal.title.owner-add`, `owner-remove`, `agreement`), med `proposal.title.policy-amend-version` som reserve. | rettet |
| Sammendrag: nå «Sammendraget hvelvet har laget, vist på norsk: Petter Nielsen (identitet …V7JA) får rollen «Eier» fra i dag. Policy v1 blir v2. … Ref. ccab·37.», i v2-rekkefølgen. Det signerte sammendraget er uendret (kode med id-er); bare visningen er endret, lik i CP, PY og GO (nye fixturer `role-revoke.one`, `policy-amend.today`, `policy-amend.journal`). | rettet |
| Setningen «Endrer hvem som bestemmer: Endre policy eller eiere.» står ikke i v2. Den kommer fordi kvorumet «alle eiere» regnes om fra 1 til 2. | trenger ditt ja (beholde eller ta ut) |
| Fingeravtrykk: faktisk «Ref. ccab·37.», v2 «Ref. 7f3a·c2.». v2-verdien er oppdiktet; en ekte verdi kan aldri bli lik. `sjekk.v2.json` krever den oppdiktede. | trenger ditt ja (sjekken bør godta mønsteret «Ref. xxxx·xx.») |
| Utløp 09.12.2026 mot 25.11.2026: sju dager fra testklokka. | trenger ditt ja (godta testklokkas datoer) |
| «Policy v1 · siden 01.12» og «eier siden 01.12»: årsaken er funnet, og det er ikke en feil. Policy v1 gjelder fra definisjonens `sealedAt` (2026-12-01T00:00Z, 01:00 i Oslo); hvelvet fører opprettelsen i journalen på samme tid. Testklokka starter etterpå (02.12). | rettet (ingen feil; forklart) |
| Innehaver vises som «Sara Nilsen», ikke `did:key`. Navnet kommer bare fra det eierne har vedtatt: medlemmene i policyen, og mottakerbeskrivelsen i et forslag hvelvet har signert (beskrivelsen vertens mottakeroppslag ga, eller den forslaget ble sendt med). Beviset har ikke noe visningsnavn. Et avvist, utløpt, feilet eller ventende forslag gir ingen navn andre steder; senere vedtak går foran tidligere, og policyen går foran. Uten navn vises «identitet …xxxx». (Før gjennomgangen sto det «visningsnavnet i beviset», og navn ble tatt fra alle forslag, første vinner.) Bevis: `testANameFromAProposalTheOwnersTurnedDownNamesNobody`, CP `4b8d851`. | rettet |
| Ett suffiks per identitet: de fire siste tegnene i nøkkelens `did:key`, overalt (mottakerlinja i Gi rolle, sammendraget godkjenneren ser, rollerader, journal, eiere). Før viste policy-sammendrag uuid-suffiks og rolle-sammendrag DID-suffiks, så samme person fikk to suffiks mellom skjema og godkjenning. Petter er nå «…V7JA» (var «…0006»). Bevis: `testTheRecipientLineAndThePendingSummaryShowTheSameIdentitySuffix`; fixturene `group.summary-text.policy-amend*` like i CP, PY og GO. | rettet |
| «fra i dag» også dagen etter forslaget: et sammendrag sier at noen får en rolle fra den seneste av `validFrom` (tiden forslaget ble laget) og tiden det leses, som «eier siden» som sier signeringsdagen. Før sa kortet «fra 02.12.2026» når Kjetil leste det 03.12. Bevis: ny fixtur `group.summary-text.policy-amend.after` (CP=PY=GO) og testen i `GroupEntityCellSurfaceTests` som leser kortet 20 timer senere. | rettet |
| Ingenting kuttes på iPhone (bilde og ny sjekk). | rettet |
| Journal: tre rader som v2: «Gruppa opprettet med policy v1 (Kjetil eneste eier)», «Rollen «Forsker» gitt til Sara Nilsen, godkjent av Kjetil», «Forslag: Legg til Petter Nielsen som eier (policy v2)». | rettet |
| Den siste journalraden bruker forslagets tittel: «Forslag: Legg til Petter Nielsen som eier (policy v2)» mot v2 «Forslag: Petter Nielsen som eier». | trenger ditt ja (ny ordlyd) |
| `sjekk.v2` mangler nå bare «Policy v1 blir v2. Ref. 7f3a·c2.» (setningen og fingeravtrykket over). | følger av radene over |

### gruppe-eier-fylt

Bilder: `images/accept/gruppe-eier-fylt-laptop-side-om-side.png`, `images/accept/gruppe-eier-fylt-iphone-side-om-side.png`

| Forskjell | Merking |
|---|---|
| Innehaverne vises som Sara Nilsen, Sara Nilsen, Ola Student, Testkonto 3; ingen kuttes på iPhone. | rettet |
| Rekkefølge: eldste først, som v2 (rekkefølgen i journalen). | rettet |
| «gitt av Petter Nielsen» mot «gitt av Petter» (fullt visningsnavn). | trenger ditt ja (fullt navn eller fornavn) |
| Trukket rad: «trukket 03.12» og «Student · MasterHAVEN26 · trukket av Petter Nielsen», som v2 bortsett fra dato og fullt navn. | rettet |
| Policy v2 sto «siden 02.12.2026»: en feil. Datoen var tiden forslaget ble laget. Nå er det tiden hvelvet signerte policyen («siden 03.12.2026»), og Petter «eier siden 03.12». | rettet |
| Journal: sju rader, én per vedtak, med hvem som godkjente; v2 viser tre. | rettet |
| «rolle(r)» står ikke lenger: én rolle sies «trekker tilbake rollen …», flere «trekker tilbake {count} roller …»; journalen sier «Rollen «Student» trukket for Testkonto 3, godkjent av Petter Nielsen». | rettet |
| Policy-raden: «Policy v2: Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere. Godkjent av Kjetil.» mot v2 «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil». | trenger ditt ja (følger setningen om kvorum, og ny ordlyd) |
| Laptop: tidspunktet i policy-raden brytes på to linjer («03.12» / «09:11»), og tekstkolonnen i den raden starter lenger til venstre enn i de andre. I v2 brytes aldri et tidspunkt på laptop. Tekstsjekken stoppet ikke fordi teksten brytes, ikke klippes; `render-files.js` varsler nå om det. Rettingen er en endring i skjelettet (fast bredde eller ingen bryting for «when»), altså G1-GUI. Samme ujevne kolonne på iPhone. | trenger ditt ja (skjelettendring) |
| Journalrader for forslag som ikke ble signert (venter, avvist, utløpt, ikke signert) sier hvem og hvilken rolle: tittel uten verdier («Gi rolle», «Trekk tilbake rolle») er byttet med sammendraget i journalform, f.eks. «Avvist av petter: Informasjonssystemer gir rollen «Forsker» til …». Opptak og fjerning av medlem har egne titler («Ta opp medlem», «Fjern medlem»), ikke «Endre policy». Ikke synlig i bildene (scenarioet har ingen slike rader). Bevis: `testANameFromAProposalTheOwnersTurnedDownNamesNobody`, `testAModeratorAdmitsAMemberThroughTheGroupsLogAndVault`. | rettet |
| Godkjenninger som er registrert på et forslag som fortsatt venter, står ikke i journalen (endret i `df93642`, som v2). | trenger ditt ja (bekreft at de ikke skal vises) |
| Høyde: følger journalen (sju rader mot tre). | følger journalen |
| `sjekk.v2` mangler bare «trukket 19.11» (testklokka). | trenger ditt ja (godta testklokkas datoer) |

### gi-rolle

Bilder: `images/accept/gi-rolle-laptop-side-om-side.png`, `images/accept/gi-rolle-iphone-side-om-side.png`

Likt: feltene, valgene, regellinja og knappene. Ingen tekst er kuttet.

| Forskjell | Merking |
|---|---|
| Mottakerlinja sier «, har akseptert invitasjonen» når vertens mottakeroppslag vet det (`invitationAccepted`, ny kode `recipient.resolved-accepted`). CellScaffold sitt oppslag vet det ikke ennå og viser linja uten. | rettet (i cellen; verten gjenstår) |
| Mottakerens suffiks er «…VDdu» mot «…19ae». Det er nå de fire siste tegnene i Olas `did:key`, det samme suffikset godkjenneren ser i sammendraget (før: uuid-suffikset «…0002», som ikke var det godkjenneren så). | trenger ditt ja (godta testidentitetens suffiks) |
| Mottaker uten visningsnavn: linja sier «identitet …xxxx» (ny kode `recipient.resolved-unnamed`) og forhåndsvisningen «… bekrefter at identitet …xxxx har rollen …». Før kunne vertens «Uten navn» stå i den signerte forhåndsvisningen; CellScaffold-oppslaget gir nå tom etikett, og cellen bruker aldri etiketten som navn. Bevis: `testARecipientWithoutANameIsShownByTheirSuffixNotTheHostsLabel` (CP), `testGiRolleResolvesAnIdentityIDThroughTheHostsResolver` (CS `5e172462`). | rettet |
| Forhåndsvisningen sier «Informasjonssystemer bekrefter at Ola Student …», som v2. | rettet |
| Fingeravtrykket står: «Ref. d60c·ca.», av det sammendraget som blir signert (`previewFingerprint`; testen sjekker at det er likt forslagets). | rettet |
| `sjekk.v2` mangler «Ref. 2b9e·41.». | trenger ditt ja (samme som for forslaget: mønster i stedet for oppdiktet verdi) |

### Mine roller (gyldig og trukket)

Bilder: `images/accept/min-rolle-gyldig-laptop-side-om-side.png`, `-iphone-`, `images/accept/min-rolle-trukket-laptop-side-om-side.png`, `-iphone-`.

| Forskjell | Merking |
|---|---|
| Tilstanden finnes nå: `credentials.mine` i gruppecellen (CellBase, der designet legger innehaverens tilgang) svarer med `state` som skjelettet leser (tittel, status, utsteder, gyldighet, merknad om trukket rolle), alt fra meldingskoder. `sjekk.v2` er ok for begge. | rettet |
| Linja «Brukes av: …» mangler: ingen kilde vet hvilke celler som bruker en rolle. Ingen tekst er diktet opp. | trenger ditt ja (ta ut av v2 eller vente på en kilde) |
| Ingen celle binder ennå navnet `myRole`, som skjelettet leser fra. Bildene er laget med svaret lagt under `myRole`. | trenger ditt ja (hvor flaten skal bo: egen innehavercelle eller referanse i CellScaffold) |
| Datoer fra testklokka (03.12 mot 19.11). | trenger ditt ja (godta testklokkas datoer) |

## 4. Avledede tester (§5)

| Test | Status | Bevis |
|---|---|---|
| test.ge.e2e | Ikke oppfylt | Ingen seksjon `e2e` i TESTRESULT.md; ingenting på staging (uten bevis i fil) |
| test.ge.genesis | Oppfylt (Linux) | `OrganizationGenesisTests` 16/0, `test61-whole-rule.log:2008`; PY 568, GO 121 PASS; TESTRESULT.md:48 |
| test.ge.no-same-entity | Oppfylt (Linux) | `OrganizationGenesisTests.swift:88`; `test61-whole-rule.log:2008`; TESTRESULT.md:49 |
| test.ge.owners-rules | Oppfylt (Linux) | TESTRESULT.md:51; `GovernancePolicyEvaluatorTests` 17/0, `test61-whole-rule.log:791` |
| test.ge.ownership-templates | Oppfylt (Linux) | `GroupQuorumPerAccessTests` 7/0, `test61-whole-rule.log:1679`; TESTRESULT.md:155, 158, 256, 277 |
| test.ge.policy-chain | Oppfylt (Linux) | `GroupCellStackTests` 1/0, `test61-whole-rule.log:830`; TESTRESULT.md:155, 282. Py/Go chain-negative ikke vist på nytt etter TESTRESULT.md:52 |
| test.ge.vault-negative | Delvis | `OrganizationVaultTests.swift:51`, `OrganizationVaultCellSigningTests.swift:290`; `test61-whole-rule.log:2205, 2122`. Utløpte forslag er testet i styringslogikken: `GovernancePolicyEvaluatorTests.swift:149` (`testExpiredProposalIsRefused`, venter `.proposalExpired`) og `GroupEntityCellProposalTests.swift:754` (`testPendingProposalExpiresWhenPolicyOrStatusListMoved`). Ingen test prøver et utløpt forslag mot selve signeringen i hvelvet |
| test.ge.journal | Oppfylt (Linux) | `OrganizationVaultRestoreTests` 13/0, `test61-whole-rule.log:2188`; TESTRESULT.md:54 |
| test.ge.approve-binding | Blokkert | Venter på Mac-vinduet ditt (I6-9), PLAN-TILLEGG_ITERASJON6.md:38 |
| test.ge.approve-web | Delvis | CS 85/0, `/home/user/orgrig/rule-t61.log:769`. App-ruten ikke bygget (TESTRESULT.md:323), klienten ikke endret (TESTRESULT.md:327) |
| test.ge.role-vc-fixture | Oppfylt (Linux) | `diff -r` FX mot PY og GO: ingen forskjell, 221 filer (TESTRESULT.md:389); TESTRESULT.md:55 |
| test.ge.revoke-next-access | Oppfylt (Linux) | `GroupRoleCredentialCheckTests.swift:224, 569`; 11/0, `test61-whole-rule.log:1757`; TESTRESULT.md:56 |
| test.ge.status-offline | Delvis | 12/0, `test61-whole-rule.log:1805`. Koden er `revocation_status_unknown`, ikke `role_status_unknown` (`org.access-matrix.json:47`); ingen telling av nettverkskall funnet (uten bevis) |
| test.ge.condition-interop | Delvis | 7 scenarioer i alle tre (TESTRESULT.md:57); «fremmed» og 15-raders tabell mangler |
| test.ge.issuer-not-trusted | Oppfylt (Linux) | `OrganizationVaultTests.swift:163`; scenario `issuer-not-trusted`; TESTRESULT.md:58 |
| test.ge.owns-cells | Oppfylt (Linux) | `GroupEntityCellTests` 39/0, `test61-whole-rule.log:1172`; `GroupOperatorControlTests` 6/0, `:1612` |
| test.ge.many-groups | Oppfylt (Linux) | `GroupCoexistenceTests` 6/0, `test61-whole-rule.log:845`; `GroupBindingTests` 3/0, `:825`. Navnet `GroupEntityCellHardeningTests` i filteret matcher ingen klasse i loggen |
| test.ge.cellbase-build | Delvis | Lokal port exit 0 (`status61-whole-rule`, `status64-whole-rule`); 0 filer med `import Vapor` i CellBase. Ingen CI på 81c6223, macOS ikke kjørt, CS App ikke bygget |
| test.ge.generic-consumer | Oppfylt (Linux) | `GroupTrustListingTests` 10/0, `test61-whole-rule.log:1887`; `GroupStatusMirrorTests` 12/0, `:1805` |
| test.ge.role-node | Oppfylt (Linux) | `GroupRoleNodeTests` 9/0, `test61-whole-rule.log:1778`; TESTRESULT.md:229, 289 |
| test.ge.access-in-agreement | Oppfylt (Linux) | `GroupMembershipCellTests` 14/0, `test61-whole-rule.log:1450`; `GroupEntityAuthNegativeTests` 10/0, `:1035`; TESTRESULT.md:224-231 |
| test.ge.quorum-per-access | Oppfylt (Linux) | `GroupQuorumPerAccessTests` 7/0, `test61-whole-rule.log:1679`; TESTRESULT.md:154, 290 |
| test.ge.localized-labels | Oppfylt (Linux) | `GroupLocalizedLabelsTests` 15/0, `test61-whole-rule.log:1410`; TESTRESULT.md:185-195, 291, 358. Skann av svar fra kjørende App ikke gjort |
| test.ge.context-lookup | Ikke oppfylt | Hører til I6-10, etter første ekte genesis (PLAN-TILLEGG_ITERASJON6.md:45); 0 treff på `ContextLookup` |
| test.ge.ids-before-genesis | Delvis | 221 filer byte-like (TESTRESULT.md:389), malen dekodes (TESTRESULT.md:365). Katalog og ledger på staging og andre noder ikke lest (I6-8), uten bevis |
| test.ge.profile-honest | Ikke oppfylt | Inspeksjonen er ikke gjort; se avsnittet `profil` under |
| test.ge.consumers-linked | Ikke oppfylt | Inspeksjonen er ikke gjort; forbrukernotatet `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/iterasjon6-forbrukernotat.md` nevner ikke #44, #45 eller Mistral (`grep -c -E "#44|#45|Mistral"` gir 0, kjørt på nytt 2026-12-04) |
| test.build | Delvis | CP bygg exit 0, CS-testmål 85/0, PY 568, GO 121 PASS. CS App, Binding og CellApple ikke bygget |
| test.regression | Delvis | CP 989/1/0 mot grunnlinje 933/1/0, PY 568 mot 492, GO 121 mot 112 (TESTRESULT.md:85-89). Mac-kjøringen mangler |
| test.docs-updated | Ikke oppfylt | Docs-fila sist endret i `724302e`, før iterasjon 6; Book 07 nevner ikke Informasjonssystemer |
| test.status-current | Delvis | STATUS.md stoppet 3.12 med grenlinje `724302e` (STATUS.md:28, 46), mens CP står på `81c6223` |
| test.gui.reference-image-exists | Delvis | `python3 purpose_dev.py validate` kjørt fra `Tools/PurposePackages` (ellers feiler importen) gir 7 feil i alt. 2 av dem gjelder denne PDD-en: `contract/` og `dataflow.md` mangler i PDD-mappen. De 5 andre gjelder lærdommer med en `purposeRef` som ikke finnes |
| test.gui.parity | Ikke oppfylt | Avsnitt 3; TESTRESULT.md:403-409. Binding og kjørende web ikke sammenlignet |
| test.gui.load-time | Ikke oppfylt | Ingen måling (uten bevis) |
| test.skeleton.no-unreachable-elements | Ikke oppfylt | `testNoLocalSurfaceHidesItsOwnWaysIn` gir 0 treff i CP og CS |
| test.skeleton.purpose-actions-reachable | Ikke oppfylt | Ingen test for gi rolle, trekk rolle, godkjenn og avvis i `reachableActionKeypaths`; se avsnittet `ways-in` |
| test.cell.contract-fixtures | Oppfylt (Linux) | `GroupEntityContractFixtureTests` 4/0, `OrganizationVaultCellContractFixtureTests` 3/0, `GroupMembershipCellContractFixtureTests` 3/0 (`test61-whole-rule.log:1183, 2056, 1419`) |
| test.cell.auth-negative | Oppfylt (Linux) | `GroupEntityAuthNegativeTests` 10/0, `test61-whole-rule.log:1035`; negative fixturer med `purpose://prompt.unknown` |
| test.cell.stub-scan | Ikke oppfylt | Skannet er ikke gjort; se avsnittet `stubs` |
| test.cells.dataflow-matches-contracts | Delvis | Bare kort dataflyt i PLAN.md: punktet om `dataflow.md` på linje 45, overskriften «Dataflyt (kort)» på linje 49 og kanttabellen fra linje 51; `dataflow.md` mangler |
| test.cells.capability-audit | Delvis | FORMAALSSPEC.md:46-55 er fra iterasjon 1 og ikke oppdatert |

Alle `test61-whole-rule.log`-stier ligger i `/home/user/cpwt/ge-gate/`. «Oppfylt (Linux)» betyr at ingen av dem er kjørt på Mac-en.

<a id="profil"></a>
### Profil (test.ge.profile-honest)
Ikke gjort. Profil-JSON og flatebilder er ikke inspisert.

<a id="consumers"></a>
### Forbrukere (test.ge.consumers-linked)
Ikke gjort. CPD #44, #45 og Mistral-spesifikasjonen er ikke sjekket for en rad som peker hit.

<a id="docs"></a>
### Dokumentasjon (test.docs-updated)
Ikke oppdatert; se tabellen.

<a id="status"></a>
### STATUS.md (test.status-current)
Delvis; se tabellen. G3-linja er oppdatert med at denne fila er levert.

<a id="ways-in"></a>
### Veier inn (test.skeleton.purpose-actions-reachable)
Ikke gjort. Ingen test eller inspeksjon for gruppe- og gi-rolle-flaten.

<a id="stubs"></a>
### Tomme handlere (test.cell.stub-scan)
Ikke gjort. Ingen skann for no-op-handlere.

## 5. Ordlyd som trenger ditt ja

Fra TESTRESULT.md:401 (avsnittet `v2-rule-line`, merket «ordlyd jeg har funnet på»):
- Engelsk `requires.all-only-you`: «all owners, which is only you now».
- Engelsk `proposal.rule.none-approved`: «{rule}: needs {requires}. Nobody has approved yet.».
- Norsk `proposal.rule` med én eller flere godkjent: «Krever {requires}. {approved} har godkjent.» (bare null-varianten står i v2).
- At `{rule}` kan utelates på kravlinja.
- Forhåndsvisningen uten kull: «{group} bekrefter at {who} har rollen «{role}», gyldig til …», som v2 ikke viser.

Fra I6-6 (TESTRESULT.md, «Ikke kjørt eller ikke gjort»), forvalg som ikke er ordlyd, men som du ikke har sagt ja til:
- Godkjennerens språk er definisjonens `locale` (nb-NO); språk per godkjenner er ikke laget.
- Godkjenning skjer i definisjonens `ownerRoleID`; bytter en policyendring den, avvises godkjenninger til definisjonen følger etter.

Fra I6-3 (TESTRESULT.md, «Merknader»): fingeravtrykket er SHA-256 av sammendraget, tre første byte, vist som `xxxx·xx`.

Tekst som står på de faktiske flatene, ikke i v2, og som jeg ikke fant noen godkjenning for (CP `fixtures/interop/v1/group-labels.v1.json`):
- «Endrer hvem som bestemmer: {actions}.» (linje 654)
- «{group} trekker tilbake {count} rolle(r): {credentials}. Statusliste nr. {sequence}.» (linje 749)
- «Tom statusliste ved opprettelsen.» (linje 764)

## 6. Det som gjenstår før full godkjenning, i rekkefølge

1. Du svarer på punktene merket «trenger ditt ja» i avsnitt 3 og ordlyden i avsnitt 5.
2. Flatene rettes i CP (tittelkode, sammendrag i v2-form, journal med én rad per vedtak, navn i stedet for did, trukket rad med dato og hvem, rekkefølge, «rolle(r)», gi-rolle med Ref, kort gruppenavn og invitasjonsstatus), med nye fixturer i PY og GO. Årsaken til datoene «siden 01.12» og «siden 02.12» finnes først. Flaten «Mine roller» bygges. Bildene i `images/accept/` lages på nytt.
3. Manglende tester på Linux: utløpt forslag i hvelvet, telling av nettverkskall og valg av årsakskode i status-offline, «fremmed» og 15-raders tabell i condition-interop, `testNoLocalSurfaceHidesItsOwnWaysIn` og `reachableActionKeypaths` for gruppeflatene.
4. Papirene: Docs og Book 07, `dataflow.md`, `contract/`, ny kapabilitetsaudit, rad 7 i §3 («ikke rendret»), STATUS.md, og inspeksjonene for profil, forbrukere og tomme handlere.
5. Mac-vinduet ditt (I6-9): CP full suite og TSan, BindingTests (approve-binding), CS App-målet, Binding og CellApple.
6. PR-er for grenene fra iterasjon 5 og 6, og CI som kjører på dem. Agenten åpner ikke PR-er.
7. Porten I6-8: katalog og ledger på staging og andre noder leses før fletting.
8. Staging (din beslutning): genesis med policy v1, Petter som testidentitet, policy v2, e2e i web og Binding, tre målinger av lastetid, og side om side fra kjørende web og Binding.
9. I6-10 (oppslag fra kontekst) etter første ekte genesis.
