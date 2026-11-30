# STATUS — informasjonssystemer gruppeentitet

- surfaces: binding, cell, python, scaffold, web
- tags: access, agreement, identity, organization

## Porter
- G1: godkjent 2026-11-18 (Kjetil, beslutningskort 20:04Z: «Godkjenn G1», med rollene student (kull), researcher, supervisor)
- G1-GUI: godkjent 2026-11-18 (Kjetil 21:20Z: «G1-GUI godkjent», bildene images/*-v1.png)
- G2: godkjent 2026-11-18 (Kjetil 22:50Z: «G2 godkjent», PLAN.md WP0–WP20)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-11-23: PLAN-TILLEGG_WP11-13.md godkjent av Kjetil. Kartleggingen av koden fant sju hull i planen for WP11–13 (hvelvet glemte alt ved omstart, én eier = én nøkkel, passkey, stopp for maskineieren, egen forslagslogg, gruppeidentitet på staging, skjelett-tillegg).
- 2026-11-30: WP11 bygges etter WP11-DESIGN.md. Tre forvalg avviker fra godkjent tekst og venter på Kjetils ord (meldt i tråden 30.11): cellens eier og hvelvnøkkelen er to identiteter (FORMAALSSPEC sier «cellens eier er gruppas nøkkel»); stoppnøkkelen heter `vault.operate.stop`, ikke `group.operate.stop`; passkey signerer en hash av forslag, beslutning og godkjenner, og avslag krever også passkey.

## Logg
- 2026-11-17: opprettet
- 2026-11-17: iterasjon 1 (brief-audit, 14 formål, 5 spørsmål); G1 spurt
- 2026-11-18: iterasjon 3–4 (forskerrolle, owns-cells, svar §6, ownership-agreement); G1 godkjent av Kjetil
- 2026-11-18: 10 G1-GUI-bilder rendret med web-rendereren; G1-GUI spurt
- 2026-11-18: G1-GUI godkjent; PLAN.md (WP0–WP20) skrevet, G2 spurt
- 2026-11-18: G2 godkjent; WP0 startet
- 2026-11-30: CellProtocol #119 (lagring og gjenoppretting i hvelvet) flettet, main 0a0c138. Tag 2026.9.19 venter på Mac-sjekk og Kjetils ja.
- 2026-11-30: WP11 steg 1–11 og 13 bygget på CellScaffold-grenen claude/informasjonssystemer-wp11 (767c1aa2): 113 tester grønne på Linux (Swift 6.1), bygger med Swift 6.4. Gjenstår: steg 12 (kobling inn i appen), paritetsmatrisen for ny pin, Mac-kjøring, tag-pin.
