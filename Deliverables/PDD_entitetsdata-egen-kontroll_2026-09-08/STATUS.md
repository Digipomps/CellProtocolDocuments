# STATUS — entitetsdata egen kontroll

- surfaces: binding, cell, gui, skeleton
- tags: ai, autorisasjon, eierskap, entitet, tillit

## Porter
- G1: godkjent 2026-09-15, delta godkjent 2026-09-19, tillegg §2B godkjent 2026-12-31    (formålsspesifikasjon iterasjon 8)
- G1-GUI: godkjent 2026-09-15 (seks tilstander), v2 godkjent 2026-12-31 (fire bilder i §3)
- G2: godkjent 2026-09-22; PLAN §7 (skive 1 av §2B) godkjent 2026-12-31    (Kjetil: «Ok - du implementerer som i PLAN §0.1.»)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-09-08: opprettet
- 2026-09-15: G1 godkjent av Kjetil. Samtidig fire klargjøringer som gjør treet enklere, ikke større:
  entitetsankeret opprettes i det øyeblikket entiteten trenger å persistere entitydata; adressebok-import
  for å invitere noen uten HAVEN-representasjon *er* en slik hendelse; VC-bevis hører også hjemme i
  entitydata; betaling via Palazzos egen PSP kommer senere og avhenger av at DiMyMint og
  DiMyMicropayments hentes inn. Konsekvens: §6.1 og §6.2 bortfaller — importen og genesis er samme flyt,
  ikke to runder. Neste port er G1-GUI.
- 2026-09-15: G1-GUI godkjent. Kjetil ba samtidig om at manglene i images/README.md legges fram
  som vurderbare utvidelsesforslag for skjelettet (SKELETON_UTVIDELSER_2026-09-15.md), og om at
  invitasjonsopplevelsen tas opp som egen formalsoppgave.
- 2026-09-19: G1 hel igjen. Kjetil godkjente de to bladene som kom til i iterasjon 5
  (owner-brings-their-own-model, every-model-path-is-declared). Neste port: G2 / PLAN.md.
- 2026-09-21: PLAN.md skrevet, venter på G2. 15 arbeidspakker 1:1 mot bladformålene, i seks
  leveringsrunder. dataflow.md, contract/ (tre skjemaer, tolv fixturer, check_fixtures.py — 0 avvik)
  og handoff/README.md er på plass. §5 supplert med de åtte testene §1 navngav men tabellen manglet.
  WP11 (Apple Intelligence-veiene) er blokkert på §6.5 til jeg har lest Apples dokumentasjon.
- 2026-09-22: Kjetil rettet en feil i dataflow.md. Entiteten er en eierskapsgrense, ikke en
  maskingrense: en celle i skyen som eies av meg er innenfor min entitet. Regelen er uniform, og
  Agreement er eneste dør — for data og for funksjonalitet. §2A.4 skrevet, testen skjerpet til å
  dekke handlinger, ny test for at en Agreement gir nøyaktig sitt omfang, og begrunnelsen for
  gateway i appen skrevet om (rekkevidde til lokale modeller + tilgjengelighet uten scaffold).
- 2026-09-22: G2 godkjent. Runde 1 (WP1 genesis + WP2 autorisasjon via IdentityLink) skrevet som
  patch med tester og lagt i handoff/runde1/. 1 283 linjer: to nye CellBase-filer med logikken,
  én ny autorisasjonssti (.linkedIdentity) med linkRef, identiske grep i Vapor- og Apple-ankeret,
  og 25 tester i tre filer. Ingenting kompilert — Kjetil kjører preflight/apply/verify med Codex.
  Forsegling ved første batchPersist er med i koden, men UTESTET til runde 2 har flow-harness.
- 2026-09-22 (kveld): Runde 1 kjørt på Mac-en gjennom Finder → runde1.command (patch mot
  origin/main i eget worktree, ingen berøring av Kjetils utsjekk). CellProtocol: bygger, 1244/1244
  tester grønne, commit ebb0b7f på pdd/entitetsdata-egen-kontroll (ikke pushet). WP2 viste seg i
  hovedsak å være landet på main av en annen oppgave — min parallelle resolver forkastet, to
  herdinger beholdt (binding må være localEntityAnchor; genesis-lenke gjelder bare med gyldig segl).
  Nedstrøms: CellScaffold og Binding er røde mot CellProtocol main uavhengig av patchen
  (swift-crypto-konflikt via DiMyMint; skjeletteditor mangler Tree/ComponentSurface). Se TESTRESULT.
  Ny lærdom: lesson.read-origin-main-before-writing-a-mechanism.
