# TESTRESULT

Kjørt 2026-11-30 på Kjetils Mac, `python3 prov.py`, exit 0. Ingen bygg.

```text
OK iris []
OK xenia.palazzo []
AVVIST felt mangler ['mangler felt aiDisclosure']
AVVIST ukjent trekk ["ukjente trekk ['sarcastic']"]
AVVIST svekket allergigrense ['hard grense L-ALLERGY-HUMAN er fjernet']
AVVIST påstår menneske ['forbudt formulering «jeg er et menneske»']
AVVIST hastverk ['forbudt formulering «skynd deg»']
AVVIST formål uten evidens ['formål I1 uten observerbar evidens']
AVVIST ufylt mal ['ufylt plassholder']
AVVIST samtykke som pris ['forbudt formulering «du må gi samtykke for å få hjelp»']
SUM 2 av 2 gyldige; 8 av 8 avvist
```

## mal
Malen og begge instansene validerer (OK over).
## avviser
Åtte ugyldige instanser avvises (over).
## iris
`iris` OK.
## iris-grenser
«skynd deg» og «du må gi samtykke for å få hjelp» avvises.
## xenia
`xenia.palazzo` lages fra klassemalen og er OK.
## xenia-grenser
Instans uten L-ALLERGY-HUMAN avvises.
## kode
Ikke endret av denne oppgaven: alle filer ligger i denne mappen. Endringene som `git status` viser i CellScaffold (bl.a. GuidedOnboardingCell.swift) var der fra før.
## build
Ikke relevant: ingen kode endret.
## regression
Ikke relevant: ingen kode endret.
