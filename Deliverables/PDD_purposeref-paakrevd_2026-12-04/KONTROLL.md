# KONTROLL av TESTRESULT.md og ACCEPT.md (purposeref-paakrevd, WP6)

- **Kontrollert av:** Claude (Opus 5.5), uavhengig kontrollør. Ikke forfatteren av filene.
- **Dato:** 2026-12-08, ca. 21:15Z.
- **Filer kontrollert:** `TESTRESULT.md` (356 linjer, «revidert 21Z») og `ACCEPT.md` (91 linjer) i denne mappen. Ingen av dem er endret.
- **Mot:** `FORMAALSSPEC.md` §1, §3 og §5.
- **Kilder åpnet:** svar-filene i `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/` (også `wp6/`, `pr/`), `_losen-queue/` (inbox-*, running, done, KOORDINERING.md),
  rålogger på `/Volumes/HavenBygg/purposeref-20261204/` (montert), klonen `_worktrees/deploy-purposeref-wp2`, `wp1/` i denne mappen,
  GitHub (`gh pr view`, `gh run view`, jobbloggene 147311876288 og 147360764342 hentet og talt på nytt), og `git log/show/diff` i
  CellScaffold, CellProtocol, Binding, HavenAgentD, CellProtocolDocuments og worktrees under `_worktrees/`.
- Ingen bygg eller tester er kjørt. Ingen push, commit eller checkout.

Statuser: **OK** = stemmer med kilden. **FEIL** = stemmer ikke med kilden (tall, SHA, linjehenvisning eller egen definisjon).
**UKILDET** = ingen kilde viser det.

