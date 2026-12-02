# STATUS — informasjonssystemer gruppeentitet

- surfaces: binding, cell, python, scaffold, web
- tags: access, agreement, identity, organization

## Porter
- G1: godkjent 2026-11-18 (Kjetil, beslutningskort 20:04Z: «Godkjenn G1», med rollene student (kull), researcher, supervisor; gjelder iterasjon 4. Iterasjon 5 (2026-12-02: many-groups, cellbase-feature, generic-consumer og fire endrede formål) er kandidat og venter på Kjetil)
- G1-GUI: godkjent 2026-11-18 (Kjetil 21:20Z: «G1-GUI godkjent», bildene images/*-v1.png)
- G2: godkjent 2026-11-18 (Kjetil 22:50Z: «G2 godkjent», PLAN.md WP0–WP20)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-11-23: PLAN-TILLEGG_WP11-13.md godkjent av Kjetil. Kartleggingen av koden fant sju hull i planen for WP11–13 (hvelvet glemte alt ved omstart, én eier = én nøkkel, passkey, stopp for maskineieren, egen forslagslogg, gruppeidentitet på staging, skjelett-tillegg).
- 2026-11-30: WP11 bygges etter WP11-DESIGN.md. Tre forvalg avviker fra godkjent tekst og venter på Kjetils ord (meldt i tråden 30.11): cellens eier og hvelvnøkkelen er to identiteter (FORMAALSSPEC sier «cellens eier er gruppas nøkkel»); stoppnøkkelen heter `vault.operate.stop`, ikke `group.operate.stop`; passkey signerer en hash av forslag, beslutning og godkjenner, og avslag krever også passkey. → 2026-12-02: foldet inn i beslutning 2, 5 og 6 under.
- 2026-12-02: Gruppeentiteten flyttes til CellBase etter `GRUPPEENTITET-I-CELLBASE-DESIGN.md`. Grunn: Kjetil 1.12.2026 22:38Z: «Dette er svært sentral funksjonalitet som må være helt generell og være en del av CellBase …». WP11-DESIGN.md er erstattet. Endringene i FORMAALSSPEC, PLAN og PLAN-TILLEGG er kandidat og venter på Kjetils godkjenning; ingenting av det er godkjent.
  - Seks eierbeslutninger (designet §13). Arbeidet bygger på forvalget til Kjetil sier noe annet:
    1. Grupper kan erklæres mens noden kjører; opprettelse er lukket som forvalg.
    2. To identiteter per gruppe (cellenes eier og nøkkelforvalter), og stopp får gjenopptak.
    3. Python og Go: samme kontrakt, hasher og verdikter; vertskap i Swift.
    4. Regel-id-ene `roller`, `styring` og `medlemskap` får nøytrale navn (roles/governance/membership); norsk tekst kommer fra meldingene `rule.*`.
    5. Eier matches uten visningsnavn.
    6. Rollekatalogen er gruppetilstand.
  - I tillegg bygget som forvalg, venter på Kjetils svar på et beslutningskort: nonce utstedt av gruppecellen i godkjenningsutfordringen (cellen sjekker den), og vilkåret `groupRole` bundet til nodeeierens `trust.list`.
  - Grener (ingen PR finnes ennå for noen av dem):
    - CellProtocol `claude/cellbase-group-entity-stage1-integration`: trinn 1. Mac grønn bortsett fra to CellScaffold-feil, som siden er rettet.
    - CellProtocol `claude/cellbase-group-entity` (724302e, med main 32673b3 og #120 flettet inn): trinn 2–3. Linux 933 tester grønne med Swift 6.1 og 6.4; Mac venter. Python og Go: 96 av 96 gruppetilfeller.
    - CellScaffold `claude/cellprotocol-pin-1d07a40` og `claude/gruppeentitet-vertskobling` (pin flyttet til 724302e): trinn 4. App ikke bygget; Mac venter.
    - CellScaffold `claude/informasjonssystemer-wp11` er forlatt: ingen PR, grenen står på origin (5a20e355, etter 767c1aa2 i loggen under).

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
