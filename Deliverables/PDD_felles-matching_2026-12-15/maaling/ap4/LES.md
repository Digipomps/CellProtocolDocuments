# AP4: måling med 40 nye profiler

Låst 2026-12-15, før noen i prosjektet leste profilene:
- Vektene: tema 0,6, tittel 0,6, stikkord 0,4, beskrivelse 0,3. CellProtocol 91c609e, CellScaffold a985793. Koden er ikke bygget ennå. Endres ordregelen eller vektene etter dette, trengs nye profiler.
- `profiler.json`: skrevet av en modell som ikke fikk vite hvordan tjenesten virker. Den fikk beskjed om ikke å lese filer. sha256 9ca14eddae961cc929b6a07fb3da7e4f219038e5d5c94a2f75cdf0c4385317f4
- `rammen.py`: dagens regel og enkel tekststatistikk. Dagens regel gir samme 12 forslag som staging for «KI».
- Programmet: 2 218 møter lest fra staging. sha256 6c82c39b1c16a0918e68cd772555f11d3821b216f5bf9c3ce6b347a5c19dcf20. Fila ligger i HAVEN-Deploy/_handoff/HD-0695/ap4/program.json.

Avvik fra planen: beskrivelsene er kuttet til 120 tegn. Cellen får opptil 720. Den lengre utgaven ga feil 500 på staging for en vanlig deltaker (katalogen `participantProgramCatalog`).

`swift/` legges inn i byggetreet av køskriptet og hører ikke til produktet.
