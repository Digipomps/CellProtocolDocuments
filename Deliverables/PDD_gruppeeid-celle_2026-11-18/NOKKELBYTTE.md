# Nøkkelbytte for en gruppeeid celle — hva som må til (AP10, første steg)

Lesenotat 26.11.2026. Ingen kode er endret. Ikke godkjent, og gir ikke lov til å endre `GeneralCell`.
Linjenumre er fra CellProtocol `origin/main` `80f87ce`, lest av Claude i dag (fem steder, ikke hele filen).

## Hva som er fast i dag

- Eieren er én `Identity`, satt når cellen opprettes eller dekodes (`Sources/CellBase/Cells/GeneralCell/GeneralCell.swift:417`).
- «Samme eier» betyr samme UUID **og** samme fingeravtrykk for signeringsnøkkelen (`identitiesReferenceSame`, `:2612-2621`).
- Samme UUID med en annen nøkkel avvises, med grunnen `identity_public_key_mismatch`, med mindre en lenke er bevist (`rejectForeignOwnerKeyBeforeReadiness`, `:2139`).
- Hver avtale kontrolleres mot eierens nøkkel når den tas imot og ved hvert kall (`expectedIssuer: owner`, `:1581` og `:2482`). Det samme gjelder tilbaketrekking (`:1634`).
- Lagringsnøkkelen avledes av eierens UUID, ikke av nøkkelen (`Sources/CellBase/PersistingCells/CellPersistenceCrypto.swift`, feltet `ownerIdentityUUID`). Innholdet kan altså fortsatt åpnes etter et nøkkelbytte hvis UUID-en står.

## Hva som skjer hvis gruppen bytter nøkkel i dag

Gjenoppretting er besluttet som «ny nøkkel og ny policy». Cellen har da fortsatt den gamle nøkkelen som eier:

- hvelvets nye signaturer avvises, så ingen nye givere slipper inn og ingen kan tas ut;
- avtalene som alt er utstedt virker til de løper ut, og kan ikke fornyes;
- cellen går tapt uten at noe sier fra.

## Det finnes en plan for nøkkelbytte — for personer

`../PDD_identitet-og-entitet-retting_2026-11-09/PLAN.md`, fase 8, pakke 8.1: den gamle nøkkelen signerer en rotasjonserklæring, den nye
kontrasignerer, scaffoldet kvitterer, og «hver celle verifiserer kjeden før det nye fingeravtrykket godtas». Kjetils beslutning D4: bare med kjede.
Det er ikke bygget (ingen rotasjonskode på main), og G2 for den planen har ventet siden 9.11.

## Forslag (ikke besluttet)

Én mekanisme i cellen, to slags bevis for at byttet er lovlig:

| Eier | Bevis |
|---|---|
| en person | rotasjonserklæring signert av den gamle nøkkelen (pakke 8.1) |
| en gruppe | policykjeden: ny policyversjon med ny nøkkel, godkjent etter forrige versjons endringsregel (kjeden finnes i koden fra #91). Den gamle nøkkelen kan være tapt og kan derfor ikke kreves. |

Endringen i `GeneralCell` er den samme i begge tilfeller: eierens nøkkel kan oppdateres når en gyldig kjede legges frem, og UUID-en står. Etter byttet må hvelvet utstede nye avtaler til giverne.

Derfor bør AP10 ikke bygges for seg. Bygges den før 8.1, får kjernen to veier for samme ting.

## Det jeg ikke vet

- Om en celle kan kontrollere policykjeden uten å kjenne hele kjeden. Den trenger i alle fall stiftelsesseglet som anker.
- Om scaffoldets kvittering i 8.1 har mening for en gruppe.
- Hva som skal gjelde for avtaler signert med den gamle nøkkelen: gyldige til de løper ut, eller ugyldige straks. Det er Kjetils valg når det blir aktuelt.

## Hva som trengs fra Kjetil

Ingenting nå. AP10 starter ikke før identitetsplanen har G2 og pakke 8.1 har en eier, eller Kjetil sier at gruppens nøkkelbytte skal gå foran.
Ja til endringen i `GeneralCell` ber jeg om først når det finnes et konkret endringsforslag å si ja til.
