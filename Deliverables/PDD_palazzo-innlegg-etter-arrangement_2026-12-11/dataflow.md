# Dataflyt — innlegg etter arrangement, skive 1

```
Vert (Samtaler, arrangementskanal)
   │ åpner «Innlegg etter arrangementet»
   ▼
EventRecapCell  (én per arrangement, eier: verten)
   ▲  recap.served.add.food|drink, recap.served.remove
   ▲  recap.summary.set
   ▲  recap.mention.add|ask|remove
   ▲  recap.publish | recap.edit | recap.withdraw
   │
   ├── Flow recap.changed ──► vertflaten, gjesteflaten, omtaleflaten (abonnenter)
   ├── projeksjon published → eventPinnedRows i arrangementsblokken (Samtaler) for deltakere
   ▲
   │  recap.mention.yes | no | change
Nevnt person (deltaker i arrangementet)
```

| Kant | Fra | Til | Endepunkt/hendelse |
|---|---|---|---|
| K1 | vertflate | EventRecapCell | set `recap.served.add.food`, `recap.served.add.drink`, `recap.served.remove` |
| K2 | vertflate | EventRecapCell | set `recap.summary.set` |
| K3 | vertflate | EventRecapCell | set `recap.mention.add`, `recap.mention.ask`, `recap.mention.remove` |
| K4 | vertflate | EventRecapCell | set `recap.publish`, `recap.edit`, `recap.withdraw` |
| K5 | nevnt person | EventRecapCell | set `recap.mention.yes`, `recap.mention.no`, `recap.mention.change` |
| K6 | EventRecapCell | abonnenter | Flow `recap.changed` |
| K7 | EventRecapCell | Samtaler (arrangementsblokk) | projeksjon `eventPinnedRows` (bare når publisert, bare til deltakere) |
| K8 | alle flater | EventRecapCell | get `recap.state` (rollefiltrert: vert, deltaker, nevnt) |
