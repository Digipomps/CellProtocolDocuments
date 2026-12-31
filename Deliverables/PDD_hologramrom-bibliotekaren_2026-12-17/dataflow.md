# Dataflyt — skive 1

```
data/syntetisk-graf.v2.json ─┐
data/hendelser.v1.json ──────┼─> rommet (three.js, nettleser) ─> hologram, celleflate, kontrollpanel
korpus (Book 23, figurer) ───┘
studentens spørsmål ─> Kallimachos via AIGateway (eksisterende vei) ─> svar med kilde ─> rommet
romslag.mjs (egen tråd) ─> rommet (lag på himmelen, kikkert)
```

| Fra | Til | Hva | Når | Personopplysninger |
|---|---|---|---|---|
| `data/*.json` (statisk) | rommet | graf og hendelser | én gang ved lasting | ingen (syntetisk) |
| korpusfiler (statisk) | kontrollpanel | Book 23-noder, figurer | ved valg | ingen |
| rommet | Kallimachos (AIGateway) | spørsmål + utpekt celle/formål | når studenten spør | studentens tekst; samme vilkår som huset i dag |
| romslag.mjs | rommet | objekter, blink | per bilde i rommets requestAnimationFrame | ingen |

Ingen gjentatte nettkall med fast takt. Skive 2 bytter `data/syntetisk-graf.v2.json` med administratorens uttrekk i samme skjema; skive 3 bytter hendelsesfila med Flow.
