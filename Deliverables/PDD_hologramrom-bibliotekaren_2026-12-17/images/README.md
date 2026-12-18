# Bilder til G1-GUI — Hologramrommet

Fem bilder, versjon 1, rendret 2026-12-17 på Kjetils Mac.

| Bilde | Viser | Formål |
|---|---|---|
| `ankomst-v1.png` | Fra portalen: plattformen, rekkverket og hologrammet | ankomst, plattform |
| `ornament-v1.png` | Gulvet og rekkverket nær | plattform |
| `hologram-v1.png` | Cellegrafen: klynger, celler, tråder, lyspakker, forklaring, tema | hologram, utforske |
| `celleflate-v1.png` | Én celle (ConversationCell) pekt ut, sett som student og som gjest | celleflate, bare-tilgang |
| `book23-v1.png` | Kontrollpanelet med Book 23 som formålstre | kontrollpanel |

## Hvordan de er laget

1. `kilde/ornament.py` tegner ornamentmasken (flettebånd og bladformer etter blyanttegningen) med numpy/Pillow.
2. `kilde/lag_data.py` lager `kilde/syntetisk-graf.json` og `kilde/book23-utvalg.json`.
3. `kilde/scene.py` bygger scenen i Blender 5.1.1 (hodeløs, Cycles, 80 samples, AgX) og skriver render og 2D-posisjoner for etikettene.
4. `kilde/overlegg.cjs` legger etiketter, forklaring og paneler oppå med Playwright/Chrome.

Arbeidsfiler: `/Volumes/HavenBygg2/hologramrom-20261217/`.

## RENDERINGSERKLÆRING

Dette er en 3D-scene, ikke en skjelettflate. Bildene er rendret i Blender og er et designforslag. Rommet skal bygges i three.js (som Rådssalen), og `skeleton/` brukes ikke for selve rommet. Det dagens skjelettformat ikke kan rendre:

- 3D-scener, kamera, glød, gjennomsiktighet og animasjon (lyspakker, kjernegløden) finnes ikke i Skeleton.
- Etiketter som følger punkter i 3D finnes ikke i Skeleton.
- Celleflaten (de to panelene) kan senere være cellens egen skjelettflate via Porthole; i bildet er den tegnet i HTML.

## Hva bildene ikke viser, og hva som vil endre seg

- **Alle tall og celleutvalget er syntetiske** (merket «SYNTETISKE DATA» i bildet). Celletypene finnes, men hvor de kjører og tallene er laget av `lag_data.py`.
- **Keypathene i celleflaten er ekte** for ConversationCell (CellProtocol `Sources/CellBase/Cells/Conversation/ConversationCell.swift`: `state`, `preview`, `messages.since`, `messages.send`, `read.mark`). Kontraktmalen og hvilke flater den brukes i er eksempler.
- **Book 23-bildet bruker ekte data:** rot, 11 formål på nivå 1 og opptil seks under hvert, av 911 noder i `Book/haven_purpose_knowledge_base_v0.json`.
- Identitetene er anonyme. «Losen» vises med navn fordi den syntetiske dataen sier at Losen har sagt ja; det har ikke skjedd ennå.
- Lyspakkene står stille i et bilde; i rommet beveger de seg.
- Ingen nedlastede 3D-modeller fra `/Volumes/Backup/3DPrint/Modeller` er brukt (lisensene er ikke lest).
- Butler-inngangen er nevnt i hjelpeteksten, men ikke tegnet.

## Opptaksvei ved G3

Rommet kjører i Chrome på en Mac; motstykket til hvert bilde tas med Playwright fra samme kameravinkel (kameraposisjonene står i `kilde/scene.py`, `cams`).

## Iterasjon 5 (G1-GUI spurt 2026-12-17)
Tatt med Playwright (Chrome, 1600×900, skala 2) av en lokal versjon av rommet (bygg 99da233f, ikke lagt ut), skript `rom/test/bilder5.cjs`.
- `forklaring-graf-v1.png`: tittel og kort forklaring øverst, «Mer» åpnet.
- `forklaring-celle-v1.png`: tittelen følger cellen du peker på.
- `flate-forhandsvisning-v1.png`: forhåndsvisning av flaten «Butler» fra celleflaten, med «Åpne i ny fane». Bildet er tatt uten pålogging; innlogget ser flaten annerledes ut. Flater uten kjent adresse (Samtaler, Studio, Palazzo /visitt) viser «Ingen forhåndsvisning ennå» og grunnen. Agentmeny finnes bare i Mac-appen.
- `forklaring-kollapset-v1.png`: etter fem visninger er bare tittelen igjen, med «Hva er dette?».
- `forklaring-kikkert-v1.png`: kikkerten har bare tittel og betjening, ingen tekst om slaget.
Butler i samme vindu er ikke avbildet: panelet kan ikke vises innlogget før opprinnelsen er godkjent på prod.
