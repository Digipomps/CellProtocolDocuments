# Bilder til G1-GUI (2026-12-15)

Ekte side og ekte web-renderer på staging (CellScaffold a0ae627d), logget inn som syntetisk testbruker.
Svaret fra serveren er endret i nettleseren før siden tegnet det (`kilde/bilde.js`, `kilde/bilde2.js`).
Ingenting er lagret på staging. Innloggingsskriptet ligger ikke her, fordi det leser testpassord fra en lokal fil.

| Bilde | Viser |
|---|---|
| matches-ingen-treff-v1.png, -mobil | «Arendalsuka Matches» når ingen møter passer |
| program-fordeg-ingen-treff-v1.png | Filteret «For deg» når ingen møter passer. I dag vises 24 vanlige møter fra mandag |
| matches-med-forslag-v1.png | Ny grunn under hvert møte. Fem ekte møter for «KI», regnet ut av prøveskriptet, ikke av Swift-koden |

Meldinger i koden (`ArendalsukaSessionMatchStatus`): ingen lagrede interesser, ingen treff, ikke ferdig regnet, programmet utilgjengelig.
Teksten uten lagrede interesser er ikke tegnet for seg. Den står på samme sted.
