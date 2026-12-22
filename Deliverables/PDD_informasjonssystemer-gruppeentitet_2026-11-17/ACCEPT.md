# ACCEPT: G3 for Informasjonssystemer som gruppeentitet

**G3 godkjent av Kjetil 2026-12-05 01:48Z: «Gjør alle anbefalingene. G3 godkjent - jeg legger meg»** (`accept-updates/kjetil-svar-2026-12-05.md`). Hva som ble gjort, og hva som fortsatt ikke er gjort, står i avsnitt 9. Teksten i avsnitt 1 til 8 er standen før godkjenningen, med radene som var «trenger ditt ja» oppdatert.

Kontrollert av en uavhengig gjennomgang 2026-12-04; endringer etter kontrollen er ikke kontrollert på nytt.

Skrevet 2026-12-04, oppdatert samme dag etter «Fortsett» (avsnitt 7). Revisjoner som er testet nå: CP `7090ad4`, PY `47d167f`, GO `a4025fb`, CS `63fdc731` (CS pinner fortsatt CP `4b8d851`; `git diff --stat 4b8d851 7090ad4 -- Sources` er tom). Første versjon av fila gjaldt CP `81c6223`, PY `9675bba`, GO `6c5f95a`, CS `a4624f42`. Bildene av de faktiske flatene er laget med CP `a6cbdfc`, som bare legger til testen `GroupAcceptStatesWriterTests` oppå `81c6223` (`images/accept/README.md`, punkt 1; `git log` i `/home/user/cpwt/group-entity` viser `a6cbdfc` over `81c6223`, og `git status` er tom). Bevis for hver rad står i `accept-evidence.json` (49 rader: 8 kontraktrader, 41 tester). Det som ikke har bevis i en fil eller en kommando, er merket «uten bevis».

## 1. Hva du kan godkjenne nå

G3 er ikke klar til godkjenning. Ingen av de 8 radene i forventningskontrakten (§3) er oppfylt: 6 er delvis og 2 er ikke oppfylt. Av de 41 avledede testene (§5) er 25 oppfylt, 11 delvis, 4 ikke oppfylt og 1 blokkert etter 05.12 (før: 23, 13, 4, 1; opptelling av `accept-evidence.json`). De 25 er oppfylt bare på Linux eller ved inspeksjon av filer. Ingenting av iterasjon 5 og 6 er kjørt på Mac-en, og ingenting ligger på staging. Begge deler er oppgitt av orkestratoren, og ingen fil bekrefter eller avkrefter dem (uten bevis), og det finnes ingen PR-er for grenene fra iterasjon 6 (`accept-evidence.json`, `contract.prs`). Flatene er heller ikke like de godkjente v2-bildene (avsnitt 3).

**Anbefaling:** Godkjenn ikke full G3 nå. Vil du ha en delport, kan du si ja til «bygget og testet på Linux» for logikken: de 23 testene i avsnitt 4 som er merket oppfylt. Den delporten dekker ikke flatene, Mac, staging eller PR-er. Full G3 kommer etter at forskjellene mot v2 er rettet eller godtatt av deg, Mac-vinduet (I6-9) er kjørt, og gruppa er prøvd på staging (avsnitt 6).

### Testkjøringer

| Kjøring | Revisjon | Resultat | Bevis |
|---|---|---|---|
| Swift 6.1, hele Linux-porten, andre kjøring | CP 7090ad4 | 1002 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:2585` |
| Swift 6.4, hele Linux-porten, andre kjøring | CP 7090ad4 | 1002 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test64-whole-fix-rerun.log:2584` |
| Swift 6.1 og 6.4, hele porten, første kjøring | CP 7090ad4 | krasj (signal 11) i `FeedAuthorizationRegistryTests.testBurstKeepsOrderAndPropagatesNormalCompletion`, utenfor gruppefilteret | `/home/user/cpwt/ge-gate/test61-whole-fix.log:681`, `test64-whole-fix.log:680` |
| Swift 6.1, filteret `ge-filter-full.txt` | CP 7090ad4 | 624 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-full-fix.log:1477` |
| Swift 6.4, filteret `ge-filter-full.txt` | CP 7090ad4 | 624 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test64-full-fix.log:1476` |
| pytest, ny venv med `.[scaffold,dev]` | PY 47d167f | 574 bestått | `/home/user/orgrig/revfix-py-test.log:9` |
| go test -count=1 ./... og go vet | GO a4025fb | 121 PASS, 0 FAIL, 1 SKIP (toppnivå); vet rent | `/home/user/orgrig/revfix-go-test.log` |
| CellScaffold-riggen, Swift 6.1 | CS 63fdc731 (CP-pin 4b8d851) | 92 tester, 0 feil | `/home/user/orgrig/revfix-t61.log:350` |
| CellScaffold-riggen, Swift 6.4 (`.build64`) | CS 63fdc731 (CP-pin 4b8d851) | 86 + 6 tester, 0 feil | `/home/user/orgrig/revfix-t64.log:219, 240` |
| `diff -r` fixturer CP mot PY og GO | over | ingen forskjell, 225 filer | `/home/user/orgrig/revfix-diff.log` (tom) |
| Skriving av flatetilstand (`HAVEN_WRITE_ACCEPT_STATES=1`), første gang | CP a6cbdfc | 1 test, 0 feil, 4,7 s | (erstattet av raden under) |
| Swift 6.1 og 6.4, filteret `ge-filter-full.txt`, etter anbefalingene 05.12 | CP 138e851 | 628 tester, 2 hoppet over, 0 feil (begge) | `/home/user/cpwt/ge-gate/test61-rec1205-full.log:1485`, `test64-rec1205-full.log:1484` |
| Swift 6.1 og 6.4, hele porten, etter anbefalingene 05.12 | CP 138e851 | 1006 tester, 2 hoppet over, 0 feil (begge) | `/home/user/cpwt/ge-gate/test61-rec1205-whole.log:2593`, `test64-rec1205-whole.log:2592` |
| Swift 6.1 og 6.4, hele porten, utstedernavn uten «(Ifi, UiO)» | CP 594c229 | 1006 tester, 2 hoppet over, 0 feil (begge) | `/home/user/cpwt/ge-gate/test61-ifi-whole.log:2593`, `test64-ifi-whole.log:2592` |
| pytest / go test, etter anbefalingene 05.12 | PY bf6d958, GO a9add19 | 574 bestått; 121 PASS, 0 FAIL, 1 SKIP | `/home/user/cpwt/py-rec-1205.log`, `/home/user/cpwt/go-rec-1205.log` |
| Skriving av flatetilstand, Mine roller fra medlemskapscellen | CP 89295cb | 1 test, 0 feil (6.1); klassen bygger og kjører på 6.4 (25 tester, 1 hoppet over, 0 feil) | (erstattet av raden for CP 3b87710 under), `/home/user/cpwt/ge-gate/test64-accept-writer-1205.log` |
| pytest / go test, utstedernavn uten «(Ifi, UiO)» | PY fa481a7, GO a0f9eea | 574 bestått; 121 PASS, 0 FAIL, 1 SKIP | `/home/user/cpwt/py-ifi-1205.log`, `/home/user/cpwt/go-ifi-1205.log` |
| CellScaffold-riggen, Swift 6.1 og 6.4 (`.build64`) | CS 6787cbfd (CP-pin 594c229) | 93 tester, 0 feil (6.1); 87 + 6 tester, 0 feil (6.4) | `/home/user/orgrig/ifi-t61.log:707`, `/home/user/orgrig/ifi-t64.log:456, 473` |
| Swift 6.1, filteret `ge-filter-full.txt` og `GroupSurfaceConfigurationTests`, etter gjennomgangen 05.12 | CP 3b87710 | 638 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-review1205-full.log:1508` |
| Swift 6.1 og 6.4, hele porten, etter gjennomgangen 05.12 | CP 3b87710 | 6.1: 1006 tester, 2 hoppet over, 0 feil; 6.4: 1006 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-review1205-whole.log:2593`, `/home/user/cpwt/ge-gate/test64-review1205-whole.log:2592` |
| pytest / go test og go vet, etter gjennomgangen 05.12 | PY 30ab7a5, GO 72aaf04 | 574 bestått; 121 PASS, 0 FAIL, 1 SKIP (toppnivå); vet rent | `/home/user/cpwt/py-review-1205.log`, `/home/user/cpwt/go-review-1205.log` |
| CellScaffold-riggen, Swift 6.1 og 6.4 (`.build64`), etter gjennomgangen 05.12 | CS 6015e4f3 (CP-pin 3b87710) | 93 tester, 0 feil (6.1); 87 + 6 tester, 0 feil (6.4) | `/home/user/orgrig/review1205-t61.log:714`, `/home/user/orgrig/review1205-t64.log:446, 465` |
| `diff -r` fixturer CP mot PY og GO, etter gjennomgangen 05.12 | CP 3b87710, PY 30ab7a5, GO 72aaf04 | ingen forskjell, 225 filer | `/home/user/cpwt/review1205-diff.log` (tom) |
| Skriving av flatetilstand, etter gjennomgangen 05.12 | CP 3b87710 | 1 test, 0 feil (6.1, `--skip-build` etter helkjøringen); de tre skjelettene cellen bygger er byte-like med CP-fixturene (`cmp`) | `images/accept/tilstander/test61-accept-states.log` |

