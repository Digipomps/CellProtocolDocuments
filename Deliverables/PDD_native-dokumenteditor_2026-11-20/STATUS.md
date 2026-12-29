# STATUS — native dokumenteditor

- surfaces: binding, cell, gui, skeleton
- tags: binding, collaboration, document, gui, swift

## Porter
- G1: godkjent 2026-11-22
- G1-GUI: godkjent 2026-11-22
- G2: godkjent 2026-11-22
- G1 iterasjon 2 (uten polling): godkjent 2026-12-29
- G2 iterasjon 2 (uten polling): godkjent 2026-12-29
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-12-29 (godkjent av Kjetil 29.12): henting hvert 2. s (WP5) og hjerteslag hvert 30. s (WP7) byttes ut med hendelser. Hvorfor: Kjetils regel «INGEN POLLING», skjerpet 16.12.2026. Godkjenningene fra 22.11 gjelder iterasjon 1.

## Logg
- 2026-11-20: opprettet
- 2026-11-20: iterasjon 1 av FORMAALSSPEC.md og 7 mockup-bilder. G1 og G1-GUI spurt
- 2026-11-21: §6 besvart (1 og 2 ja, alt i én levering). Bekreftelse av G1 og G1-GUI spurt
- 2026-11-22: G1 og G1-GUI godkjent av Kjetil (beslutningskort). PLAN.md skrevet, G2 spurt
- 2026-11-22: G2 godkjent («G2 godkjent»). Spørsmål om UIKit/AppKit besvart: rik tekst i SwiftUI TextEditor krever iOS\/macOS 26; gulvet er 16\/13, så skriveflaten er UITextView\/NSTextView pakket i SwiftUI
- 2026-12-29: iterasjon 2 av FORMAALSSPEC.md og PLAN.md skrevet fra lesing av kode. Ingen kode endret, ingenting bygget eller målt. WP0 fra iterasjon 1 ble ikke funnet levert (ingen TESTRESULT.md) og blir WP15
- 2026-12-29: G1 og G2 for iterasjon 2 godkjent av Kjetil i Claude Code-økt 7982ff5e: «Godkjent G1 og G2». Fletting og installasjon er ikke godkjent og spørres om hver for seg
- 2026-12-29: WP15–WP18 skrevet i CellProtocol f0ac0665d. 2539 tester kjørt, 1 rød som kommer fra main (#164). Flow etter kanalbytte virker ikke, målt og meldt til cellbridge-aldri-nede. PR åpnes som utkast. Se TESTRESULT.md
- Eget punkt, ikke i denne planen: HD-0821 ber editoren sende documentId i hver endring, ellers kan en sen endring havne i dokumentet som er åpent
