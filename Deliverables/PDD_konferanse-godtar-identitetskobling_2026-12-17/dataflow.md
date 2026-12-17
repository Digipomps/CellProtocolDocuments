# Dataflyt — skive 1 (arrangørbeslutning)

```
Arrangørklient ──(forespørsel + signert engangsutfordring)──▶ konferansecelle i CellScaffold / ConferenceScaffold
   konferansecelle ──evaluate(requester, ownerIdentity, stableOrganizerIdentity, conferenceID, keyProof)──▶ CellBase ConferenceOrganizerAccessVerifier
   CellBase ──les lagret nøkkel──▶ konferansens egen konfigurasjon (eier, stabil arrangør)
   CellBase ──slå opp og registrer brukt engangsverdi──▶ vertens engangslager (per konferanse, ryddes ved oppslag)
   CellBase ──OrganizerAccessDecision (granted | denied + kode)──▶ konferansecelle
```

| Kant | Fra | Til | Hva | Kontrakt |
|---|---|---|---|---|
| 1 | Arrangørklient | Konferansecelle | Handling + signatur over utfordring (konferanse, handling, mottaker, engangsverdi) | contract/organizer-access-decision_v1.json `inputs.keyProof` |
| 2 | Konferansecelle (5 kallsteder i CellScaffold, tilsvarende i ConferenceScaffold) | CellBase | evaluate | `decisions` |
| 3 | CellBase | Konferansens konfigurasjon | Lagret eier- og arrangørnøkkel | `inputs.ownerIdentity`, `inputs.stableOrganizerIdentity` |
| 4 | CellBase | Engangslager | Avvis gjenbruk | `rules[3]` |
| 5 | CellBase | Konferansecelle | Beslutning med egen kode | `decisions[].code` |

Kanter som med vilje ikke finnes i skive 1:
- CellBase leser ikke `identity.proofs.conference.organizer.sameEntity` eller `…roles…organizer.admin` som grunnlag for tilgang (grenen er stengt).
- Ingen kant til delegering eller rolleavtaler. Den kommer i skive 2.
- Ingen tidtaker eller gjentatt sjekk.