De to hoppede Swift-testene er skriverne `InteropFixturesV1Tests.testWriteInteropFixturesV1` og `GroupAcceptStatesWriterTests.testWriteAcceptStates`, som styres av miljøvariabler. Krasjen i første helkjøring er i en test og kode som ikke er endret, og den kom også i en tidligere runde (`accept-updates/cp-tests.md`, tabellen). Den bør følges opp som ustabil test. Kjøringene fra første versjon (CP 81c6223, 989/1/0) ligger i `test61-whole-rule.log` og `test64-whole-rule.log`; Python- og Go-loggene fra da er kopiert til `bevis/`.

## 2. Forventningskontrakten (§3), rad for rad

| # | Forventet | Faktisk | Bevis | Status |
|---|---|---|---|---|
| 1 | Eierflaten «Informasjonssystemer», fylt (to eiere, tre roller utstedt) | Samme flate rendres fra den ekte cellen, men innehavere vises som `did:key:…`, journalen har 19 rader mot 3, trukket rad mangler dato og hvem som trakk. CS App-målet er ikke bygget. | `images/accept/README.md` (gruppe-eier-fylt); TESTRESULT.md:323, 406-407 | Delvis |
| 2 | Eierflaten med ventende forslag («Petter som eier, trenger din godkjenning») | Kravlinja er lik v2. Tittel, sammendrag, innehaver og journal avviker. | TESTRESULT.md:397, 404-405; `images/accept/README.md` (gruppe-forslag); `images/accept/tilstander/sjekk-v2-mot-faktisk.json` | Delvis |
| 3 | Gi rolle til en student | Felt, valg, regellinje, knapper, «Ref. …» og forhåndsvisning er like (avsnitt 3). CellScaffold-verten svarer nå på `invitationAccepted`, men CellScaffold har ingen kilde for gruppeinvitasjoner, så «, har akseptert invitasjonen» vises ikke. | avsnitt 3 (gi-rolle); `accept-updates/cs-invitation.md`; CS `63fdc731`, `/home/user/orgrig/revfix-t61.log:350` | Delvis |
| 4 | Studentens visning av egen rolle, gyldig og tilbaketrukket | Medlemskapscellen svarer `state` (bare for innehaveren, gjennom Agreement-vilkår; CP `138e851`). CellBase bygger nå flaten selv: `GroupSurfaceConfiguration.make(.myRoles, for:)` gir det godkjente skjelettet med én referanse, `myRole`, til medlemskapscellen (CP `3b87710`), og bildene er laget fra den. «Brukes av: …» vises bare med data, og ingen kilde finnes. CellScaffold serverer ennå ikke flaten (heller ikke eierflatene). | avsnitt 3 (Mine roller); avsnitt 9 | Delvis |
| 5 | Gruppa finnes på staging med policy v1 (Kjetil) og v2 (Kjetil + Petter) | Ingenting på staging (uten bevis i fil). Ingen seksjon `e2e` i TESTRESULT.md. Porten I6-8 er ikke kjørt. | `accept-evidence.json` (`contract.staging`); PLAN-TILLEGG_ITERASJON6.md:169-181 | Ikke oppfylt |
| 6 | Samme vilkår, samme svar i Swift, Python og Go (3 × 5) | Felles tabell med 8 scenarioer, nå med «fremmed» (`stranger`). 3 × 5 gir likt utfall i alle tre (tabellen i avsnitt 4, `#condition-interop`). Seksjonen `TESTRESULT.md#condition-interop` som kontrakten peker på, finnes ikke ennå. | `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:2223-2232`; `/home/user/cpwt/py-cp-tests.log:612-619`; `/home/user/orgrig/revfix-go-test.log:299-307` | Delvis |
| 7 | (Iterasjon 6) Merkelapper per språk, aldri rå id; bilder `*-v2.png` | Merkelappene er testet (`GroupLocalizedLabelsTests` 15 tester, 0 feil), men ikke vist på en kjørende flate. Raden i FORMAALSSPEC §3 er rettet: v2-bildene er rendret 03.12 og godkjent. | `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:1423`; STATUS.md:8; FORMAALSSPEC.md:157 | Delvis |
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
| Setningen «Endrer hvem som bestemmer: Endre policy eller eiere.» står ikke i v2. Den kommer fordi kvorumet «alle eiere» regnes om fra 1 til 2. | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (beholde eller ta ut) |
| Fingeravtrykk: faktisk «Ref. ccab·37.», v2 «Ref. 7f3a·c2.». v2-verdien er oppdiktet; en ekte verdi kan aldri bli lik. `sjekk.v2.json` krever den oppdiktede. | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (sjekken bør godta mønsteret «Ref. xxxx·xx.») |
| Utløp 09.12.2026 mot 25.11.2026: sju dager fra testklokka. | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (godta testklokkas datoer) |
| «Policy v1 · siden 01.12» og «eier siden 01.12»: årsaken er funnet, og det er ikke en feil. Policy v1 gjelder fra definisjonens `sealedAt` (2026-12-01T00:00Z, 01:00 i Oslo); hvelvet fører opprettelsen i journalen på samme tid. Testklokka starter etterpå (02.12). | rettet (ingen feil; forklart) |
| Innehaver vises som «Sara Nilsen», ikke `did:key`. Navnet kommer bare fra det eierne har vedtatt: medlemmene i policyen, og mottakerbeskrivelsen i et forslag hvelvet har signert (beskrivelsen vertens mottakeroppslag ga, eller den forslaget ble sendt med). Beviset har ikke noe visningsnavn. Et avvist, utløpt, feilet eller ventende forslag gir ingen navn andre steder; senere vedtak går foran tidligere, og policyen går foran. Uten navn vises «identitet …xxxx». (Før gjennomgangen sto det «visningsnavnet i beviset», og navn ble tatt fra alle forslag, første vinner.) Bevis: `testANameFromAProposalTheOwnersTurnedDownNamesNobody`, CP `4b8d851`. | rettet |
| Ett suffiks per identitet: de fire siste tegnene i nøkkelens `did:key`, overalt (mottakerlinja i Gi rolle, sammendraget godkjenneren ser, rollerader, journal, eiere). Før viste policy-sammendrag uuid-suffiks og rolle-sammendrag DID-suffiks, så samme person fikk to suffiks mellom skjema og godkjenning. Petter er nå «…V7JA» (var «…0006»). Bevis: `testTheRecipientLineAndThePendingSummaryShowTheSameIdentitySuffix`; fixturene `group.summary-text.policy-amend*` like i CP, PY og GO. | rettet |
| «fra i dag» også dagen etter forslaget: et sammendrag sier at noen får en rolle fra den seneste av `validFrom` (tiden forslaget ble laget) og tiden det leses, som «eier siden» som sier signeringsdagen. Før sa kortet «fra 02.12.2026» når Kjetil leste det 03.12. Bevis: ny fixtur `group.summary-text.policy-amend.after` (CP=PY=GO) og testen i `GroupEntityCellSurfaceTests` som leser kortet 20 timer senere. | rettet |
| Ingenting kuttes på iPhone (bilde og ny sjekk). | rettet |
| Journal: tre rader som v2: «Gruppa opprettet med policy v1 (Kjetil eneste eier)», «Rollen «Forsker» gitt til Sara Nilsen, godkjent av Kjetil», «Forslag: Legg til Petter Nielsen som eier (policy v2)». | rettet |
| Den siste journalraden bruker forslagets tittel: «Forslag: Legg til Petter Nielsen som eier (policy v2)» mot v2 «Forslag: Petter Nielsen som eier». | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (ny ordlyd) |
| `sjekk.v2` mangler nå bare «Policy v1 blir v2. Ref. 7f3a·c2.» (setningen og fingeravtrykket over). | følger av radene over |

