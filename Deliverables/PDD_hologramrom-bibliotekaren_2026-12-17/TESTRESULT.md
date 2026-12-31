# TESTRESULT — skive 1

Kjørt 2026-12-17 av Claude med `rom/test/funksjon.cjs` (Playwright, Chrome) og `rom/test/sjekk_data.py`.

- Lokal kjøring: bygg sha256 4392bf2344835750 (romslag=med), 17 av 17 grønne; ingen-polling-telling 600 s uten romslag (bygg 99269b4f) og 60 s med romslag: 0 forespørsler.
- Nett: https://librarian.haven.nexus/Hologramrom/ etter utlegging 20:30Z, 17 av 17 grønne (60 s telling). Dør hus → rom → hus prøvd på nett.
- Data: `sjekk_data.py` OK 0 feil (skjema, fasit per rolle, forbudte verdier, UUID). Feilinnsetting fanget tidligere (4 feil).

## Nett (resultat.json)

- GRØNN `test.gui.load-time`: `{"ms": 1618, "grense": 8000, "merknad": "lokal tjener; måles på nett etter utlegging"}`
- GRØNN `ingen sidefeil`: `[]`
- GRØNN `test.utforske.merkelapper`: `{"før": true, "etterKnapp": false, "etterL": true, "etterLast": false}`
- GRØNN `test.utforske.pek + test.celleflate.felter`: `{"conversation": {"traff": "conversation", "åpen": true, "tittel": "ConversationCell", "mangler": []}, "commons-librarian": {"traff": "document", "åpen": true, "tittel": "DocumentCell", "mangler": []}, "job-queue": {"tra`
- GRØNN `test.utforske.snu`: `{"før": "0.39", "etter": "-1.66"}`
- GRØNN `test.utforske.tema`: `{"tema": "Korrespondanse", "med": 4, "maksAvstand": 0.7508295480935745, "dempet": true}`
- GRØNN `test.hologram.vekst-animasjon`: `{"tilHel": 0.75, "maksAvvik": 0.206, "tilBorte": 0.6, "uten": 0, "lav": 1, "høy": 5, "lys": [0.868, 1.744, 2.592]}`
- GRØNN `test.hologram.pakker-folger-data`: `{"uten": 0, "lav": 1, "høy": 5}`
- GRØNN `test.hologram.glod-niva`: `{"lys": [0.868, 1.744, 2.592]}`
- GRØNN `test.hologram.koblingstyper`: `{"absorb": "6fe8ff/0/0/0.022", "attach": "ffc27a/1/0/0.016", "ownsCell": "f3efe6/0/1/0.008"}`
- GRØNN `test.hologram.tilstand-skilles (teknisk del)`: `["persistert/c9b6ff/TorusGeometry", "instansiert/7ff3ff/SphereGeometry"]`
- GRØNN `test.celleflate.roller (nett + skjerm; Bibliotekarens svar prøves i skive 2)`: `{"gjest": {"lekk": [], "riktigeCeller": true, "celler": 7}, "uvedkommende": {"lekk": [], "riktigeCeller": true, "celler": 7}, "tilbakekalt": {"lekk": [], "riktigeCeller": true, "celler": 7}, "student-uten-samtykke": {"le`
- GRØNN `test.hologram.robot-samtykke`: `{"utenSamtykkeLekk": [], "medSamtykkeVises": true}`
- GRØNN `test.kontrollpanel.bytt`: `{"bok": {"modus": "bok", "holo": false}, "fig": "figur"}`
- GRØNN `test.gui.butler-access (antall innganger)`: `{"innganger": ["Min Butler · spør Kallimachos"], "panel": "ready"}`
- GRØNN `test.hologram.ingen-uuid (svar etter rollebytte)`: `[]`
- GRØNN `test.data.ingen-polling`: `{"sekunder": 60, "forespørsler": 0}`

## Ikke prøvd ennå
- test.samtale.svar-med-kilde: flyttet til skive 2 (planbytte AP9 i STATUS.md).
- Butler-panelet åpnet innlogget fra librarian.haven.nexus: komponenten lastes (panel=ready), men å åpne panelet krever opprinnelsen i HAVEN_BUTLER_PANEL_ORIGINS (Deploy).
- test.hologram.tilstand-skilles med menneske (den tekniske delen er grønn), AP11 rotprøve med testparet, glød/pakker vurdert av menneske på film.
