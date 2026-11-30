# STATUS — entitetsutvidelse som virker

- surfaces: cell,scaffold,bridge,python,binding,web,gui
- tags: identity,agreement,security,entity,link,privacy,consent

## Porter
- G1: godkjent 2026-11-25        (formålsspesifikasjon godkjent av Kjetil)
- G1-GUI: godkjent 2026-11-25        (rendret bilde godkjent — tre flater: Koble til enhet, Min entitet, hjemmescaffold)
- G2: godkjent 2026-11-25        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-11-25: opprettet
- 2026-11-25: FORMAALSSPEC iterasjon 1 (rot, 6 grener, 17 bladformål, 2 antiformål, 4 spørsmål). G1 spurt.
- 2026-11-25: G1 godkjent av Kjetil («G1 godkjent», 12:49). De fire forslagene i §6 gjelder. Neste: bilder til G1-GUI.
- 2026-11-25: 19 bilder til G1-GUI rendret med web-rendereren (0 feil, 0 Unsupported). G1-GUI spurt.
- 2026-11-25: G1-GUI godkjent av Kjetil 15:14 («G1-GUI Godkjent. 1 ja 2 ja.»). Bekreftelse før «Trekk tilbake», tre ord beholdes. Kjetil: felles funksjonalitet for alle scaffolds, ført som C3.
- 2026-11-25: PLAN.md skrevet (WP0–WP11, tre leveranser). G2 spurt.
- 2026-11-25: G2 godkjent av Kjetil 16:47 («G2 godkjent»). WP0 startet.
- 2026-11-25: WP0–WP3 grønne på Linux. WP4 bygget, ikke committet (stoppregel: fire egne tester ble røde). To valg lagt fram for Kjetil.
- 2026-11-30: Kjetil valgte «Ja, endre testene» (09:15) og «To åpne innganger i ankercellen» (09:16). De fire testene fra WP2 viser nå fersk statusliste. `identityLinks.admissionChallenge` og `identityLinks.admit` er åpne for enhver nøkkel, ingenting annet. Statuslisten kan følge med i samme konvolutt som lenkebeviset, så enheten klarer seg med de to inngangene.
- 2026-11-30: WP5. Lenkede nøkler i alle celler i Python (363 grønne) og Go (alle grønne). Sikkerhetsfunn: registeret i Swift var ordnet etter UUID alene, så et anker under en annens UUID ga eiertilgang. Rettet i Swift, Python og Go (eiernøkkel = UUID og nøkkel). Hele Linux-riggen lik `main`. Én scope-liste i CellBase; ordlistetesten er rød (11 ord utenfor). Koden er committet lokalt og ikke pushet. Mac-bygg venter på tidsluke.
- 2026-11-30: Kjetil valgte «Ja, bytt og endre testen» (10:50). Standardordet i CellBase-klienten er `same_entity`. 59 lenketester grønne på Linux.