### gruppe-eier-fylt

Bilder: `images/accept/gruppe-eier-fylt-laptop-side-om-side.png`, `images/accept/gruppe-eier-fylt-iphone-side-om-side.png`

| Forskjell | Merking |
|---|---|
| Innehaverne vises som Sara Nilsen, Sara Nilsen, Ola Student, Testkonto 3; ingen kuttes på iPhone. | rettet |
| Rekkefølge: eldste først, som v2 (rekkefølgen i journalen). | rettet |
| «gitt av Petter Nielsen» mot «gitt av Petter» (fullt visningsnavn). | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (fullt navn eller fornavn) |
| Trukket rad: «trukket 03.12» og «Student · MasterHAVEN26 · trukket av Petter Nielsen», som v2 bortsett fra dato og fullt navn. | rettet |
| Policy v2 sto «siden 02.12.2026»: en feil. Datoen var tiden forslaget ble laget. Nå er det tiden hvelvet signerte policyen («siden 03.12.2026»), og Petter «eier siden 03.12». | rettet |
| Journal: sju rader, én per vedtak, med hvem som godkjente; v2 viser tre. | rettet |
| «rolle(r)» står ikke lenger: én rolle sies «trekker tilbake rollen …», flere «trekker tilbake {count} roller …»; journalen sier «Rollen «Student» trukket for Testkonto 3, godkjent av Petter Nielsen». | rettet |
| Policy-raden: «Policy v2: Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere. Godkjent av Kjetil.» mot v2 «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil». | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (følger setningen om kvorum, og ny ordlyd) |
| Laptop: tidspunktet i policy-raden ble brutt på to linjer («03.12» / «09:11»), og tekstkolonnen i den raden startet et annet sted. Nå har «when» `width: 84` og `lineLimit: 1` (modifikatorer skjelettet har fra før; CP `138e851`). `render-files.js` gir ingen varsel lenger, og kolonnen er jevn på laptop og iPhone (bildene 05.12). | avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»); rettet |
| Journalrader for forslag som ikke ble signert (venter, avvist, utløpt, ikke signert) sier hvem og hvilken rolle: tittel uten verdier («Gi rolle», «Trekk tilbake rolle») er byttet med sammendraget i journalform, f.eks. «Avvist av petter: Informasjonssystemer gir rollen «Forsker» til …». Opptak og fjerning av medlem har egne titler («Ta opp medlem», «Fjern medlem»), ikke «Endre policy». Ikke synlig i bildene (scenarioet har ingen slike rader). Bevis: `testANameFromAProposalTheOwnersTurnedDownNamesNobody`, `testAModeratorAdmitsAMemberThroughTheGroupsLogAndVault`. | rettet |
| Godkjenninger som er registrert på et forslag som fortsatt venter, står ikke i journalen (endret i `df93642`, som v2). | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (bekreft at de ikke skal vises) |
| Høyde: følger journalen (sju rader mot tre). | følger journalen |
| `sjekk.v2` mangler bare «trukket 19.11» (testklokka). | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (godta testklokkas datoer) |

### gi-rolle

Bilder: `images/accept/gi-rolle-laptop-side-om-side.png`, `images/accept/gi-rolle-iphone-side-om-side.png`

Likt: feltene, valgene, regellinja og knappene. Ingen tekst er kuttet.

| Forskjell | Merking |
|---|---|
| Mottakerlinja sier «, har akseptert invitasjonen» når vertens mottakeroppslag vet det (`invitationAccepted`, ny kode `recipient.resolved-accepted`). CellScaffold-oppslaget svarer nå på spørsmålet (CS `b40958ed`; i `63fdc731` gjelder svaret mottakeren `resolve` fant), men CellScaffold har ingen kilde for invitasjoner til en rolle i gruppa, så linja vises uten (`accept-updates/cs-invitation.md`). | avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»): linja forblir skjult til en kilde for gruppeinvitasjoner finnes. Feltet heter nå «Mottaker (HAVEN-identitet)» med plassholder «Identitetens id» (CP `138e851`, CS `2a91a759`); bildet bruker en identitets-id, og ingen tekst sier «invitasjonskode» eller «har akseptert invitasjonen» (`sjekk.v2.json`). Ny merknad: en hel id (36 tegn) får ikke plass i feltet på iPhone (avsnitt 9). |
| Mottakerens suffiks er «…VDdu» mot «…19ae». Det er nå de fire siste tegnene i Olas `did:key`, det samme suffikset godkjenneren ser i sammendraget (før: uuid-suffikset «…0002», som ikke var det godkjenneren så). | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (godta testidentitetens suffiks) |
| Mottaker uten visningsnavn: linja sier «identitet …xxxx» (ny kode `recipient.resolved-unnamed`) og forhåndsvisningen «… bekrefter at identitet …xxxx har rollen …». Før kunne vertens «Uten navn» stå i den signerte forhåndsvisningen; CellScaffold-oppslaget gir nå tom etikett, og cellen bruker aldri etiketten som navn. Bevis: `testARecipientWithoutANameIsShownByTheirSuffixNotTheHostsLabel` (CP), `testGiRolleResolvesAnIdentityIDThroughTheHostsResolver` (CS `5e172462`). | rettet |
| Forhåndsvisningen sier «Informasjonssystemer bekrefter at Ola Student …», som v2. | rettet |
| Fingeravtrykket står: «Ref. d60c·ca.», av det sammendraget som blir signert (`previewFingerprint`; testen sjekker at det er likt forslagets). | rettet |
| `sjekk.v2` mangler «Ref. 2b9e·41.». | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (samme som for forslaget: mønster i stedet for oppdiktet verdi) |