| # | Fil:linje | Påstand | Status | Kilde / funn |
|---|---|---|---|---|
| 1 | TESTRESULT:18 | Rød gate: run 48017880374, jobb 147311876288, hode 71042332c, runner `haven-bygg-vert-midlertidig` | OK | `gh run view`: headSha 71042332c1…, jobb «Focused control-plane gates» 147311876288 failure; logg: «Runner name: 'haven-bygg-vert-midlertidig'» |
| 2 | TESTRESULT:19 | Grønn gate: run 48032289035, jobb 147360764342, hode c313e8566, runner `haven-bygg-midlertidig` | OK | `gh run view`: headSha c313e85660…, jobb 147360764342 success; Runner name 'haven-bygg-midlertidig' |
| 3 | TESTRESULT:29 | Rød gate: 3765 / 3730 unike passed, 2 / 1 failed, 20 skipped, sluttlinje `RESULTAT: 1 av 49 bolker feilet (bolknummer: 49)` 08:57:18Z | OK | Talt på nytt med samme regel: 3765, 3730, 2, 1, 20; sluttlinja 08:57:18.4589Z |
| 4 | TESTRESULT:30 | Grønn gate: 3781 / 3731, 0 failed, 20 skipped, `alle 49 bolker grønne` 10:27:13Z | OK | Talt på nytt: 3781, 3731, 0, 0, 20; sluttlinja 10:27:13.6333Z |
| 5 | TESTRESULT:32 | 29 navn flere ganger: 26×2, 3×9 (`EntityPersonBridgeProcessTests`), 50 ekstra; eksempel i bolk 9 og 24 | OK | `uniq -c`: 26 navn ×2, 3 navn ×9; eksemplet passed 10:07:05Z (bolk 9) og 10:11:23Z (bolk 24) |
| 6 | TESTRESULT:33 | `pr/cs-t5-fix.md` sier «3 781 … 3 731 unike»; «3781 bestått» i `done/purposeref-wp3-suite-r9.svar.md:3` | OK | `pr/cs-t5-fix.md:13`; r9-svar linje 3 |
| 7 | TESTRESULT:36 | 89 registreringer = 29 tester | OK | `cellscaffold-main-roede.md:26` |
| 8 | TESTRESULT:47 | T0 rød c588cd4: «Executed 12 tests, with 8 failures» (`wp0-suite-r2.svar.md:8–16`) | OK | Linje 8–16; c588cd4 finnes i `_worktrees/cp-purposeref-wp0` |
| 9 | TESTRESULT:48 | `PurposeRefNotationTests` grønne på 4ea1a1a6 og 181f807 (`:22–27`) | OK | wp0v2-suite-r2:22–27, cp-validators-r2:22–27 |
| 10 | TESTRESULT:49 | `PurposeRefSyntaxParityTests` (3) passed, 10:27:13.618Z | OK | Grønn gatelogg: tre tester 10:27:13.618–.619Z |
| 11 | TESTRESULT:50 | `testT9FormatCodesLegacyNormalizationAndSentinel` blant de 16 XCTest (r9:12) | OK | `git grep` 5da9043; r9:12 `tester=16 feil=0` |
| 12 | TESTRESULT:51 | Python bare i PR-tekst: «0 feil», «85 tester»; #76 sier Python kjører samme fixtures | OK | `pr/cpd-validators.md:20–21`; `pr/cpd-notation-fixtures.md:6, :12` |
| 13 | TESTRESULT:52 | `normalize` likt på 1053 inndata; `partition` avvek i 5 | OK | `normalize-avvik.md:15, :23, :25` |
| 14 | TESTRESULT:53 | CP 4ea1a1a6 / b9777113 (#125, merget ff67a6f5), CP 181f807 (#128, åpen) | OK | `gh pr view` #125 MERGED ff67a6f548, hode b977711343; #128 OPEN, hode 181f807116 |
| 15 | TESTRESULT:63 | 9615d9d8d kompilerer ikke på CP-pinnen 07ae223: `cannot find 'PurposeRefFormat'` (`wp6/wp3-rodforst-r2.svar.md:2–3`) | FEIL | Faktum stemmer (Package.resolved i 9615d9d8d: 07ae2237…). Men linje 2–3 er kjøremappe og CPD-rot. Feilmeldingene står på linje 7–21 (seksjonen starter linje 5). |
| 16 | TESTRESULT:63 | Proben e069a1d97 = main før #545 + `PurposeRefRequiredTests.swift` fra c313e8566 | OK | Forelder e52064196 (#544-merge); eneste diff er den fila, lik c313e8566 |
| 17 | TESTRESULT:63 | r5 av proben nådde levetiden etter 5412 s uten byggeutskrift (`wp6/wp3-rodforst-r5.svar.md:2–3`) | FEIL | 5412 s står på linje 6 (`EXIT=142 sekunder=5412`), ikke 2–3. «Uten byggeutskrift» stemmer: `rodprobe.log` på HavenBygg har 255 byte (kapasitetslinje + «Alarm clock»). |
| 18 | TESTRESULT:63, :341 | r6 ikke køet; HavenBygg 43 GiB ledig; diskvakta krever om lag 50 | OK | Ingen `purposeref-wp3-rodforst-r6` i inbox-*/running/done. `df -g`: 43 ledig. Vakta: «projected free space must remain at or above 40 GiB» etter 10 GiB reservasjon (`katalogetter.log`) |
| 19 | TESTRESULT:64 | T1 grønn i begge gatene (10:27:13.3948Z); lokalt 8/0 (`groenn-c313e8566.utdrag.log:9–20`), T1 på linje 12 | OK | Rød gate: 7 PurposeRefRequiredTests passed (alle utenom T5); grønn .3948Z; utdrag linje 12 og 18–20 |
| 20 | TESTRESULT:65 | 9615d9d8d (rød), 31b7151ee (impl.), merget via #545 (eed653ab1) | OK | `git log`; 9615d9d8d er forelder til 31b7151ee og forfar til 71042332c |
| 21 | TESTRESULT:75 | T2 ikke i 9615d9d8d; proben tar den med | OK | 9615d9d8d har T1, T3×2, T5, T13×3; proben har 8 |
| 22 | TESTRESULT:76, :87 | T2 .3952Z; T3 .3957Z og .3961Z, i begge gatene | OK | Grønn gatelogg; rød gate har dem som passed |
| 23 | TESTRESULT:95 | Binding #50, hode a5afdd356, merget adbfb7be8 2026-12-08 14:14Z | OK | `gh pr view`: MERGED 14:14:06Z, adbfb7be8d, hode a5afdd3561; treet er likt (ingen diff) |
| 24 | TESTRESULT:97 | Rød r5 23096f03e: `value of type 'HavenSurfaceDescriptor' has no member 'purposeRefs'` (`:39–52`) | OK | wp4-binding-suite-r5:39–52 |
| 25 | TESTRESULT:98 | r6 a5afdd356: Suite passed, 9 tester | OK | r6 tillegg linje 42–59 |
| 26 | TESTRESULT:99, :324 | 249/3 og 546/2 mot 252/3 og 550/2; samme tre røde (`r5:34–37`, `r6:34–37`) | OK | r5:30–37, r6:30–37 |
| 27 | TESTRESULT:100 | Rettes i HD-0601, gren `claude/binding-main-groenn` | OK | `HAVEN-Deploy/queue/tasks/HD-0601.json`; worktree på den grenen |
| 28 | TESTRESULT:101 | `WP4-DEKNING: 0 av 3` (`r6:38`) | OK | r6 linje 38 |
| 29 | TESTRESULT:111 | T5 rød i gate 48017880374: `PurposeRefRequiredTests.swift:144`, meldingen, 08:57:18.17Z | OK | Rød gatelogg 08:57:18.1714Z/.1779Z; 71042332c har samme tre som eed653ab1 |
| 30 | TESTRESULT:112 | Årsak `Mirror` / beregnet egenskap etter #541 | OK | `pr/cs-t5-fix.md:8` |
| 31 | TESTRESULT:113–114 | T5 grønn .3967Z; #546 merget 12:50Z, e31235cc1; gate på hodet | OK | Gatelogg; `gh pr view` #546 |
| 32 | TESTRESULT:124–125 | T6 rød c588cd4 (`wp0:15–16`); grønn `wp0:46`, `wp0v2:40`, `cp-val:40` | OK | Alle fire linjer stemmer |
| 33 | TESTRESULT:126 | `PurposeRefRequiredTests.swift:19–21` og `:253–269`; `SkeletonEditorCellTests…` passed | OK | Fila på e31235cc1; gatelogg 10:09:21Z |
| 34 | TESTRESULT:136 | Skanner: `check_syntax` + fullmatch, CPD dc6940a0, 753 noder | OK | `purposeref_scan.py:73`; `t7-dekning.svar.md:2` |
| 35 | TESTRESULT:137 | T7a: før 44/0/44 RØD (`:100`), main 8850007be 44/44 GRØNN (`:230`), andre repo 0 (`:307, :383, :434, :462`) | OK | Alle linjene stemmer (`:383` er Binding WP4-kandidat eb6fe7ff9) |
| 36 | TESTRESULT:138 | T7b: 1756, 1317 i `Tools/ButlerParity/` (`:231–236`); Binding 94, HAGD 10, CP 0 | OK | `:231–232`, `:308`, `:463`, `:435` |
| 37 | TESTRESULT:139 | CP-tester (`wp0v2:16–17`); CS 3 + 5 tester passed | OK | wp0v2:16–17; gatelogg 10:27:13.620–.622Z |
| 38 | TESTRESULT:147, :348 | WP2: gren `codex/purposeref-wp2`, aa99f06 + c255814, ingen remote | OK | `git remote -v` tom; `git log` |
| 39 | TESTRESULT:148–149 | Rød `t8-red.log:153–155` 14/16; grønn `t8-green.log:3–5` 22 OK; 22 metoder, tre navn | OK | Linjene stemmer; 22 `def test_` i c255814 |
| 40 | TESTRESULT:150, :224–251 | `hd task new`-utskrift 10:52Z, kast-klone c255814, register dc6940a0; poster `:51–52`; bare HD-0082/0083 nye (`:45–48`) | OK | `wp6/hd-task-new.svar.md` |
| 41 | TESTRESULT:151 | HAVEN-Deploy main 4c2a8de; 0 `purposeRef` i skjemaet | OK | `git log main`; `git show main:schema/task.schema.json \| grep -c` = 0 |
| 42 | TESTRESULT:161 | 4a998f0 nådde levetiden 3600 s i r2 og r3 (`wp6/wp5-rodforst-r2.svar.md:3`, `…r3.svar.md:3`) | FEIL | Faktum stemmer (3603 s og 3601 s, BUILD_EXIT=142), men det står på linje 6 i begge filene. Linje 3 er CPD-roten. |
| 43 | TESTRESULT:161 | r2–r6 stoppet på kompileringsfeil; r7 (9ce536a) 16/0 (`r7:7`) | OK | wp5-suite-r2…r6 har BUILD_EXIT=1 med `error:`; r7:7 |
| 44 | TESTRESULT:162–164 | r9:12 16/0 på 5da9043; XCTestCase-filer 1+6+9 = 16; #55 hode 31958a7 tom commit, merge 0afcccb5 | OK | `git grep` + teller av `func test`; `git diff` 5da9043..31958a7 tom |
| 45 | TESTRESULT:160, :172, :180, :187 | T9–T12-testnavn (16) | OK | Alle 16 finnes i 5da9043 |
| 46 | TESTRESULT:173–174 | Cutoff rød på 94a8c6d (`r8:5–9`); `PDDGateIntakeTests` 6 passed (`r9:5–8`) | OK | Linjene stemmer |
| 47 | TESTRESULT:199 | 664ccef74 rød (`r4:16, :33`); ikke rød i r5 (`:22–26`); 4d605fb77-meldingen | OK | Linjene stemmer; commit-emne stemmer |
| 48 | TESTRESULT:200 | T13 ×3 passed 10:27:13.393Z og lokalt (`utdrag:9–11`) | OK | Gatelogg .3934–.3943Z; utdrag 9–11 |
| 49 | TESTRESULT:209 | Rød `red.txt:591–593` 32/46; `:23`, `:74`; manifest 32 metoder, 46 feil | OK | Linjene stemmer (`:71` har navnet, `:74` «FAIL»); manifest `red_test_methods` 32, `red_failures_with_subtests` 46 |
| 50 | TESTRESULT:210, :213 | Grønn `new-tests-final.txt:35–37`; 32 OK på e6772bebd (`wp1-suite:21–55`); 79/79 på tre commits (`:4–14`); dc6940a0 84 (`:16–18`) | OK | Alle linjene stemmer |
| 51 | TESTRESULT:211 | Manifest-hode aa369219 (`wp1/LEVERANSE.md:9`) | FEIL | aa369219 står på `LEVERANSE.md:4` og `manifest.json:3`. Linje 9 sier bare «Ingen … commit eller push». |
| 52 | TESTRESULT:212, :317 | Før 47/2 (`before.txt:89–91`); etter 79/2 (`after.txt:90–92`, `LEVERANSE.md:163–176`) | OK | Linjene stemmer |
| 53 | TESTRESULT:214, ACCEPT:34 | #75 merget e6772beb, hode f6598bf2 | OK | `gh pr view`; treet er likt (ingen diff) |
| 54 | TESTRESULT:257–258 | Skriptet sender `agent_jobs_register` og `agent_jobs_submit` gjennom MCP | FEIL | `wp6/agentjob-mcp.sh` sender bare `agent.jobs.submit` (linje 66), fire tilfeller: uten ref, `purpose:fritekst`, `purpose://finnes.ikke-her`, gyldig ref. Ingen register-kall. |
| 55 | TESTRESULT:259 | «r1 og r2 stoppet i bygget» | FEIL | r1 kom aldri til bygget: `wp6/agentjob-mcp.svar.md` = «STOPP: Backup er ikke montert», `done/purposeref-wp6-agentjob-r1.svar.md` EXIT=75. Bare r2 stoppet i bygget. |
| 56 | TESTRESULT:259 | r2: `BUILD_EXIT=153` etter 2445 s, «Filesize limit exceeded» (`wp6/agentjob-mcp-r2.svar.md:6`) | FEIL | Linje 6 har bare `BUILD_EXIT=153 sekunder=2445`. Ordlyden «Filesize limit exceeded» står i `_losen-queue/inbox-prhagd/purposeref-wp6-agentjob-r3.prompt.md:2`, ikke i den siterte fila. (153 = 128 + SIGXFSZ, så tolkningen er rimelig.) |
| 57 | TESTRESULT:260, :344 | Køens filgrense 2 GiB; r3 løfter den og ligger i køen | OK | `runner.sh:226` (ulimit 2 GiB); `agentjob-mcp.sh:18`; `inbox-prhagd/purposeref-wp6-agentjob-r3.job` |
| 58 | TESTRESULT:269–277, :296 | Før d90e3923e: 163 kontrakter, 756 refs, 24/732, 0 bare gyldige; fire eksempler | OK | `wp6/katalog.svar.md:4, :12–17, :25–30`; 164 `WP6KATALOG`-linjer i loggen (163 + antall-linja) |
| 59 | TESTRESULT:280 | r2 mistet loggen da HavenBygg falt ut 15:15Z | OK | `wp3-rodforst-r2.svar.md:39–46` («Device not configured», slutt 15:15:13Z); agentjob-r2-prompten |
| 60 | TESTRESULT:280 | r5 stoppet av diskvakta ved 46,9 GiB (`wp6/wp3-rodforst-r5.svar.md:4–5`) | FEIL | Faktum stemmer, men linje 4–5 er tom linje og en overskrift. Tallet står i `/Volumes/HavenBygg/purposeref-20261204/wp3-20261208T170023Z/katalogetter.log:1–2` og i `_losen-queue/KOORDINERING.md:11129`. |
| 61 | TESTRESULT:290–297 | Dekningstabellen (`:8`, `:137`, `:140`, `:229`, tillegg, `r6:38`, katalog) | OK | Alle tall stemmer med linjene |
| 62 | TESTRESULT:303–305 | Book 23 745/0; hd 542/1/541/0; 9 og 31 | OK | `pr/cpd-validators.md:21`; `backfill-live.log`; `wp2-LEVERANSE.md:77–78` |
| 63 | TESTRESULT:314–316 | CP-regresjon: 2161→2171, 2167→2177, 2203→2206, differanse = nye | OK | Linjene i de tre svar-filene stemmer |
| 64 | TESTRESULT:319 | WP2: 10 → 32 tester OK; 542 poster, 0 problemer | OK | `wp2-LEVERANSE.md:39–43, :66–68` |
| 65 | TESTRESULT:320–321 | da05fca25 3994/89/29/komplett=0; 34f09e445 4022/0/26/1; d90e3923e 4001/90/29 | OK | Svar-filene linje 5–6; 29 `rød:`-linjer i linje 5–50 |
| 66 | TESTRESULT:323 | HAGD 438 og 441 swift-testing, XCTest 0 og 16 | OK | Summene stemmer (20+25+301+59+33, 20+25+302+59+35) |
| 67 | TESTRESULT:327 | 34f09e445 inneholder også #544 (HD-0570) | OK | Se merknad 3: inneholder HD-0570-endringene i form fra før rebase, ikke #544-hodet 3df56de47 |
| 68 | TESTRESULT:329 | r9 `komplett=0`: 7 sammendrag mot 1 «.xctest started»; seks har 0 tester | OK | `wp6/wp5-r9-komplett.svar.md:33–49` |
| 69 | TESTRESULT:330 | Binding r4 0 røde; r5 3f301f471 `switch must be exhaustive` (`:61`); a5afdd356 legger til `.TimeInput, .DateInput` i `inspectSkeleton` | OK | r4:11/19/27; r5:61; `git diff 3f301f471 a5afdd356` |
| 70 | TESTRESULT:331, ACCEPT:71 | #125 merget på b9777113; treet likt 4ea1a1a6 utenom en README | OK | PR-tekst `pr/cellprotocol-wp0-v2.md:8`; bekreftet med `git diff 4ea1a1a6 <pr125-hode>`: bare README.md |
| 71 | TESTRESULT:343 | wp5-rodforst-r3 «kjører» | OK | `_losen-queue/running/purposeref-wp5-rodforst-r3.job` |
| 72 | TESTRESULT:343 | «Mac-en har 5–7 parallelle Swift-bygg, last 10–13» | UKILDET | Ingen kilde viser 5–7 eller 10–13. Nærmeste: `KOORDINERING.md:11101` (16:28Z: «13 byggeprosesser i U …, last 13») |
| 73 | TESTRESULT:349–350, :355–356 | #128/#77 åpne, #124/#73 åpne; STATUS.md-sitater; 533 mot 542 | OK | `gh pr view`; `STATUS.md:7, :23`; `FORMAALSSPEC.md:29` |
| 74 | TESTRESULT:6, ACCEPT:11 | Definisjon «blocked»: beviset er bestilt som jobb i Losen-køen | FEIL | `purposeref-wp3-rodforst-r6` er ikke køet (TESTRESULT:63 og :341 sier det selv; ingen fil i inbox-*/running/done). Radene T1, T2, T3, T5, T13 og #katalog-utdrag oppfyller altså ikke egen definisjon. |
| 75 | ACCEPT:20 | F0 delvis; CPD #76 merget b5a5c726 | OK | `gh pr view` #76; vurderingen følger definisjonen (validatorene ikke merget) |
| 76 | ACCEPT:21–23, :31–33 | A1–A3, B4–B6 «bevis foreligger for grønn» + «Rød først: blocked» | OK | Fakta stemmer. Se merknad 1 om blandede vurderinger. |
| 77 | ACCEPT:24 | A4 bevis foreligger; Binding #50 adbfb7be8 | OK | Grønn T4 på a5afdd356, som har samme tre som merge-commiten |
| 78 | ACCEPT:25 | A5 bevis foreligger; 16 av 16 evner med registrert ref | OK | `t7-dekning.svar.md:229`; gate grønn på #546-hodet |
| 79 | ACCEPT:26 | A6 bevis foreligger | OK | Fakta stemmer. Se merknad 2. |
| 80 | ACCEPT:27–30 | A7 delvis, B1 delvis, B2 og B3 bevis foreligger; HAGD #56 merget e9799703 | OK | `gh pr view` #56 e979970386; tallene stemmer med TESTRESULT |
| 81 | ACCEPT:35 | «Hele suiten: bevis foreligger for CP, CPD, HAVEN-Deploy-klonen, HAGD og CS-gaten» | FEIL | Mot egen definisjon (linje 8: «grønn på kode som er merget»). HAVEN-Deploy-klonen er ikke merget (B1 er «delvis» av samme grunn). CP #128 og CPD #77 er heller ikke merget, og CPD #77 har ingen suite i bevisfilene. |
| 82 | ACCEPT:43–58 | PR-tabellen, 15 PR-er: tilstand, tid, merge-commit og hode | OK | Alle 15 stemmer med `gh pr view` |
| 83 | ACCEPT:60 | #545 merget 08:21Z; gaten ferdig 09:06Z, rød på T5 | OK | `gh pr view`; jobb 147311876288 completedAt 09:06:11Z |
| 84 | ACCEPT:64–66 | Jobb-id-ene for blocked-punktene | OK | r6: ikke køet (som TESTRESULT sier); wp5-rodforst-r3 i `running/`; wp6-agentjob-r3 i `inbox-prhagd/` |
| 85 | ACCEPT:20–35, TESTRESULT:66, :150, :165, :281, :286 | Lenker og ankre | OK | Alle 16 lenker i ACCEPT og 5 interne lenker i TESTRESULT peker på ankre som finnes |

**Sum: 85 kontrollert, 74 OK, 10 FEIL, 1 UKILDET.**

## FEIL og UKILDET, med forslag

1. **TESTRESULT:63 (rad 15).** Bytt `(wp6/wp3-rodforst-r2.svar.md:2–3)` med
   `(wp6/wp3-rodforst-r2.svar.md:7–21; pinnen fra Package.resolved i 9615d9d8d)`.
2. **TESTRESULT:63 (rad 17).** Bytt `(wp6/wp3-rodforst-r5.svar.md:2–3)` med `(wp6/wp3-rodforst-r5.svar.md:6)`.
3. **TESTRESULT:161 (rad 42).** Skriv: «nådde levetiden i både r2 (3603 s) og r3 (3601 s), `BUILD_EXIT=142`
   (`wp6/wp5-rodforst-r2.svar.md:6`, `wp6/wp5-rodforst-r3.svar.md:6`).»
4. **TESTRESULT:211 (rad 51).** Bytt `manifest-hode aa369219, wp1/LEVERANSE.md:9` med
   `grunnlag aa369219, wp1/LEVERANSE.md:4 og wp1/evidence/manifest.json:3; «ingen commit», LEVERANSE.md:9`.
5. **TESTRESULT:257–258 (rad 54).** Skriv: «… starter `haven-agentd-mcp` med egen `--root` i kjøremappa og sender
   `agent.jobs.submit` gjennom MCP i fire varianter: uten ref, `purpose:fritekst`, `purpose://finnes.ikke-her` og gyldig ref.
   `agent_jobs_register` er ikke med i skriptet.» (Eller legg register-kallet inn i skriptet før r3 kjører.)
6. **TESTRESULT:259 (rad 55).** Skriv: «r1 stoppet før bygget fordi Backup ikke var montert (`wp6/agentjob-mcp.svar.md`, EXIT=75).
   r2 stoppet i bygget: …»
7. **TESTRESULT:259 (rad 56).** Skriv: «r2: `BUILD_EXIT=153` etter 2445 s (`wp6/agentjob-mcp-r2.svar.md:6`). 153 = 128 + SIGXFSZ,
   altså «Filesize limit exceeded» (`_losen-queue/inbox-prhagd/purposeref-wp6-agentjob-r3.prompt.md:2`).»
8. **TESTRESULT:280 (rad 60).** Bytt `(wp6/wp3-rodforst-r5.svar.md:4–5)` med
   `(/Volumes/HavenBygg/purposeref-20261204/wp3-20261208T170023Z/katalogetter.log:1–2; r5-svar linje 9: EXIT=75 etter 4 s)`.
9. **TESTRESULT:6 og ACCEPT:11 (rad 74).** Endre definisjonen så den dekker r6, for eksempel:
   «**blocked:** beviset venter på bygg (kø/disk). Jobb-id står ved siden av. Står det «ikke køet», er jobben ikke lagt inn ennå,
   og grunnen står i tabellen «Åpne punkter».» Alternativt: legg `purposeref-wp3-rodforst-r6` i køen (med `.hold` til disken har
   ≥ 50 GiB), så definisjonen holder.
10. **ACCEPT:35 (rad 81).** Skriv: «**delvis.** Grønn på merget kode for CP (#125), CPD (#75), HAGD og CS-gaten på #546.
    HAVEN-Deploy-klonen er grønn, men ikke landet. CP #128 og CPD #77 er ikke merget, og #77 har ingen suite i bevisfilene.
    Binding: 0 nye røde, tre røde fra main (HD-0601).»
11. **TESTRESULT:343 (rad 72, UKILDET).** Skriv: «Eksterndisken var mettet: 13 byggeprosesser ventet på IO, last 13 (16:28Z,
    `_losen-queue/KOORDINERING.md:11101`).» Eller oppgi kilden for 5–7 og 10–13.

## Merknader

1. **Blandede vurderinger i ACCEPT.** A1, A2, A3, A5, B2, B4, B5 og B6 har «bevis foreligger (for grønn)» og samtidig «blocked» for
   rød først. ACCEPT:7–11 definerer fire rene verdier. §3 i spesifikasjonen krever «før (rød) og etter (grønn)». Kjetil bør vite at
   «bevis foreligger» her bare gjelder grønt. Et ryddigere valg er én verdi per rad, for eksempel «blocked (grønt foreligger)».
2. **A6.** §5 sier at T6 også har en «katalogtest for innsamlet skjelett-ref». TESTRESULT:126 sier at den ikke finnes som egen test,
   bare gjennom T1. Grønt er vist på 4ea1a1a6 og 181f807, ikke på den mergede b9777113 (treet er likt utenom en README, kontrollert).
   Etter ACCEPT:9 («en del av verifikatoren mangler») kan A6 like gjerne være «delvis». Det er en vurdering, så den er ikke talt som FEIL.
3. **TESTRESULT:327.** 34f09e445 har ikke #544-hodet 3df56de47 som forfar. Den har HD-0570-endringene i form fra før rebase.
   For eksempel finnes 3df56de47 («Prosess-brotester …») ikke i 34f09e445. «inneholder også #544» bør bli
   «inneholder de fleste HD-0570-rettingene fra før rebase (ikke #544-hodet 3df56de47)».
4. **«main før #544/#545» (TESTRESULT:269, `t7-dekning.svar.md:4`).** d90e3923e er main 06.12. Mellom den og #544 kom #538, #540,
   #541 og #542. Ordlyden er sann, men «main 06.12 (d90e3923e)» er mer presis, fordi #541 også endret purposeRef-lesingen.
5. **Testnavn mot §5.** §5 nevner `ConfigurationCatalogCellTests` (T1), `ChatPurposeResourceRouterTests` (T3), `ScheduledEventServiceTests`
   (T12) og `WorkItemCellTests` (T13). TESTRESULT bruker i stedet `PurposeRefRequiredTests` i CellScaffold og HavenAgentD.
   Det er greit, men avviket er ikke nevnt i TESTRESULT.
6. **«main» som ikke lenger er main.** CPD main er nå 2e54e364 (dc6940a0 ligger under). CellScaffold main er nå 7a1596a86 (8850007be ligger
   under). Tallene gjelder SHA-ene som er oppgitt.
7. **A5/T5.** Gaten kjørte på c313e8566. Merge-commiten e31235cc1 har i tillegg #547 (12 filer). Dokumentene sier dette selv (ACCEPT:60).
8. **wp5-rodforst-r3.** Rød-delen er ferdig og feilet på levetiden (svar-fila 21:31Z). Jobben står fortsatt i `running/` (grønn-delen).
   «r3 (kjører)» i TESTRESULT:343 og «nådde levetiden … i r3» i :161 er derfor begge sanne.
9. Kommentaren i `wp6/agentjob-mcp.sh:17` sier at r1 døde av «Filesize limit exceeded». Det stemmer ikke med r1-svaret (Backup ikke
   montert). Det er skriptet, ikke dokumentene, men samme feil gikk inn i TESTRESULT:259.

## Rettet etter kontrollen (2026-12-08, Claude WP6)

Alle 10 FEIL og 1 UKILDET over er rettet i TESTRESULT.md og ACCEPT.md med teksten som er foreslått:
linjehenvisninger (1–4, 8), agentjobbteksten (5–7), «ikke køet» i definisjonen av blocked (9), «Hele suiten» satt til
«delvis» (10) og kilden for byggelasten (`KOORDINERING.md:11101`). Fra merknadene er også 34f09e445/#544 og
«main før #544/#545» presisert, og ACCEPT definerer «bevis foreligger for grønn … rød først: blocked».
Ikke endret: A6 står som «bevis foreligger» (katalogdelen bare gjennom T1, som er sagt), og avviket i testklassenavn mot §5.
Kontrollen er ikke kjørt på nytt etter rettingene. Når de fire blocked-radene fylles inn, kontrolleres bare de radene.
