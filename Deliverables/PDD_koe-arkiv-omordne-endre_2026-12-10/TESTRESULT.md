# TESTRESULT — WP1–WP3 (HD-0663), 11.12.2026

Utfører: Claude (Losen-tråden, Mac-en). Bestiller: Kjetil (G2 11.12 16:41Z). Formålet er ikke vurdert oppnådd: det avgjør
Kjetil.

Kode: `_losen-queue/verktoy/ko.py`, `verktoy/migrer-hold.py`, `verktoy/test_ko.py` og `verktoy/fixtures/ko/`.
Runner-kandidat: `_losen-queue/runner.sh.kandidat-20261211`. `_losen-queue` er ikke et git-repo, så kopiene i `kode/` her
er de versjonerte. sha256 da testene ble kjørt:

| Fil | sha256 |
|---|---|
| runner.sh (i drift, før bytte) | f03ffe5870855acee9df224e38976d90bbc6a9775530982a7f8fb7ae09ba4cfc |
| runner.sh.kandidat-20261211 (`kode/runner.sh`) | 2b59ab3c35ab39f7500704c85bfbea25a58dcdef5e2c0d1d9858e86825ff5c68 |
| verktoy/ko.py | f58b0b2a3b6331ee4f2bd547544dc1a826bada3cbc9dca3c088f4bd5f0c244f2 |
| verktoy/migrer-hold.py | ab3f31f77ec07b09745759e9c585564da9839f92f22977f1c48584893563687f |
| verktoy/test_ko.py | e6d02f4d486b377aa460703676d08d6fa5755313f87424b11fd5fc4c27f909fc |

Kommando (fra `_losen-queue/`, testrot på `/Volumes/HavenBygg/koe-arkiv-20261211/test`, aldri den ekte køen):

    PYTHONDONTWRITEBYTECODE=1 KO_RUNNER=$PWD/runner.sh.kandidat-20261211 perl -e 'alarm 900; exec @ARGV' /usr/bin/python3 verktoy/test_ko.py -v

| Kjøring | Resultat | Bevis |
|---|---|---|
| Kandidat, kjøring 1 | 26 av 26 grønne (147 s) | `evidence/test-kandidat-1.txt` |
| Kandidat, kjøring 2 | 26 av 26 grønne (81 s) | `evidence/test-kandidat-2.txt` |
| Runner i drift (f03ffe58), bare RunnerTest | 2 av 6 grønne. Røde: flytt nr. 3 først, rang på tvers av baner, touch/endring, stopp | `evidence/test-gammel-runner.txt` |

Den siste raden viser at runnertestene fanger forskjellen: uten endringen i `eldste_i` følger runneren ikke rangen.
Testene «uten meta» og «arkivert startes aldri» er grønne også med den gamle runneren, som ventet.

Endringen i runneren: `evidence/runner.diff` (93 linjer).

## kontrakt

- `KontraktTest.test_fixture_start_og_operasjoner`: fixturen `contract/fixtures/tre-jobber.json`, 8 steg
  (list, flytt, arkiver, gjenopprett, endre, avvist flytt, flytt til 3, avvist arkivering uten grunn). Grønn.
- `test_list_lager_meta_med_ankomst_lik_mtime`: første observasjon lager meta med rang = ankomstMs = mtime × 1000. Grønn.
- `test_ukjent_jobb_og_ugyldig_felt`: ugyldig modus, skript utenfor `HAVEN-Deploy/_handoff/` og ikke-tall frist avvises,
  og jobben er tilbake som `.job` etterpå. Grønn.

## plass

- `PlassTest.test_endre_ti_ganger_og_touch_tre_ganger`: rang og rekkefølge er uendret, feltene er endret. Grønn.
- `RunnerTest.test_touch_og_endring_flytter_ikke`: samme mot runneren. Startrekkefølgen er r1, r2, r3. Grønn.
- `test_flytt_opp_ned_til_forst_sist`, `test_omnummerering_naar_naboene_er_tette`, `test_flytt_paa_tvers_av_baner`,
  `test_foran_gaar_foran_og_kan_ikke_flyttes` og `test_bytt_bane_beholder_rang`: grønne.
