# Dataflyt

```mermaid
flowchart LR
  D[Deltaker] -->|lagrer interesser i Butler| H[Møteplass-cellen]
  H -->|egne interesser| M[ArendalsukaMatching]
  A[Programcellen] -->|program den som spør kan lese| M
  M -->|felter med vekt| I[InterestFieldMatcher i CellBase]
  I -->|poeng og treffsted| M
  M -->|forslag, grunn, melding| F[Arendalsuka Matches]
  M -->|forslag, melding| P[Programmet, «For deg»]
```

| Fra | Til | Hva | Forlater serveren? |
|---|---|---|---|
| Deltaker | Møteplass-cellen | Interesser deltakeren selv bekrefter | Nei |
| Møteplass-cellen | ArendalsukaMatching | Deltakerens egne interesser | Nei |
| Programcellen | ArendalsukaMatching | Publisert program | Nei |
| ArendalsukaMatching | InterestFieldMatcher | Interesser og møtetekst, i minnet | Nei |
| ArendalsukaMatching | Flatene | Høyst 12 forslag med grunn, eller en melding | Bare til deltakerens egen økt |

Programmet mellomlagres oppdelt i ord, høyst tre utgaver. Interesser mellomlagres ikke der. Ingen språkmodell er med. Personforslag går ikke gjennom denne veien, og krever samtykke som før.
