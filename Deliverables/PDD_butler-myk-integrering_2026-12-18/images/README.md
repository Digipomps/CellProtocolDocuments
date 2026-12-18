# Bilder til G1-GUI — Butler på andres nettsider

Laget 2026-12-18 som HTML-skisse rendret med Playwright (Chrome, 1600×900 skala 2; mobil: iPhone 15).
Panelet bruker den ekte stilen `Public/css/butler-widget.css` fra CellScaffold origin/main adfa4a4e7 (kopi i `kilde/`).
Bakgrunnen er et skjermbilde av hologramrommet slik det er på librarian.haven.nexus i dag. Skript: `kilde/mock.html`, `kilde/render.cjs`.

- `panel-utlogget-v1.png`: panelet på librarian.haven.nexus før innlogging, med «Logg inn med HAVEN».
- `samtykke-v1.png`: vinduet på haven.digipomps.org som spør om nettstedet skal få bruke Butler, med hva det får og hvor lenge.
- `panel-innlogget-v1.png`: panelet innlogget, med nedtelling og «koble fra».
- `panel-innlogget-mobil-v1.png`: samme på telefon. Panelet dekker skjermen som i dag (HD-0607); «− Minimer» går tilbake til rommet.
- `oversikt-v1.png`: Min Butler viser nettsteder med aktiv tilgang og «Trekk tilbake».

Ikke vist: innloggingen med passkey i vinduet (dagens innloggingsside, uendret), og feiltilstanden når vinduet blokkeres av nettleseren (panelet sier da «Tillat sprettoppvinduer for denne siden, eller åpne Min Butler i ny fane»).
Svaret i panel-innlogget er eksempeltekst, ikke et svar fra Butler.