- `RunnerTest.test_flytt_nr3_forst_og_runneren_folger`: tre jobber, nr. 3 flyttet først. runner.log viser START r3, r1, r2.
  Meta følger jobbene til `done/`. Grønn.
- `RunnerTest.test_rang_paa_tvers_av_baner`: y1 flyttet foran x1 i en annen bane, og runneren starter y1 først. Grønn.
- `RunnerTest.test_uten_meta_er_det_som_for`: uten meta følger runneren mtime som før. Grønn.

**Funn (finnes også i runneren før 11.12, ikke rettet her):** første versjon av krysstesten (x2 flyttet foran x1 i
bane x, y1 i bane y, MAKS_SAMTIDIGE=1) ble grønn én gang og rød én gang (x2, y1, x1). Årsaken ligger i koden.
`plass_ledig` hopper over baner med `.bane-<b>.opptatt`, og banen fjerner markøren først etter at jobben er
flyttet til `done/`. I det vinduet kan tilsynet starte en annen bane, selv om banen som nettopp ble ferdig har en eldre
jobb. Logikken er den samme med mtime, så feilen gjelder ikke bare rang. Det er ikke målt mot den gamle runneren.
Testen er endret slik at den måler rangen og ikke dette kappløpet. Kappløpet bør bli en egen oppgave hos Deploy-eieren.

## arkiv

- `ArkivTest.test_arkiver_og_gjenopprett`: arkivering uten grunn avvises. `ARKIV.json` har grunn, av, filer, varsel og
  slettesEtter. Gjenopprettingen gir samme plass, og arkivmappa er borte. Grønn.
- `test_arkiver_holdt_jobb_og_gjenopprett_som_holdt`, `test_kjorende_kan_ikke_arkiveres_eller_endres` og
  `test_gjenopprett_nekter_naar_id_finnes`: grønne.
- `RunnerTest.test_arkivert_startes_aldri_og_gjenopprettes_til_samme_plass`: r2 arkivert, tre runner-runder uten START
  r2. Gjenopprettet etter to nyere jobber står r2 foran dem (START r1, r3, r2, r4, r5). Grønn.
- `RunnerTest.test_stopp_legger_jobben_tilbake_som_holdt`: en jobb som sover 60 s blir stoppet, og ligger etterpå som
  `lang.job.hold.STOPPET` med prompten. Den er ikke i `done/`, og runner.log har STOPPET. Grønn.

Tilgang (ks.tilgang, delvis WP7): `TilgangTest`, 4 tester grønne. En avsender kan ikke flytte seg foran andre, kan endre
og arkivere egne jobber men ikke andres, kan flytte egne jobber nedover, og `KO-EIERE` overstyrer standardeierne.

## logg

- `LoggTest.test_en_linje_per_handling`: flytt, endre, arkiver og gjenopprett gir én linje hver. En endring uten forskjell
  gir ingen linje. `foer` og `etter` har bare de endrede feltene, og `hvem` og `naar` (UTC) er satt. Grønn.

## migrering

`MigreringTest`: tørrkjøringen endrer ingenting. `--utfor` krever kø-eier, antall arkivert er lik antall i planen,
grunnen er suffikset, og runnerens egne hold (`.job.hold`, `.job.hold.RESERVERT`) blir liggende. 2 av 2 grønne.

Tørrkjøring mot den ekte køen 11.12 16:54Z. Bare lesing, ingen filer endret, `--utfor` ikke kjørt.
Hele utskriften ligger i `evidence/migrering-torrkjoring.txt`:

- **57 jobber ville blitt arkivert**: 26 fra innboksene med frie suffikser og 31 fra `arkiv-20261110/`.
- Fra innboksene: `ERSTATTET-AV-…` (7), `TRUKKET`/`trukket` (4), bare `.hold` uten `.job` (3, i bane c), `vent`,
  `fastlaast`, `flyttet-til-bane-c`, `SPERRET-review`, `VENTER-PLASS`, `HOLDT-ROOT-1607Z`, `X-…-ROED-1440Z`,
  `AVKLAR-M2M4-DOM-0851Z`, `XML-AGG-REVIEW-0954Z`, `EKSKLUSIVT-SERVERLOEP-…`, `overtatt-claude` og `erstattet`.
