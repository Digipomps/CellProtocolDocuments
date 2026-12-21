# STATUS — entitetsrepresentasjon ved omtale

- surfaces: cell, scaffold, web
- tags: chat, consent, entity, privacy, reputation

## Porter
- G1: godkjent 2026-12-19        (formålsspesifikasjon godkjent av Kjetil)
- G1-GUI: godkjent 2026-12-21        (rendret bilde godkjent — bare for GUI-oppgaver)
- G2: godkjent 2026-12-21        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-18: opprettet
- 2026-12-18: iterasjon 1 skrevet. G1 ikke spurt ennå; fem spørsmål i FORMAALSSPEC §6. Bilder lages etter svar på spørsmål 1–3. Kø-post HD-0764.
- 2026-12-19: G1 godkjent. Kjetil 21:46:23Z i studentpakke-tråden (cmsg_017BWNc7M8wqE7BTHQygc1sJYVDynRiVSZtDtSdRHMk5Lw): «Sett tekst rettingen i prod. G1 godkjent.» Han svarte ikke på spørsmålene i §6 hver for seg. Losens lesning: spesifikasjonen er godkjent slik den står, altså med forslagene i spørsmål 1–4 (eksplisitt omtale, lagring hos den som nevner og hos andre etter ja, den omtalte varsles ikke, bruker velger person eller gruppe). Spørsmål 5 (omdømme, hvem som ser vurderingen) er ikke avgjort og hører til neste skive. Neste: G1-GUI-bilder, så PLAN.md for G2.
- 2026-12-20: G1-GUI-bilder v1 laget (images/, seks tilstander, web og mobil) og lagt fram for Kjetil. G1-GUI er ikke godkjent. Funn: en teststudent kan ikke åpne Entity Studio på staging 6fd91a86; posten er vist som egen flate «Personer og grupper», og valget mellom den og Entity Studio er stilt til Kjetil (images/README.md).
- 2026-12-21: G1-GUI godkjent. Kjetil 09:10:39Z i studentpakke-tråden (cmsg_017BWNc7M8wqE7BTHQygc1sJ9vs7KLyhQyUbNXKjW8GcdF): «G1-GUI godkjent». Han svarte ikke særskilt på valget mellom egen flate og Entity Studio. Losens lesning: bildene er godkjent slik de er, og de viser egen flate «Personer og grupper». PLAN.md skrevet og lagt fram for G2; G2 er ikke godkjent.
- 2026-12-21: G2 godkjent. Kjetil 10:44:04Z i studentpakke-tråden (cmsg_017BWNc7M8wqE7BTHQygc1sJWStTRLa2mFhEBPrTcinXcw): «G2 godkjent. 1. ja 2. ja 3. ja - men vær helt helt sikker på at alt virker 4. ja». Svar på spørsmålene i PLAN.md «Ja jeg trenger»: 1 push og PR mot main i CellScaffold, 2 staging når full gate og nye tester er grønne, 3 teststudentene kjører den innloggede prøven og han ser selv etterpå, 4 prod på vilkår: «Prod når nettleserprøven er 14 av 14 grønn på staging for den SHA-en som settes ut.» Til punkt 3 la han til at jeg skal være helt sikker på at alt virker.
