# Medlemsbevis i en gruppe: et eksempel på unik representasjon

Et eksempel for masterstudenter på tema A (unik representasjon): hvordan en gruppe i HAVEN kan gi medlemmer et signert bevis, og hvordan den kan hindre at samme fødselsnummer blir medlem to ganger. Løsningen virker ganske godt i Norge, men ikke 100 %, og andre steder i verden finnes ikke et slikt nummer å bygge på. Nettopp derfor er den et godt eksempel å kritisere.

*Skrevet 30.11.2026, oppdatert 3.12.2026. Medlemsbevis, moderator og pseudonym er slått sammen i CellProtocol, PyCellProtocol og GoCellProtocol (2.12.2026). eID-delen i CellScaffold ligger på grenen `claude/medlemsbevis-gruppe-eid` og er ikke slått sammen. Ingenting av dette kjører på staging ennå. Spesifikasjonen ligger i CellProtocolDocuments, `Deliverables/PDD_medlemsbevis-gruppe_2026-11-24/`.*

## Kort fortalt

- En gruppe (en organisasjon i HAVEN) har eiere og kan ha **moderatorer**.
- Et **medlemsbevis** er et vanlig rollebevis (Verifiable Credential) med rollen `member` og feltet `admittedVia`, som sier hvordan medlemmet ble godtatt: `moderator` eller `national-id:NO`.
- En moderator kan godta og trekke tilbake medlemskap, men kan ikke gi andre roller. Eierne kan gjøre det samme.
- Med eID beviser medlemmet et norsk fødselsnummer eller d-nummer. Gruppa lagrer ikke nummeret. Den lagrer et **pseudonym**: HMAC-SHA256 av nummeret under en nøkkel bare gruppa har.
- Samme nummer gir samme pseudonym i samme gruppe. Gruppa kan derfor nekte et nytt medlemskap for et nummer som allerede er medlem, eller flytte medlemskapet til en ny identitet etter et nytt eID-bevis.
- Pseudonymet står aldri i medlemsbeviset, og det slettes når medlemmet melder seg ut.
- En celle kan kreve medlemskap gjennom et vilkår i en avtale (Agreement): «rollen er `member`», eller strengere, «`admittedVia` er `national-id:NO`». Det samme vilkåret gir samme svar i Swift, Python og Go.

## Hvor ser du koden?

| Hva | Hvor |
|---|---|
| Pseudonym og medlemsregister | CellProtocol `Sources/CellBase/Organization/GroupMembership.swift` |
| Medlemsbevis og `admittedVia` | CellProtocol `Sources/CellBase/Organization/OrganizationRoles.swift` |
| Moderator og regelen «medlemskap» | CellProtocol `Sources/CellBase/Organization/OwnershipAgreement.swift` |
| Hvelvet som signerer, og nekter selvopptak | CellProtocol `Sources/CellBase/Organization/OrganizationVault.swift` |
| eID-lenken som regner gruppepseudonymet | CellScaffold `Sources/ScaffoldKit/EID/EIDAuthenticationProvider.swift` |
| Felles testtilfeller for alle språk | CellProtocol `fixtures/interop/v1/org.membership.*` |
| Python og Go | `src/cellprotocol/interop/organization.py`, `interop/organization.go` og `interop/group_membership.go` |

Pseudonymet er spesifisert byte for byte, så du kan regne det ut selv. Hvert felt er en 4-byte lengde (big-endian) fulgt av UTF-8-bytene, i denne rekkefølgen: domenet `haven.group-national-id-pseudonym.v1`, gruppas anker-id, landkoden `NO` og nummeret uten mellomrom. Testvektorene i `org.membership.pseudonym-vectors.json` bruker syntetiske numre.

```python
import hmac, hashlib
def pseudonym(key: bytes, group: str, number: str) -> str:
    fields = ["haven.group-national-id-pseudonym.v1", group, "NO", number.replace(" ", "")]
    msg = b"".join(len(f.encode()).to_bytes(4, "big") + f.encode() for f in fields)
    return hmac.new(key, msg, hashlib.sha256).hexdigest()
```

## Hvor løsningen svikter

Dette er stoffet for oppgaven. Hvert punkt er et sted der «ett nummer» og «én person» ikke er det samme.

1. **Dobbelt statsborgerskap.** En person kan ha identifikatorer i flere land. Gruppa godtar bare norske numre, men en annen gruppe som godtok flere land, ville se to ulike numre for samme person.
2. **D-nummer og fødselsnummer.** Et d-nummer er en egen identifikator. Får personen senere et fødselsnummer, er det et nytt nummer og dermed et nytt pseudonym.
3. **Endret juridisk kjønn.** I dagens nummer viser individnummeret kjønn. Store norske leksikon gjengir folkeregisterloven slik at fødselsnummeret endres når juridisk kjønn endres. Det nye nummeret gir et nytt pseudonym.
4. **Ny nummerstruktur fra 2032.** Skatteetaten tildeler kjønnsnøytrale numre fra 1. januar 2032. De har fortsatt elleve siffer, og eksisterende numre beholdes. Pseudonymet påvirkes ikke, men punkt 3 blir sjeldnere for nye numre.
5. **Nøkkelen er hele beskyttelsen.** Det finnes bare noen titalls millioner gyldige numre. Den som har gruppas nøkkel (i praksis den som driver noden), kan prøve alle og finne nummeret bak et pseudonym. En vanlig hash uten nøkkel ville ikke beskyttet noe.
6. **Moderatorveien har ingen slik kontroll.** Samme person kan bli godtatt av en moderator to ganger under to identiteter. I en avstemning teller hvert medlemskap én stemme, så den personen kan få to stemmer.
7. **Juss.** Personopplysningsloven § 12 sier at fødselsnummer bare kan behandles når det er saklig behov for sikker identifisering og metoden er nødvendig. Har en studentgruppe et slikt behov? Det er ikke gjort noen personvernkonsekvensvurdering (DPIA).
8. **Ikke anonymt.** Medlemsbeviset er knyttet til medlemmets identitet. Den som ser beviset, ser hvem som er medlem. Anonyme medlemsbevis og engangsmerker (nullifiers) finnes ikke i HAVEN (se HF-09-06 i `Book/40_HAVEN_Forklart/09_unik_representasjon.md`).

## Spørsmål å jobbe med

- Hvordan ville du gjort punkt 1–3 uten å lagre mer om personen?
- Kan et anonymt medlemsbevis (for eksempel med et engangsmerke per avstemning) bygges oppå dette, slik at gruppa vet at du er medlem uten å vite hvem du er?
- Hva skal skje når to identiteter med samme nummer begge mener de er den rette? Løsningen i dag flytter medlemskapet til den som sist beviste nummeret, og sier fra til moderator.
- Hvordan ser dette ut i et land uten et felles personnummer?

## Kilder

- Skatteetaten, «Nye fødselsnummer og d-nummer fra 2032»: https://www.skatteetaten.no/deling/opplysninger/folkeregisteropplysninger/pid/
- Skatteetaten, «D-nummer»: https://www.skatteetaten.no/person/folkeregister/identitetsnummer-og-elektronisk-id/d-nummer/
- Store norske leksikon, «juridisk kjønn»: https://snl.no/juridisk_kj%C3%B8nn (sekundærkilde)
- Personopplysningsloven § 12, Lovvedtak 54 (2017–2018): https://stortinget.no/no/Saker-og-publikasjoner/Vedtak/Beslutninger/Lovvedtak/2017-2018/vedtak-201718-054/
- HAVEN forklart, kapittel 09, HF-09-05 til HF-09-07.
