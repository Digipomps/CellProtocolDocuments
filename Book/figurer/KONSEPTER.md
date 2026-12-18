# De viktigste begrepene for å forstå HAVEN og CellProtocol

Valgt av Claude 2026-12-18 etter gjennomlesing av Book 01–09, 12, 23, 37 og 40 (HAVEN forklart). Rekkefølgen er den en student bør lære dem i. Figurene er laget fra teksten i kapitlene og sier ikke mer enn kapitlene; der Book sier «mål» eller «ikke implementert», står det slik.

| # | Begrep | Hvorfor det er viktig | Figur | Status før i dag |
|---|---|---|---|---|
| 1 | Hva HAVEN er: formål, minst mulig data, kvittering, kan trekkes tilbake | rammen for alt annet (Book 40 HF-01-01) | haven-control-loop (Website) | fantes |
| 2 | Cellen og de fire grensesnittene (Emit, Absorb, Meddle, Explore) | byggesteinen | celle-grensesnitt.svg | **manglet** |
| 3 | Entitet og identitet per domene, ingen felles ID | personvern ved konstruksjon | identitet-domener.svg | **manglet** |
| 4 | Avtale → kontrakt, ConnectState, rettigheter som rwxs | hvordan tilgang gis | avtale-kontrakt.svg | **manglet** |
| 5 | Resolveren: bare bevist eier, kontrakt eller smal regel | hvorfor kapsel/visning ikke er tilgang | resolver-portvakt.svg | **manglet** |
| 6 | Flow og konvolutten | hendelser i stedet for polling | flow-hendelser.svg | **manglet** |
| 7 | Scaffold og bro (cell://vert/Navn) | samme regler lokalt og over nett | bro-transport.svg | **manglet** |
| 8 | Skeleton / CellConfiguration | én beskrivelse, nett og app | skeleton-flater.svg | **manglet** |
| 9 | Formål, mål, interesser (Book 09, 23) | hensikt som kan måles, aldri tillatelse alene | formaal-maal.svg (+ Book 23-treet i rommet) | **manglet** |
| 10 | EntityData og EntityAnchorCell | dine egne data | entitydata.svg | **manglet** |
| 11 | Tillit i sammenheng, ingen poengsum | omdømme uten profilering | contextual-trust (Website) | fantes |
| 12 | Verdistrømmen | forskningsretning, ikke ferdig mekanisme | value-flow (Website) | fantes |

Ikke tatt med som figur ennå, men verdt det senere: avspilling/replay (Book 05, mest betinget i dag), GroupProtocol og gruppeeierskap (delvis bygget), formålssammensetning (Book 36), signalmatching i Butler (Book 39).

Kilde for figurene: `lag_figurer.py` i denne mappen (endre der og kjør på nytt).