- Blir liggende (runnerens egne): alle `<id>.job.hold` og `<id>.job.hold.RESERVERT`. Blant dem er
  `inbox-adminfeil/adminfeil-14-preflight-20261123.job.hold.RESERVERT` fra 23.11 og flere vanlige `.job.hold` fra
  oktober–november (blant annet `inbox/a0v3-butler-a1-fiks-3-20260929.job.hold` og fire i `inbox-astra`). Kjetil eller
  Deploy-eieren kan arkivere dem med `ko.py arkiver` og en grunn.
- 5 løse prompter uten jobb flyttes ikke: `inbox-b/b-p5-korr-focused-r1-20261008.prompt.md`,
  `inbox-c/c1-ikon-20260929.prompt.md`, `inbox-c/c2-oncomplete-20260929.prompt.md`,
  `inbox-d/d-selftest-b1-r12-3.prompt.md` og `inbox-ttl/g-ttl-r1-20261117.prompt.md`.

Neste steg krever Kjetils ord: `migrer-hold.py --utfor --som deploy` etter at han har sett lista.

## ttl

WP4, 11.12 ca. 17:15Z. `ko.py feie` sender varsel 3 dager før sletting (fil i `varsel/`, lest av HavenAgentD som sak i
«Trenger deg», kilde `job`), og sletter arkivmappa ved `slettesEtter`, logget. Runneren kaller den høyst én gang i timen.
Testet med simulert klokke (`KO_NAA`) i `TtlTest` (4 tester) og i `RunnerTest.test_runneren_feier`.

| Kjøring | Resultat | Bevis |
|---|---|---|
| Hele test_ko.py mot kandidaten med feiing | 31 av 31 grønne (76 s) | `evidence/test-kandidat-3.txt` |

sha256 for filene som ble testet og så satt i drift:

| Fil | sha256 |
|---|---|
| runner.sh (i drift fra 17:19:48Z, `kode/runner.sh`) | ad61ac5096c67b8a70d76776cb7e00a2acb277f7721428b9c078b44410078533 |
| verktoy/ko.py | 58e1f7fee0c61a41df48ac7b721c31cf991e3d131deb05e1e08eb1a22e258a8b |
| verktoy/test_ko.py | ab659fffae59096c0d894d9dd6149a7bce26d04b7c6680be3367ecead09e2d89 |

## bytte

runner.sh ble byttet 11.12 17:19:48Z, da køen var tom og ingen RESERVASJON ventet (SLUTT for forrige jobb 17:17:34Z).
Forrige runner ligger som `_losen-queue/runner.sh.forrige-20261211` (f03ffe58…). Tilbake: `cp -p runner.sh.forrige-20261211
runner.sh`. Runneren i drift har feid: `logs/.ko-feiet` = 2026-12-11T17:20:39Z. Neste jobb (delt-valg-bygg-r10, 17:23Z)
startet som før.

## hd

WP5 på lokal gren `claude/hd-koekontroll-20261211` i HAVEN-Deploy, commit 892ffc6f (ikke merget i live `HAVEN-Deploy`, ingen
remote). `hd task archive/restore/move/edit`, felt `rank`, status ARCHIVED med `archived_from`, `task next` og dispatch sorterer
på rang (uten rang: opprettet-tid, som før).

| Kjøring | Resultat |
|---|---|
| `tests/test_queuectl.py` | 10 av 10 grønne (også med /usr/bin/python3 3.9) |
| Hele hd-suiten (`unittest discover`) | grønn |
| `hd validate` i worktreet | 724 poster, 0 problemer |
| `hd validate` mot live rot | 5769 poster, 0 problemer |
| `hd task next` på live data | samme rekkefølge som verktøyet i drift |

## agentd

WP6–WP8 i HavenAgentD, lokal gren `claude/queue-control-20261211` (fra origin/main e979970), siste commit d9595ff9. Ikke
pushet. Bygd og testet i køjobber på HavenBygg (`HAVEN-Deploy/_handoff/HD-0663/agentd-koekontroll-r2.sh`), fem runder:
r1–r4 fant tre kompileringsfeil og to røde tester, som er rettet. r5 er grønn.