### Mine roller (gyldig og trukket)

Bilder: `images/accept/min-rolle-gyldig-laptop-side-om-side.png`, `-iphone-`, `images/accept/min-rolle-trukket-laptop-side-om-side.png`, `-iphone-`.

| Forskjell | Merking |
|---|---|
| Tilstanden finnes nå: `credentials.mine` i gruppecellen (CellBase, der designet legger innehaverens tilgang) svarer med `state` som skjelettet leser (tittel, status, utsteder, gyldighet, merknad om trukket rolle), alt fra meldingskoder. `sjekk.v2` er ok for begge. | rettet |
| Linja «Brukes av: …» mangler: ingen kilde vet hvilke celler som bruker en rolle. Ingen tekst er diktet opp. | avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»): skjelettet viser linja bare når `usedBy` finnes (CP `138e851`, `min-rolle.v2.json`); i dag er den skjult |
| Navnet `myRole` er nå bundet: medlemskapscellen har lesenøkkelen `state`, som gir innehaveren `state`-delen av `credentials.mine` og ingenting annet. Tilgang bare gjennom Agreement-vilkåret `admission.agreement` (innehaveren beviser nøkkelen og er subjekt i et bevis gruppa har utstedt), lukket ved tvil; gruppecellen er fortsatt bare for eiere (CP `138e851`, `GroupSurfaceConfiguration.myRoleReference`). Bildene 05.12 er laget fra svaret medlemskapscellen gir (CP `89295cb`). | avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»); rettet i CellProtocol. Etter gjennomgangen bygger CellBase flaten selv med referansen `myRole` (`GroupSurfaceConfiguration.make(.myRoles, for:)`, CP `3b87710`), og merknaden om trukket rolle vises uten rotdata. CellScaffold serverer flaten ikke ennå |
| Datoer fra testklokka (03.12 mot 19.11). | godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»), anbefalt valg gjelder: (godta testklokkas datoer) |

## 4. Avledede tester (§5)

