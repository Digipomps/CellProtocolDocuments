# STATUS — informasjonssystemer gruppeentitet

- surfaces: binding, cell, python, scaffold, web
- tags: access, agreement, identity, organization

## Porter
- G1: godkjent 2026-12-03 (Kjetil 15:54Z: «6. ja 7. ja 8. rollenavn i rollekatalogen 9. ja 10. i en egen medlemskapscelle 11. ja G1 godkjent.»; gjelder FORMAALSSPEC ved 3dde14e, iterasjon 5 og 6). Tidligere: godkjent 2026-11-18 (beslutningskort 20:04Z, iterasjon 4)
- G1-GUI: godkjent 2026-12-03 (Kjetil 20:47Z: «G1-GUI og G2 godkjent», bildene images/*-v2.png for iterasjon 6). Tidligere: godkjent 2026-11-18 (images/*-v1.png)
- G2: godkjent 2026-12-03 (Kjetil 20:47Z: «G1-GUI og G2 godkjent», PLAN-TILLEGG_ITERASJON6.md I6-0 til I6-10). Tidligere: godkjent 2026-11-18 (PLAN.md WP0–WP20)
- G3: godkjent 2026-12-05 (Kjetil 01:48Z: «Gjør alle anbefalingene. G3 godkjent - jeg legger meg»; `accept-updates/kjetil-svar-2026-12-05.md`, ACCEPT.md avsnitt 9). Stand ved godkjenningen: §3 0 av 8 oppfylt (6 delvis, 2 ikke), §5 25 av 41 oppfylt (bare Linux; 11 delvis, 4 ikke, 1 blokkert). Ikke gjort: Mac-kjøring (I6-9), PR-er (etter DCO-rebase), porten I6-8, staging gjennom Deploy-toget, I6-10

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-11-23: PLAN-TILLEGG_WP11-13.md godkjent av Kjetil. Kartleggingen av koden fant sju hull i planen for WP11–13 (hvelvet glemte alt ved omstart, én eier = én nøkkel, passkey, stopp for maskineieren, egen forslagslogg, gruppeidentitet på staging, skjelett-tillegg).
- 2026-11-30: WP11 bygges etter WP11-DESIGN.md. Tre forvalg avviker fra godkjent tekst og venter på Kjetils ord (meldt i tråden 30.11): cellens eier og hvelvnøkkelen er to identiteter (FORMAALSSPEC sier «cellens eier er gruppas nøkkel»); stoppnøkkelen heter `vault.operate.stop`, ikke `group.operate.stop`; passkey signerer en hash av forslag, beslutning og godkjenner, og avslag krever også passkey. → 2026-12-02: foldet inn i beslutning 2, 5 og 6 under.
- 2026-12-02: Gruppeentiteten flyttes til CellBase etter `GRUPPEENTITET-I-CELLBASE-DESIGN.md`. Grunn: Kjetil 1.12.2026 22:38Z: «Dette er svært sentral funksjonalitet som må være helt generell og være en del av CellBase …». WP11-DESIGN.md er erstattet. Endringene i FORMAALSSPEC, PLAN og PLAN-TILLEGG er kandidat og venter på Kjetils godkjenning; ingenting av det er godkjent.
  - Seks eierbeslutninger (designet §13). Arbeidet bygger på forvalget til Kjetil sier noe annet:
    1. Grupper kan erklæres mens noden kjører; opprettelse er lukket som forvalg.
    2. To identiteter per gruppe (cellenes eier og nøkkelforvalter), og stopp får gjenopptak.
    3. Python og Go: samme kontrakt, hasher og verdikter; vertskap i Swift.
    4. Regel-id-ene `roller`, `styring` og `medlemskap` får nøytrale navn (roles/governance/membership); norsk tekst kommer fra meldingene `rule.*`. *(Foreslås erstattet 2026-12-03 av iterasjon 6, kandidat; se under.)*
    5. Eier matches uten visningsnavn.
    6. Rollekatalogen er gruppetilstand.
  - I tillegg bygget som forvalg, venter på Kjetils svar på et beslutningskort: nonce utstedt av gruppecellen i godkjenningsutfordringen (cellen sjekker den), og vilkåret `groupRole` bundet til nodeeierens `trust.list`.
  - Grener per 02.12 (ingen PR finnes ennå for noen av dem; gjeldende stand under «Grener» lenger ned):
    - CellProtocol `claude/cellbase-group-entity-stage1-integration`: trinn 1. Mac grønn bortsett fra to CellScaffold-feil, som siden er rettet.
    - CellProtocol `claude/cellbase-group-entity` (724302e, med main 32673b3 og #120 flettet inn): trinn 2–3. Linux 933 tester grønne med Swift 6.1 og 6.4; Mac venter. Python og Go: 96 av 96 gruppetilfeller.
    - CellScaffold `claude/cellprotocol-pin-1d07a40` og `claude/gruppeentitet-vertskobling` (pin flyttet til 724302e): trinn 4. App ikke bygget; Mac venter.
    - CellScaffold `claude/informasjonssystemer-wp11` er forlatt: ingen PR, grenen står på origin (5a20e355, etter 767c1aa2 i loggen under).
- 2026-12-03: Iterasjon 6 «rolle som node» (`ROLLE-SOM-NODE.md`, FORMAALSSPEC §1 seks nye formål og approve endret, §6 spm. 6–11, revidert samme dag etter kritikk) er kandidat og venter på Kjetils G1. Grunn: Kjetil 3.12: en rolle er «en samling av tilganger og eventuelt kontekst i form av formål», med lokalisert merkelapp, og «Ja, jeg er veldig enig i det» til at tilgangen blir i hver celles Agreement-vilkår. Foreslås å erstatte beslutning 4 (nøytrale regel-id-er) (kandidat, Kjetil enig i retningen 3.12): regel-, rolle- og mal-id-er skal ikke bety noe, og kravene henger på handlingsklassene. Må lande før første ekte genesis, fordi id-ene går inn i policy-hashen. At ingen ekte genesis finnes ennå, er ikke verifisert; det er en port før flettingen. Ingen kodeendring før Kjetil har godkjent.
- 2026-12-03: PLAN-TILLEGG_ITERASJON6.md skrevet (I6-0 til I6-10: rolle-node, kvorum per tilgang, merkelapper og språknøytralt sammendrag, medlemskapscelle, fixtures og paritet i Python og Go, CellScaffold, forbrukere, porten «ingen ekte genesis», verifisering, oppslag fra kontekst etter genesis). Venter på Kjetils G2. G1-GUI v2 (eierbildene, gi-rolle-bildene og Mine roller, rettet etter bildesjekken 3.12) venter på at Kjetil ser på dem.

## Grener (stand 2026-12-04 etter rettingene fra gjennomgangen, lest med `git ls-remote origin`)

Ingen PR finnes for noen av grenene fra iterasjon 6. Ingenting er flettet, tagget eller lagt på staging.

| Repo | Gren | Hode (lokalt = origin) | Før testcommitene 04.12 |
|---|---|---|---|
| CellProtocol | `claude/cellbase-group-entity` | `7090ad4` | `4b8d851` |
| CellScaffold | `claude/gruppeentitet-vertskobling` | `63fdc731` (pinner fortsatt CellProtocol `4b8d851`) | `5e172462`, som ACCEPT.md viser til |
| PyCellProtocol | `claude/group-entity-parity-a` | `47d167f` | `b8bcfe1` |
| GoCellProtocol | `claude/group-entity-parity-a` | `a4025fb` | `a292e24` |
| CellProtocolDocuments (denne mappen) | `claude/pdd-informasjonssystemer-gruppeentitet` | `443ee0d` før endringene 04.12 under | |

Forlatt: CellScaffold `claude/informasjonssystemer-wp11` (5a20e355). Eldre: CellProtocol `claude/cellbase-group-entity-stage1-integration`, CellScaffold `claude/cellprotocol-pin-1d07a40`.

## Logg
- 2026-11-17: opprettet
- 2026-11-17: iterasjon 1 (brief-audit, 14 formål, 5 spørsmål); G1 spurt
- 2026-11-18: iterasjon 3–4 (forskerrolle, owns-cells, svar §6, ownership-agreement); G1 godkjent av Kjetil
- 2026-11-18: 10 G1-GUI-bilder rendret med web-rendereren; G1-GUI spurt
- 2026-11-18: G1-GUI godkjent; PLAN.md (WP0–WP20) skrevet, G2 spurt
- 2026-11-18: G2 godkjent; WP0 startet
- 2026-11-30: CellProtocol #119 (lagring og gjenoppretting i hvelvet) flettet, main 0a0c138.
- 2026-11-30: WP11 steg 1–11 og 13 bygget på CellScaffold-grenen claude/informasjonssystemer-wp11 (767c1aa2): 113 tester grønne på Linux (Swift 6.1), bygger med Swift 6.4. Gjenstår: steg 12 (kobling inn i appen), paritetsmatrisen for ny pin, Mac-kjøring, tag-pin.
- 2026-12-02: designet for gruppeentitet i CellBase lagt i mappen; FORMAALSSPEC (iterasjon 5), PLAN, PLAN-TILLEGG oppdatert som kandidat; WP11-DESIGN.md merket erstattet. Scaffolden pinner CellProtocol på revisjon, ikke tag.
- 2026-12-03: iterasjon 6 (rolle som node) skrevet og revidert etter kritikk; kandidat, venter på Kjetils G1
- 2026-12-03: G1 godkjent for iterasjon 5 og 6 (rolle som node). Svar på §6 spm. 6–11: alle anbefalinger. Neste: eierbildene v2 (G1-GUI) og planutvidelse (G2)
- 2026-12-03: G1-GUI (v2-bildene) og G2 (PLAN-TILLEGG_ITERASJON6.md) godkjent av Kjetil 20:47Z. I6-0 startet
- 2026-12-04: ACCEPT.md (G3) levert med side-om-side-bilder i images/accept/. G3 venter.
- 2026-12-04: `contract/` (fem kontraktfiler kopiert byte-likt fra CellProtocol `4b8d851`, med README) og `dataflow.md` (K1 til K23) lagt i mappen; `purpose_dev.py validate` gir 0 feil for denne mappen (5 feil igjen i lærdomsregisteret, utenfor mappen). FORMAALSSPEC: tillegg med audit mot koden 04.12 i §0, §3 rad 7 rettet (v2-bildene er rendret og godkjent). Book 07 §10 om gruppeentiteter. Grener oppdatert
- 2026-12-05: Kjetil 01:48Z: «Gjør alle anbefalingene. G3 godkjent - jeg legger meg». Anbefalingene 1–7 gjort (CP `138e851`, `594c229`, `89295cb`; PY `bf6d958`, `fa481a7`; GO `a9add19`, `a0f9eea`; CS `2a91a759`, `6787cbfd`; PDD `424236d`), bildene i images/accept/ laget på nytt, sjekk.v2 10 av 10. G3 godkjent. DCO-signering, PR-er, Mac, I6-8, staging og I6-10 gjenstår (ACCEPT.md avsnitt 9)
- 2026-12-05 (etter godkjenningen): gjennomgangen av rettingene. Innehaversjekken og `admission.agreement` avgjøres likt i Swift, Python og Go med svar i interop-fixturen; Mine roller er en flate CellBase bygger med referansen `myRole`; merknaden om trukket rolle vises uten rotdata; ingen Explore-beskrivelse lover invitasjonskode; Gi rolle-bildet bruker Olas egen id (CP `3b87710`, PY `30ab7a5`, GO `72aaf04`, CS `6015e4f3`). Ett funn avvist med grunn (ACCEPT.md avsnitt 9, «Gjennomgangen av rettingene»).
- 2026-12-05: Gjennomgangen av rettingene (CP `3b87710`, PY `30ab7a5`, GO `72aaf04`, CS `6015e4f3`, PDD `a2fd469`): CP 1006/2/0 på Swift 6.1 og 6.4, CS 93/0 på 6.1 og 6.4, PY 574, GO 121/1 hopp/0, fixturer like (225). Anbefaling 8 (DCO): CP- og CS-grenene er skrevet om med `Signed-off-by` på hver commit, samme tre (CP `88b36bf`, CS `fad651e7`); CS pinner deretter CP `88b36bf` (CS `b952aad3`). De gamle hodene ligger på `…-pre-signoff`-grener så id-ene i bevisene finnes. PY, GO og CPD krever ikke DCO og er ikke skrevet om. PR-ene er ikke åpnet: CellProtocol-PR-er starter `security-regression-macos` (betalt macOS-CI) også som utkast, så de åpnes etter Mac-kjøringen.
