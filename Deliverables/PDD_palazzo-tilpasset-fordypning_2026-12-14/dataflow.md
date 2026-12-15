# Dataflyt

```
Gjest (nettleser, /visitt)
  │ POST /visitt/handling {generation, action, value}
  ▼
PalazzoWebVisit (PZ, rute) ──► Gjestecellen (PZ, eid av gjesten)
                                   │ set entity.settings.*            (AP1)
                                   ▼
                               PalazzoEntityCell (PZ, eid av gjesten)
                                   │ innstillingspost (signert) → signalgraf
                                   │ get entity.settings.state  ◄────────── Gjestecellen (AP2, AP3)
                                   │ insight.* (uendret, bare med samtykke) ──► Huset (HD-0606)
                                   ▼
Gjestecellen ── get library.<korpus>.excerpts {emne, artikkel} ──► CommonsLibrarianCell (CS, korpus «palazzo-sicilia») (AP5, AP6)
             ◄── [{utdrag, kreditering, lisens, kilde-id}] | []
```

| Kant | Fra → til | Endepunkt | Kontrakt |
|---|---|---|---|
| E1 | Gjest → PalazzoWebVisit | `POST /visitt/handling` | eksisterende |
| E2 | Gjestecellen → PalazzoEntityCell | `set entity.settings.interest.add/remove/toAvoid`, `entity.settings.avoid.remove`, `entity.settings.level.<nivå>` | `contract/innstillinger_contract_v1.json` |
| E3 | Gjestecellen → PalazzoEntityCell | `get entity.settings.state` (bare eier) | `contract/innstillinger_contract_v1.json` |
| E4 | Huset → PalazzoEntityCell | `get insight.interests` (uendret, bare med Agreement) | eksisterende |
| E5 | Gjestecellen → CommonsLibrarianCell | `get library.palazzo-sicilia.excerpts` (offentlig, lesing) | `contract/innstillinger_contract_v1.json` §library (endelig form etter AP0) |

Ingen polling: E2 svarer med ny flate i samme kall; E5 kalles når en artikkel åpnes.