| Kjøring (r5, d9595ff9) | Resultat |
|---|---|
| `swift build --build-tests` | exit 0 |
| `--filter QueueControl` (samsvar, tilgang, lås, logg, format, varsel) | 11 tester grønne, hvorav 2 parametriserte × 4 køer |
| `--filter QueuesPage` (sidemodell, bro-svar, skjermbilder) | 6 tester grønne |
| `--filter AgentChallengeInboxTests` | 22 grønne |
| `--filter AgentCellsTests` | 38 grønne |
| Hele suiten | 522 Swift Testing + 47 XCTest, 0 avvik |

Bevis: `evidence/agentd-r5.txt` og `evidence/agentd-r5-hele-sammendrag.txt`.

### kontrakt (T1)

Samme fixture (`contract/fixtures/tre-jobber.json`, kopi i HavenAgentD) kjøres mot alle fire adaptere: byggekøen via
ko.py, hd via `hd.py` fra grenen i WP5, agent-spool og AgentJobs via sidecar. Alle åtte steg gir samme rekkefølge og samme
avslag (rc 2) i alle fire. Arkivposten fra Swift-sidecaren har de samme nøklene som ko.py sin (r3 fant at `gammelTilstand`
manglet; rettet).

### tilgang (T10) og kjørende (T9)

- En tråd som ikke er kø-eier, kan ikke flytte egen jobb foran andre og kan ikke arkivere andres. Den kan flytte sin egen
  bakover og arkivere den.
- En kjørende jobb kan ikke arkiveres, flyttes eller endres (`running`). Stopp går bare der køen har stopp (byggekøen);
  ellers «ikke tilgjengelig» med grunn.
- Byggekøen: ugyldig verdi avvises av ko.py og kommer tilbake som kontraktsfeil, uten loggføring.
- Hver handling gir én logglinje med hvem, når, hva og grunn.

### «Trenger deg» (T4)

`QueueArchiveNoticeProvider` gjør hver fil i `_losen-queue/varsel/` til en sak (kilde `job`, `needsHuman`). Tom mappe gir
tom liste, manglende kø gir «ikke koblet».

### flaten «Køer» (WP8)

Rendret med NSHostingView i køjobben, samme fem tilstander som de godkjente bildene: `evidence/skjermbilder/
koer-{liste,endre,arkiver,kjorer,arkiv}-v1-render.png`. Sammenlignet med `images/koer-*-v1.png`:
- Likt: kølista med KØER/FELLES, tittel og undertekst, fanene, tabellkolonnene, rad for «venter på Kjetil», ↑ ↓ Endre
  Arkiver, regelboksen nederst, arkene for endre, arkivere og kjørende jobb, og arkivet på tvers med Vis/Gjenopprett.
- Avvik: fanen «Ferdig» er ikke med (kontrakten har ingen «ferdig»-liste). Dra-håndtaket vises, men dra er ikke koblet;
  flytt går med ↑ ↓. Arbeidsmappe, skript og argument er egne felt, ikke ett. Kjørende-arket viser ikke pid og starttid.
  Skjermbildene er uten vinduets tittellinje.
- I adminvinduet står «Køer» som egen side under «Post». Siden har sin egen køliste.

## Ikke dekket ennå

- Ingenting er installert. HavenAgentD-grenen er lokal og ikke pushet; den nye agenten og menyen må bygges og installeres
  før «Køer» og varselet kan brukes.
- hd-grenen (WP5) er lokal og ikke merget i live HAVEN-Deploy. Til den er merget, viser «Deploy-oppgaver» bare liste og sier
  at arkiv og flytt ikke er tilgjengelig.
- WorkItem: ikke tilgjengelig. WorkbenchConnection har ingen `update` eller `board.moveCard`.
- Agent-spool-runneren følger rang i fila som ligger der nå, men prosessen som kjører, lastet den gamle. Den nye lastes ved
  neste omstart av `no.digipomps.haven.agent-runner`.
- Stopp er testet med en skriptjobb. Med Codex- og Claude-jobber er den ikke prøvd.
- Migreringen av .hold-filene (`migrer-hold.py --utfor`) venter på Kjetils ja.