- 2026-09-24: Kjetil: «Fiks det som blokker. Er ikke pdd/entitetsdata-egen-kontroll pushet så må den det.»
  Funn: (1) branchen står på e66b7f1 (ikke ebb0b7f som TESTRESULT/PLAN sa — commit.sh laget en ny
  commit), ingen remote-tracking ref → ikke pushet. handoff/runde1/push.sh + push.command skrevet:
  verifiserer worktree/branch/HEAD, merge-tester mot origin/main, pusher, åpner utkast-PR for CI.
  (2) CellScaffold-rød 22.09 var skriptets feil: downstream.sh hardkodet DiMyMint 1718fda (swift-crypto
  3.x); CellScaffold main pinner af41630 og løser swift-crypto 4.5.2. Rettet: pinnene leses nå fra
  CellScaffold sin Package.swift. Må kjøres på nytt. (3) Binding-rød (4× «switch must be exhaustive» i
  SkeletonEditor) — Kjetils utsjekk har ucommitterte endringer fra en annen tråd i nettopp de fire
  filene; rører dem ikke. Må måles på nytt mot Binding main 8ce634f6. Kjøring blokkert i kveld:
  en annen Claude-økt holder maskinen (computer use avvist tre ganger over ~5 min).
- 2026-09-24 kl. 13:45: **blokkeringene er borte.** Pushet `origin/pdd/entitetsdata-egen-kontroll` = 94a4bed
  (e66b7f1 + merge av origin/main 60bcf1d; 1248/1248 CellBaseTests), utkast-PR #47 for CI. Nedstrøms med
  riktige pinner og rene worktrees: CellScaffold og Binding bygger grønt mot både CellProtocol main og
  branchen (`handoff/runde1/downstream-20260924-134224.log`). Ingen andre tråders filer rørt. Merge av
  PR #47 er Kjetils ord. Se TESTRESULT.md#build (oppdatert).
- 2026-09-25: Kjetil: «Du kan vel ta merge #47 selv? og så kjør videre». Merget: CI 5/5 grønne, squash → origin/main 33ad8d7. Genesis er på main. Neste: runde 2 (WP3–WP5).
- 2026-09-26: **Runde 2 (WP3–WP5) grønn og pushet**: `pdd/entitetsdata-runde2` = d9bd69f, utkast-PR #50.
  9 nye tester × 2 scaffolds, 1262/1262 CellBaseTests. `test.entitet.genesis-once` (første persist) er
  ikke lenger blocked. Revokert modell fortsatt blocked (WP12). Se TESTRESULT.md#runde2.
- **Avvik som venter på Kjetil:** sporet ligger på `trace`, ikke i `chronicle` (FORMAALSSPEC sier
  chronicle). Grunn: chronicle-listen er en wire-kontrakt (EntityRelationHostParityTests). Godta, eller
  si at chronicle skal utvides til å tåle det.
- Neste: merge #50 når CI er grønn (samme port som #47), så nedstrøms-måling, så runde 3 (WP7, WP6).
- 2026-09-26 kl. 02:50: merge av #50 er klargjort (handoff/runde2/merge50.sh, CI-port som for #47, start via handoff/runde1/start-merge50.command) men ikke kjørt — skjermen ble låst. Kjøres når maskinen er tilgjengelig. Deretter nedstrøms-måling mot main, så runde 3.
- 2026-09-26 kl. 13:12: **#50 merget** (CI 4/4 grønne, squash → origin/main 7577d74). Runde 1+2 er på main. Neste: nedstrøms-måling (WP0 for invitasjon runde A), så runde 3.

## 2026-12-31: WP7 og WP8 er neste steg, med tillegg (iterasjon 8)

- 2026-12-30T23:53Z Kjetil: «Har vi en flate for å se generelle json eller ValueType data så vi kan se hvorsomhelst i entityDataene - trenger også editor.» Svaret mitt: nei, ikke mot de ekte dataene; WP7/WP8 er ikke bygget. Forslag: gjør WP8 (og WP7 under den) til neste PDD-steg med G1-GUI på bildet som finnes.
- 2026-12-30T23:58Z Kjetil: «Forsalget er godkjent» (ja til forslaget, ikke til G1-tillegget eller bildene under).
- Tillegg skrevet i FORMAALSSPEC.md §2B (seks kandidatblader, avhengigheter mot PDD_entitetsdata-plassering_2026-12-18 WP2/WP3/WP5), fire bilder `images/entitetsdata-*-v2.png` (HTML-mockup, se images/README.md), spørsmål 6.7–6.9.
- Venter på Kjetil: G1-tillegg for §2B og G1-GUI for de fire v2-bildene. G1, G1-GUI og G2 fra september gjelder fortsatt for resten.
- Kjent fra før, ikke rettet her: `purpose_dev.py validate` på main gir 3 feil for denne mappen (§1 i gammelt format, «én entydig rot; fant 24»), også før tillegget.

- 2026-12-31 01:25 Oslo: Kjetil godkjente G1-tillegg §2B, G1-GUI for fire v2-bilder og 6.7–6.9 som foreslått (én flate nett+Binding, skive 1 bare lesing, Entity Studio bygges ikke videre). Neste: PLAN for skive 1, G2.
- 2026-12-31 01:30 Oslo: Kjetil godkjente G2 for PLAN §7 (skive 1). S1.0 gjort som kodelesing samme natt, se TESTRESULT.md#editor-s1-0: dataveien endret fra entityData.query til eierens egen lesing av EntityAnchor (Explore + get).
