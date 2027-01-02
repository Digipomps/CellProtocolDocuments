# ACCEPT: «Dette kan HAVEN bli»

Dato: 2027-01-02. Koden er CellScaffold PR #675, commit `e4923d49`. Ingenting er slått sammen eller satt i drift.
Dokumentet er ikke kontrollert av en uavhengig leser.

## Det du ventet, og det som finnes

| Leveranse | Ventet | Faktisk | Bevis |
|---|---|---|---|
| 130 uløste formål | Fil med alle | 130 formål i 13 temaer: 95 har byggesteiner, 22 trenger en kobling, 13 må undersøkes | `bibliotek/OVERSIKT.md` |
| Flaten på nett, fylt og åpen | `images/haven-fylt-*-v2.png` | Høyst én piksel forskjell i kanter | `images/README.md` |
| Bli med | `images/haven-bli-med-*-v2.png` | To nye linjer i det som sendes: «Fra: deg, med navnet ditt» og «Tillegg: det du eventuelt skriver over» | `images/haven-bli-med-*-v4.png` |
| Ingen treff | `images/haven-ingen-treff-*-v2.png` | Samme to linjer | `images/haven-ingen-treff-*-v4.png` |
| Feil | `images/haven-feil-*-v2.png` | Samme to linjer ved sending. Litt annen avstand ved lasting | `images/haven-feil-*-v4.png` |
| Kvittering på eget forslag | Ikke på de godkjente bildene | Ny tilstand | `images/haven-forslag-sendt-*-v3.png` |
| Flaten i appen | Samme flate | Virker med prøvecelle på Mac. Små forskjeller i farger og bredder | `app-proeve/runde-2/` |
| Butlers svar | Skisse: «Formålet heter …» | «Det nærmeste formålet heter …», med knapp som åpner formålet | `TESTRESULT.md#butler` |

## Avvik du bør kjenne til

1. Butler tilbyr et formål i 10 av 85 relevante testmeldinger. 9 er riktige. Ellers beholder Butler svaret sitt fra før.
2. I appen starter søket først med Enter.
3. Flaten lover ingen svarfrist. Meldingene kommer til innboksen din.

## claims
Alle tekster er lest mot reglene i `haven-claim-review`. Sju begrunnelser ble dempet.

## Gjenstår før dette er helt ferdig
- Den ekte cellen i appen mot staging, særlig å skrive og trykke straks.
- At rettelsene i #676 virker på staging, og at et bidrag kommer fram der. Første prøve på staging fant fire feil, se TESTRESULT.md, «staging».
- Prøvegruppe: fem lesere, tid til første relevante formål og om folk får svar.
- Ett formål som blir til en egen oppgave.