| Test | Status | Bevis |
|---|---|---|
| test.ge.e2e | Ikke oppfylt | Ingen seksjon `e2e` i TESTRESULT.md; ingenting på staging (uten bevis i fil) |
| test.ge.genesis | Oppfylt (Linux) | `OrganizationGenesisTests` 16/0, `test61-whole-rule.log:2008`; PY 568, GO 121 PASS; TESTRESULT.md:48 |
| test.ge.no-same-entity | Oppfylt (Linux) | `OrganizationGenesisTests.swift:88`; `test61-whole-rule.log:2008`; TESTRESULT.md:49 |
| test.ge.owners-rules | Oppfylt (Linux) | TESTRESULT.md:51; `GovernancePolicyEvaluatorTests` 17/0, `test61-whole-rule.log:791` |
| test.ge.ownership-templates | Oppfylt (Linux) | `GroupQuorumPerAccessTests` 7/0, `test61-whole-rule.log:1679`; TESTRESULT.md:155, 158, 256, 277 |
| test.ge.policy-chain | Oppfylt (Linux) | `GroupCellStackTests` 1/0, `test61-whole-rule.log:830`; TESTRESULT.md:155, 282. Py/Go chain-negative ikke vist på nytt etter TESTRESULT.md:52 |
| test.ge.vault-negative | Oppfylt (Linux) | Alle fem tilfellene har test. Utløpt forslag mot hvelvcellens `sign`: `testAnApprovedProposalIsRefusedAtTheVaultOnceItHasExpired` (CP `70c6724`), `test61-whole-fix-rerun.log:2139`, `test64-whole-fix-rerun.log:2138`. De fire andre: `OrganizationVaultTests.swift:51`, `OrganizationVaultCellSigningTests.swift:290`. `accept-updates/cp-tests.md` (b) |
| test.ge.journal | Oppfylt (Linux) | `OrganizationVaultRestoreTests` 13/0, `test61-whole-rule.log:2188`; TESTRESULT.md:54 |
| test.ge.approve-binding | Blokkert | Venter på Mac-vinduet ditt (I6-9), PLAN-TILLEGG_ITERASJON6.md:38 |
| test.ge.approve-web | Delvis | CS-rigg 92/0 på 6.1 og 6.4 (CS `63fdc731`), `/home/user/orgrig/revfix-t61.log:350`. App-ruten lest, ikke bygget; klienten sjekker ikke fingeravtrykket før passkey (`accept-updates/cs-invitation.md`) |
| test.ge.role-vc-fixture | Oppfylt (Linux) | `diff -r` fixturer CP mot PY og GO: ingen forskjell, 225 filer (`/home/user/orgrig/revfix-diff.log`, tom); TESTRESULT.md:55 |
| test.ge.revoke-next-access | Oppfylt (Linux) | `GroupRoleCredentialCheckTests.swift:224, 569`; 11/0, `test61-whole-rule.log:1757`; TESTRESULT.md:56 |
| test.ge.status-offline | Oppfylt (Linux) | Nettverkskall telles nå: `testARoleCheckMakesNoCallToTheGroup` (CP `128d408`, rettet i `caa1faf`), 1 henting for 100 sjekker med gruppa borte, `test61-whole-fix-rerun.log:1803`. Kodenavnet: koden beholder `unknown` / `revocation_status_unknown`; FORMAALSSPEC §5 og PLAN.md:26 er rettet, med kvotetjenestens `role_status_unknown` som oversettelse (PDD `424236d`; avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»)) |
| test.ge.condition-interop | Oppfylt (Linux) | 3 × 5 likt i alle tre, tabellen under (`#condition-interop`). Scenarioet `stranger` (CP `29f2267`, mallory i PY `47d167f` og GO `a4025fb`) |
| test.ge.issuer-not-trusted | Oppfylt (Linux) | `OrganizationVaultTests.swift:163`; scenario `issuer-not-trusted`; TESTRESULT.md:58 |
| test.ge.owns-cells | Oppfylt (Linux) | `GroupEntityCellTests` 39/0, `test61-whole-rule.log:1172`; `GroupOperatorControlTests` 6/0, `:1612` |
| test.ge.many-groups | Oppfylt (Linux) | `GroupCoexistenceTests` 6/0, `test61-whole-rule.log:845`; `GroupBindingTests` 3/0, `:825`. Navnet `GroupEntityCellHardeningTests` i filteret matcher ingen klasse i loggen |
| test.ge.cellbase-build | Delvis | Lokal port 1002/2/0 på CP `7090ad4` (6.1 og 6.4); 0 filer med `import Vapor` i CellBase. Ingen CI (ingen PR), macOS ikke kjørt, CS App ikke bygget |
| test.ge.generic-consumer | Oppfylt (Linux) | `GroupTrustListingTests` 10/0, `test61-whole-rule.log:1887`; `GroupStatusMirrorTests` 12/0, `:1805` |
| test.ge.role-node | Oppfylt (Linux) | `GroupRoleNodeTests` 9/0, `test61-whole-rule.log:1778`; TESTRESULT.md:229, 289 |
| test.ge.access-in-agreement | Oppfylt (Linux) | `GroupMembershipCellTests` 14/0, `test61-whole-rule.log:1450`; `GroupEntityAuthNegativeTests` 10/0, `:1035`; TESTRESULT.md:224-231 |
| test.ge.quorum-per-access | Oppfylt (Linux) | `GroupQuorumPerAccessTests` 7/0, `test61-whole-rule.log:1679`; TESTRESULT.md:154, 290 |
| test.ge.localized-labels | Oppfylt (Linux) | `GroupLocalizedLabelsTests` 15/0, `test61-whole-rule.log:1410`; TESTRESULT.md:185-195, 291, 358. Skann av svar fra kjørende App ikke gjort |
| test.ge.context-lookup | Ikke oppfylt | Hører til I6-10, etter første ekte genesis (PLAN-TILLEGG_ITERASJON6.md:45); 0 treff på `ContextLookup` |
| test.ge.ids-before-genesis | Delvis | 225 filer byte-like (`/home/user/orgrig/revfix-diff.log`), malen dekodes (TESTRESULT.md:365). `I6-8-sjekkliste.md` finnes; katalog og ledger på staging og andre noder ikke lest (I6-8), uten bevis |
| test.ge.profile-honest | Delvis | Inspisert, se avsnittet `profil`. Evidenslenken mangler |
| test.ge.consumers-linked | Delvis | Inspisert, se avsnittet `consumers`. CPD #44 har ingen rad |
| test.build | Delvis | CP 1002/2/0, CS-rigg 92/0, PY 574, GO 121 PASS og vet rent. CS App, Binding og CellApple ikke bygget |
| test.regression | Delvis | CP 1002/2/0 mot grunnlinje 933/1/0, PY 574 mot 492, GO 121 mot 112 (TESTRESULT.md:85-89). Første helkjøring krasjet i en ustabil test utenfor filteret (`test61-whole-fix.log:681`). Mac-kjøringen mangler |
| test.docs-updated | Oppfylt | CP `Docs/Organization_Entities_and_Group_Signing_NO.md:336` (CP `b49f32f`, `0cf44ea`); `Book/07_Scaffold_Runtime.md:397` §10. Se avsnittet `docs` |
| test.status-current | Oppfylt | STATUS.md har hodene etter rettingene og G3-linja med tallene her. Se avsnittet `status` |
| test.gui.reference-image-exists | Delvis | `purpose_dev.py validate` gir 0 feil for mappa (5 igjen, alle i lærdomsregisteret); `gates` viser «✓ contract/, ✓ dataflow.md». Testen ber om bilde for tom, fylt og feil tilstand; `images/` har bare fylte tilstander |
| test.gui.parity | Ikke oppfylt | Avsnitt 3; TESTRESULT.md:403-409. Binding og kjørende web ikke sammenlignet |
| test.gui.load-time | Ikke oppfylt | Ingen måling (uten bevis) |
| test.skeleton.no-unreachable-elements | Delvis | `GroupSurfaceReachabilityTests` skrevet om (CP `138e851`): eierflaten har ingen rotvilkår igjen, revisjonen gir [] uten rotdata (`test61-rec1205-whole.log`). Funnet 05.12 (merknaden «Rollen er trukket tilbake» i Mine roller vistes bare med rotdata, `myRole.state.hasRevoked`) er rettet i CP `3b87710`: merknaden er raden i `myRole.state.revokedNotes`, og Mine roller har ingen rotvilkår (`testMineRollerReadsOnlyTheHoldersStateAndShowsUsedByOnlyWithData`, `test64-review1205-whole.log`). `TESTRESULT.md#reachability` finnes ikke. Se avsnittet `ways-in` |
| test.skeleton.purpose-actions-reachable | Oppfylt (Linux) | Godkjenn og avvis nås uten rotdata, og plukkerne skriver til `group.agreement.template.set`, `group.newRole.role.set` og `group.newRole.cohort.set` (CP `138e851`, `GroupSurfaceReachabilityTests`, `test61-rec1205-whole.log`, `test64-rec1205-whole.log`). Mine roller har ingen handlinger. Se avsnittet `ways-in` |
| test.cell.contract-fixtures | Oppfylt (Linux) | `GroupEntityContractFixtureTests` 4/0, `OrganizationVaultCellContractFixtureTests` 3/0, `GroupMembershipCellContractFixtureTests` 3/0 (`test61-whole-rule.log:1183, 2056, 1419`) |
| test.cell.auth-negative | Oppfylt (Linux) | `GroupEntityAuthNegativeTests` 10/0, `test61-whole-rule.log:1035`; negative fixturer med `purpose://prompt.unknown` |
| test.cell.stub-scan | Oppfylt (Linux, inspeksjon) | 56 registreringssteder i fire celler, ingen no-op-handler. Se avsnittet `stubs` |
| test.cells.dataflow-matches-contracts | Delvis | `dataflow.md` finnes: 24 kanter med kodefil, nøklene i `contract/`. Kanten K15 er et hull i koden, og FORMAALSSPEC §5 peker fortsatt på `PLAN.md#dataflow` |
| test.cells.capability-audit | Delvis | Tillegget i FORMAALSSPEC.md:67-85 dekker alle påstandene mot koden 04.12. To har ikke status retrieved: Petters identitet og juridisk enhet |

Alle `test61-*.log`- og `test64-*.log`-stier ligger i `/home/user/cpwt/ge-gate/`. Rader som ikke er endret etter «Fortsett», viser fortsatt til `test61-whole-rule.log` (CP 81c6223); de samme klassene er grønne i `test61-whole-fix-rerun.log`. «Oppfylt (Linux)» betyr at ingen av dem er kjørt på Mac-en.

<a id="condition-interop"></a>
### Samme vilkår i tre språk (test.ge.condition-interop)

| Scenario | Forventet | Swift | Python | Go |
|---|---|---|---|---|
| positiv (`valid`) | met, `revocation_status_valid` | met | bestått | PASS |
| fremmed (`stranger`) | unresolved, `subject_binding_mismatch` | unresolved | bestått | PASS |
| feil rolle (`wrong-role`) | unresolved, `claim_predicate_not_met` | unresolved | bestått | PASS |
| tilbaketrukket (`revoked`) | unresolved, `revocation_check_failed` | unresolved | bestått | PASS |
| utløpt (`expired`) | unresolved, `vc_subject_validity_expired` | unresolved | bestått | PASS |

Bevis: Swift `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:2223-2232` (CP 7090ad4); Python `/home/user/cpwt/py-cp-tests.log:612-619` (PY b599dca; ved 47d167f er bare fixturbeskrivelsen og party mallory endret, 574 bestått); Go `/home/user/orgrig/revfix-go-test.log:299-307` (GO a4025fb). `tampered`, `issuer-not-trusted` og `status-unknown` er også grønne i alle tre.

<a id="profil"></a>
### Profil (test.ge.profile-honest)
Inspisert i koden 04.12 (`accept-updates/inspections.md`). Oppfylt: `legalIdentifier` finnes ikke i definisjonsformatet (CP `GroupDefinition.swift:519-537`, ukjente nøkler avvises), om-teksten sier at gruppa ikke er UiO, og ingen skjelettfil har bilde eller logo. Ikke oppfylt: evidensen er ikke en lenke til gruppas side (første policy har `evidence: []`, `GroupDefinition.swift:740`). «(Ifi, UiO)» står ikke i utstedernavnet, bare i om-teksten (avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»); CP `594c229`, CS `2a91a759`, PDD `424236d`). Pikslene i bildene, Binding og en kjørende flate er ikke inspisert.

<a id="consumers"></a>
### Forbrukere (test.ge.consumers-linked)
Inspisert 04.12 (`accept-updates/inspections.md`). CPD #45 og Mistral-PDD-en peker hit; begge skriver fortsatt rolleord (`researcher`, `student`) i stedet for rolle-id. CPD #44 har ingen rad og ingen begrunnelse. Forbrukernotatet har fått en seksjon om forbrukerne (greppen gir nå 6). Det som mangler, hører til andre tråder.

<a id="docs"></a>
### Dokumentasjon (test.docs-updated)
Oppfylt. CP: `Docs/Organization_Entities_and_Group_Signing_NO.md` avsnittet «Iterasjon 6: rolle som node (bygd 2026-12-04)» (linje 336) og `Docs/GroupEntity_Consumer_Role_Check.md`; begge sier nå at kvotetjenestens `role_status_unknown` er spesifisert, ikke bygget (CP `caa1faf`, `0cf44ea`). Book 07 §10 (linje 397) sier at gruppeentiteten er en organisasjonsentitet og ikke scaffold-administrator. Book og PDD-filene er ikke committet ennå.

<a id="status"></a>
### STATUS.md (test.status-current)
Oppfylt. Grentabellen har hodene etter rettingene (CP 7090ad4, PY 47d167f, GO a4025fb, CS 63fdc731) og hodene før testcommitene 04.12; G3-linja har tallene i denne fila.

<a id="ways-in"></a>
### Veier inn (test.skeleton.no-unreachable-elements, test.skeleton.purpose-actions-reachable)
Ny testklasse `GroupSurfaceReachabilityTests` i CP (6 tester, 0 feil) kjører `SkeletonReachabilityAudit` på skjelettene definisjonen bygger. `testNoLocalSurfaceHidesItsOwnWaysIn` finnes ikke i noe repo. Gi rolle, trekk rolle, godkjenn og avvis finnes i `reachableActionKeypaths` når rendereren har rotdata. Tre funn (`accept-updates/cp-tests.md` (a)):
1. «Venter på godkjenning» med godkjenn og avvis ble vist bare når `group.state.hasProposals` var sann på rotnivå. avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»): seksjonen er nå en liste over `group.state.proposals`, ett gult kort per forslag, overskriften bare i det første (feltet `first`); godkjenn og avvis nås uten rotdata (CP `138e851`). Med ett forslag ser flaten ut som v2; med flere er det separate kort.
2. Plukkerne for rolle, kull og mal manglet `selectionActionKeypath`. avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent»): de skriver nå til `group.newRole.role.set`, `group.newRole.cohort.set` og `group.agreement.template.set` (CP `138e851`).
3. Medlemskapscellen har ingen flate, etter designet. Testen krever nå at ingen nåbar handling på gruppeflatene starter med `membership.` (CP `b3c1b3d`).

<a id="stubs"></a>
### Tomme handlere (test.cell.stub-scan)
Oppfylt (Linux, inspeksjon; `accept-updates/inspections.md`). 56 registreringssteder i `GroupEntityCell`, `OrganizationVaultCell`, `GroupDirectoryCell` og `GroupMembershipCell`; hver kropp gjør noe eller avviser. Ingen stubbetreff i CP, CS, PY eller GO for gruppefilene. `Gap_Analysis.md` har ingen grupperad. Merknader: `GroupDirectoryCell` har ingen kontraktfil, og skrive-innpakningene svarer `.null` uten feil når cellen er borte.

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

Alt over denne linja i avsnitt 5 er godtatt av Kjetil 04.12 12:16Z («ja til anbefalingene»).

Nye spørsmål etter «Fortsett» 04.12, alle avgjort av Kjetil 05.12 01:48Z («Gjør alle anbefalingene. G3 godkjent») (avsnitt 9):
- Kodenavnet i status-offline: endre teksten i FORMAALSSPEC §5 og PLAN.md:26 til `unknown` / `revocation_status_unknown`, med kvotetjenestens `role_status_unknown` som oversettelse (`accept-updates/cp-tests.md` (c)).
- Funn 1 og 2 under «Veier inn»: rotvilkåret for ventende forslag og `selectionActionKeypath` på plukkerne (skjelettendringer, G1-GUI).
- Hvilken invitasjon «har akseptert invitasjonen» skal gjelde (avsnitt 3, gi-rolle).
- Om «(Ifi, UiO)» skal stå i utstedernavnet (avsnittet `profil`).

## 6. Det som gjenstår før full godkjenning, i rekkefølge

1. ~~Du svarer på punktene merket «trenger ditt ja» i avsnitt 3 og ordlyden i avsnitt 5.~~ Gjort: avgjort av Kjetil 04.12 12:16Z og 05.12 01:48Z. Gjeldende liste over det som gjenstår står i avsnitt 9.
2. Det som er merket «rettet» i avsnitt 3, er gjort. Det som gjenstår på flatene, er det du svarer på i punkt 1, og at en celle binder `myRole`. Bildene i `images/accept/` lages på nytt etter det.
3. Testene på Linux som manglet, er skrevet (avsnitt 7). Igjen: seksjonene `TESTRESULT.md#condition-interop` og `#reachability`, og å følge opp den ustabile `FeedAuthorizationRegistryTests`.
4. Papirene er skrevet (avsnitt 7). Igjen: evidenslenken i profilen, rad i CPD #44, rolle-id i CPD #45 og Mistral-PDD-en (andre tråder), kanten K15 i dataflyten, to påstander i kapabilitetsauditen, og bilder for tom og feil tilstand.
5. Mac-vinduet ditt (I6-9): CP full suite og TSan, BindingTests (approve-binding), CS App-målet, Binding og CellApple.
6. PR-er for grenene fra iterasjon 5 og 6, og CI som kjører på dem. Agenten åpner ikke PR-er.
7. Porten I6-8: katalog og ledger på staging og andre noder leses før fletting.
8. Staging (din beslutning): genesis med policy v1, Petter som testidentitet, policy v2, e2e i web og Binding, tre målinger av lastetid, og side om side fra kjørende web og Binding.
9. I6-10 (oppslag fra kontekst) etter første ekte genesis.

<a id="fortsett-2026-12-04"></a>
## 7. Etter «Fortsett» 2026-12-04

Kjetil sa «Fortsett». Agentene gjorde det som ikke trengte svarene hans, Mac-en, staging, PR-er eller fletting. Ingen rad merket «trenger ditt ja» før denne runden er endret. Svaret «ja til anbefalingene» (12:16Z, `accept-updates/kjetil-svar-2026-12-04.md`) er ikke ført inn her ennå. Ingenting er flettet, tagget eller lagt ut, og ingen PR er åpnet. Kildene er `accept-updates/cp-tests.md`, `cs-invitation.md`, `docs.md`, `inspections.md` og `review-fix-1204.md`, og loggene i avsnitt 1.

Hoder (lik `git ls-remote origin`): CP `7090ad4`, PY `47d167f`, GO `a4025fb`, CS `63fdc731` (pinner CP `4b8d851`).

Endret status:

| Rad | Før | Nå |
|---|---|---|
| §3 rad 4, Mine roller | Ikke oppfylt | Delvis (tilstanden finnes, TESTRESULT.md:449; `myRole` er ikke bundet) |
| test.ge.vault-negative | Delvis | Oppfylt (Linux) |
| test.ge.condition-interop | Delvis | Oppfylt (Linux) |
| test.docs-updated | Ikke oppfylt | Oppfylt |
| test.status-current | Delvis | Oppfylt |
| test.cell.stub-scan | Ikke oppfylt | Oppfylt (Linux, inspeksjon) |
| test.skeleton.no-unreachable-elements | Ikke oppfylt | Delvis |
| test.skeleton.purpose-actions-reachable | Ikke oppfylt | Delvis |
| test.ge.profile-honest | Ikke oppfylt | Delvis |
| test.ge.consumers-linked | Ikke oppfylt | Delvis |

Tall: §3 fra 0 oppfylt, 5 delvis, 3 ikke oppfylt til 0 oppfylt, 6 delvis, 2 ikke oppfylt. §5 fra 18 oppfylt, 12 delvis, 10 ikke oppfylt, 1 blokkert til 23 oppfylt, 13 delvis, 4 ikke oppfylt, 1 blokkert.

Ny bevis uten statusendring: status-offline teller nå nettverkskall (1 henting for 100 sjekker med gruppa borte), men kodenavnet venter på ditt ja. CellScaffold-verten svarer på `invitationAccepted`, men har ingen invitasjonskilde. `contract/` og `dataflow.md` finnes, så `purpose_dev.py validate` gir 0 feil for mappa. Testtallene er oppdatert: CP 1002/2/0, PY 574, GO 121, CS-rigg 92/0.

Andre endringer i PDD-mappa (ikke committet): `I6-8-sjekkliste.md` (steg 2 og 4: generisk HTTP 500 sender deg til serverloggen; gaten består bare med ingen rader eller bare `awaiting_genesis`), `pr-utkast/*.md` (hoder, tall, CS-pinnen må flyttes før fletting), `STATUS.md`, `FORMAALSSPEC.md` (audit-tillegg, §3 rad 7), `Book/07_Scaffold_Runtime.md` §10.

Ikke gjort: mottakeren sendes ikke inn i CP-protokollen for `invitationAccepted` (hører til første ekte invitasjonskilde). Steg 2 i I6-8-sjekklista er bare lest i koden, ikke prøvd mot staging. Mac, staging og PR-er står som før.

## 8. Kjetils svar 2026-12-04 12:16Z

«ja til anbefalingene» er ført inn på hver rad i avsnitt 3 som hadde én anbefaling (merket «godtatt av Kjetil»), og på ordlyden i avsnitt 5 over linja «Nye spørsmål». Tre rader hadde ingen enkelt anbefaling og står fortsatt som «trenger ditt ja»: tidspunktet som brytes på laptop, linja «Brukes av», og hvor «Mine roller» skal bo. Følgen for bildesjekken: `sjekk.v2.json` godtar nå ekte «Ref.»-koder, testklokkas datoer og setningen «Endrer hvem som bestemmer …». Alle 10 faktiske tilstander går gjennom (`images/accept/tilstander/sjekk-v2-mot-faktisk.json`, `images/accept/README.md` punkt 8). Statusene i avsnitt 2 og 4 er ikke talt opp på nytt etter dette; endringene etter kontrollen er ikke kontrollert på nytt.

<a id="g3-godkjent"></a>
## 9. G3 godkjent 2026-12-05 01:48Z

Kjetil skrev 2026-12-05 01:48Z (02:48 i Oslo): «Gjør alle anbefalingene. G3 godkjent - jeg legger meg» (`accept-updates/kjetil-svar-2026-12-05.md`). **G3 er godkjent av Kjetil.** Godkjenningen er hans beslutning; den gjør ikke radene som er delvis eller ikke oppfylt, oppfylt. Ingenting er flettet, tagget eller lagt ut, og ingen PR er åpnet.

### Anbefalingene, gjort

| # | Anbefaling | Gjort | Bevis |
|---|---|---|---|
| 1 | Tidspunktet i journalen brytes ikke på laptop | «when» har `width: 84` og `lineLimit: 1` (modifikatorer som fantes); ingen varsel fra `render-files.js`; jevn kolonne på laptop og iPhone | CP `138e851`; `images/accept/gruppe-eier-fylt-*-side-om-side.png`; `images/accept/README.md` punkt 9 |
| 2 | «Brukes av» bare med data | Synlig bare når `usedBy` finnes; cellen sender aldri `usedBy`, så linja er skjult | CP `138e851` (`min-rolle.v2.json`, `GroupSurfaceReachabilityTests`) |
| 3 | «Mine roller» i medlemskapscellen, navnet `myRole` | Ny lesenøkkel `state` i `GroupMembershipCell`, bare for innehaveren, gjennom Agreement-vilkåret `admission.agreement`, lukket ved tvil; fremmede, cellens eierbevis, nodeeieren og moderatorer uten bevis nektes. Gruppecellen er bare for eiere. Python og Go har samme kontrakt, og etter gjennomgangen også samme avgjørelse: innehaversjekken og `admission.agreement` er funksjoner i alle tre, med svar per rad i interop-fixturen `group.membership-contract` (`issued`, `holder`, `agreementAdmitted`). Flaten bygges av CellBase med referansen `myRole` (`make(.myRoles, for:)`) | CP `138e851`, `3b87710`; PY `bf6d958`, `30ab7a5`; GO `a9add19`, `72aaf04`; bildene fra medlemskapscellen, CP `3b87710` |
| 4 | Kodenavnet i status-offline | Koden uendret (`unknown` / `revocation_status_unknown`); FORMAALSSPEC §5 og PLAN.md:26 rettet, `role_status_unknown` er kvotetjenestens oversettelse | PDD `424236d` |
| 5a | Godkjenn og avvis uten rotdata | Ventende forslag er en liste, ett kort per forslag; eierflaten har ingen rotvilkår igjen | CP `138e851`; `GroupSurfaceReachabilityTests` |
| 5b | `selectionActionKeypath` på plukkerne | Mal, rolle og kull skriver til ekte nøkler i cellen | CP `138e851` |
| 6 | Ingen «invitasjonskode» | Feltet heter «Mottaker (HAVEN-identitet)», plassholder «Identitetens id»; «har akseptert invitasjonen» vises ikke uten kilde | CP `138e851`, CS `2a91a759`, PDD `424236d`; `sjekk.v2.json` |
| 7 | «(Ifi, UiO)» ikke i utstedernavnet | Navnet er «Informasjonssystemer»; «(Ifi, UiO)» står i om-teksten | CP `594c229` (fixtur og interop-fixtur, PY `fa481a7`, GO `a0f9eea`), CS `2a91a759`, `6787cbfd` (pinner CP `594c229`), PDD `424236d` |
| 8 | DCO-signering | Ikke gjort i denne runden; hovedøkta tar det (ingen rebase eller force-push her) | |

Bildene i `images/accept/` er laget på nytt 05.12 fra CP `89295cb`, og igjen fra CP `3b87710` etter gjennomgangen (`images/accept/README.md` punkt 10). `sjekk.v2.json` mot den faktiske teksten: alle 10 tilstander og bredder uten feil (`images/accept/tilstander/sjekk-v2-mot-faktisk.json`). Venstre side i side-om-side-bildene er fortsatt de godkjente v2-PNG-ene, som viser «(Ifi, UiO)» i tittelen og «K7QX-2M»; de er ikke laget på nytt. Skjelettene i `skeleton/*.v2.json` er nå kopier av CP-fixturene med skjelettendringene.

### Nye merknader (ikke rettet)

- Mottakerfeltet på iPhone: en hel identitets-id (36 tegn) får ikke plass ved 390 px (343 > 304 px). Feltet ruller, men `render-files.js` stopper på `gi-rolle-iphone` både for v2-tilstanden og den faktiske. Valg: kortere visning av id, eller la sjekken godta input som ruller. Ikke endret.
- ~~«Rollen er trukket tilbake» i Mine roller vises bare med rotdata.~~ Rettet i CP `3b87710` (gjennomgangen under).
- En innehavers Agreement med medlemskapscellen lister moderatorenes skrivetilganger; hver av dem avvises ved kallet av sjekken `admission.admitted`.
- Med to eller flere ventende forslag viser eierflaten ett gult kort per forslag, ikke én boks som i v2.

### Gjennomgangen av rettingene (05.12, etter godkjenningen)

En gjennomgang av `138e851`..`89295cb` fant ni ting. Sju er rettet, én er rettet på en annen måte enn foreslått, og én er avvist med grunn.

| # | Funn | Utfall | Bevis |
|---|---|---|---|
| 1 | Innehaversjekken i medlemskapscellens vilkår fantes bare i Swift; Python og Go speilet bare konstantene, og interop-fixturen hadde ingen innehaver-svar | Rettet: `GroupMembershipContract.isHolder` og `agreementAdmits` (Swift), `membership_holder` og `membership_agreement_admits` (Python), `MembershipHolder` og `MembershipAgreementAdmits` (Go). Fixturen har `issued` (Bob gyldig, Carol trukket) og `holder` og `agreementAdmitted` per rad, med rader for innehaver under alle policyer, trukket bevis, innehaverens uuid med annen nøkkel, og moderatorens nøkkel under annen uuid. Nøkkelen avgjør, ikke uuid eller navn | CP `3b87710`, PY `30ab7a5`, GO `72aaf04`; `diff -r` tom (`/home/user/cpwt/review1205-diff.log`) |
| 2 | `myRoleReference` ble ikke brukt av noen konfigurasjon | Rettet: Mine roller er en tredje gruppeflate (`GroupSurface.myRoles`). `make(.myRoles, for:)` bygger det godkjente skjelettet fra definisjonen med referansen `myRole` til medlemskapscellen. Ordene er meldingskoder (`my-roles.title`, `my-roles.about`, `my-roles.revoked.heading`), og Informasjonssystemer-definisjonen har dem på norsk | CP `3b87710` (`GroupSurfaceConfigurationTests`, `GroupMembershipCellTests.testMineRollerReadsTheMembershipCellByTheLabelMyRole`); CS `6015e4f3` (malen og fixturkopien) |
| 3 | «Rollen er trukket tilbake» vistes bare med rotdata | Rettet: tilstanden har `revokedNotes` (høyst én rad, `note`), og flaten lister den. Ingen rotvilkår i Mine roller. Bildet er likt v2 | CP `3b87710`; `skeleton/min-rolle.v2.json`, `skeleton/min-rolle-tilstander.v2.json` (v2-tilstanden har fått `revokedNotes`) |
| 4 | Explore-beskrivelsene lovet fortsatt «invitation code» | Rettet: `role.issue`, `admit.propose`, `newRole.recipient.set` og `GroupRecipientResolving` sier «identity id» | CP `3b87710` |
| 5 | Nøkkelnavnet `state` er likt i gruppecellen og medlemskapscellen | Rettet på en annen måte: navnet beholdes, fordi flatene leser en celles tilstand som `<etikett>.state.…` (`group.state.…`, `myRole.state.…`) og det godkjente skjelettet leser `myRole.state`. Testen sjekker nå at nøklene malen deler navn med gruppecellen er nøyaktig de tre beslutningsnøklene og `state`; settet av tilganger er i tillegg låst eksakt | CP `3b87710` (`testTheTemplateGrantsOnlyTheMembershipKeys`) |
| 6 | `images/accept/README.md` sa fortsatt «(Ifi, UiO)» og at ingen celle binder `myRole` | Rettet | `images/accept/README.md` |
| 7 | Gi rolle-bildet viste en oppdiktet id og et annet suffiks i linja under | Rettet: skrivertesten slår opp Ola med Olas egen identitets-id (`00000000-0000-0000-0000-000000000002` i testen). Suffikset i linja under er fra Olas `did:key`, som før | CP `3b87710`; `images/accept/tilstander/gi-rolle-tilstander.faktisk.json` |
| 8 | Testtabellen manglet kjøringer for CS `6787cbfd` og PY `fa481a7` / GO `a0f9eea` | Rettet: radene står i avsnitt 1 med loggene | avsnitt 1 |
| 9 | «(Ifi, UiO)» står som visningsnavn i noen CP-tester for organisasjonshvelv | Avvist: det er testdata for organisasjonshvelvet og genesis (`OrganizationVaultTests` m.fl.), ikke navnet gruppa utsteder roller under. Gruppefixturen, interop-fixturen, CellScaffold-malen og PDD-tilstandene bruker «Informasjonssystemer» | `grep` i CP |

### Opptelling etter 05.12

- §3 (forventningskontrakten): 0 oppfylt, 6 delvis, 2 ikke oppfylt (uendret). Rad 4 har nå `myRole` bundet, men CellScaffold har ingen vert for flaten.
- §5 (avledede tester): 25 oppfylt, 11 delvis, 4 ikke oppfylt, 1 blokkert. Endret: `test.ge.status-offline` og `test.skeleton.purpose-actions-reachable` fra delvis til oppfylt (Linux). `test.skeleton.no-unreachable-elements` er fortsatt delvis: merknaden om trukket rolle er rettet (CP `3b87710`), men seksjonen `TESTRESULT.md#reachability` som testen peker på, finnes ikke. `test.ge.profile-honest` er fortsatt delvis (evidenslenken mangler).

### Fortsatt ikke gjort

1. Mac-kjøringen (I6-9): CP full suite og TSan, BindingTests (approve-binding), CS App-målet, Binding og CellApple. Trenger Kjetils vindu.
2. PR-er for grenene fra iterasjon 5 og 6. Hovedøkta åpner dem etter DCO-rebasen.
3. Porten I6-8: katalog og ledger på staging og andre noder leses før fletting.
4. Staging gjennom Deploy-toget: genesis med policy v1, Petter som testidentitet, policy v2, e2e i web og Binding, lastetid, side om side fra kjørende flater.
5. I6-10 (oppslag fra kontekst) etter første ekte genesis.
6. CellScaffold-vert for Mine roller: CellBase bygger konfigurasjonen (`GroupSurfaceConfiguration.make(.myRoles, for:)`, CP `3b87710`), men CellScaffold serverer den ikke ennå, og heller ikke eierflatene.
