# Rolle som node

Oppgavemappe: `PDD_informasjonssystemer-gruppeentitet_2026-11-17` · Skrevet 2026-12-03, revidert samme dag etter kritikk · Grunnlag for iterasjon 6 av FORMAALSSPEC.

**Status: G1 godkjent 2026-12-03 (Kjetil, svar på spm. 6–11 som anbefalt). Kode endres etter G2.**

Notatet foreslås å erstatte beslutning 4 i `GRUPPEENTITET-I-CELLBASE-DESIGN.md` (:581). Det er kandidat; Kjetil er enig i retningen 3.12. Beslutning 4 ga regel-id-ene nøytrale engelske navn. Forslaget nå er at id-ene ikke skal bety noe i det hele tatt.

Spørsmålene til Kjetil har samme nummer her og i FORMAALSSPEC §6 (nr. 6 til 11).

## Kjetils ord

Kjetil, 3.12.2026:

> "roles" - en rolle er en samling av tilganger og eventuelt kontekst i form av formål. De har en merkelapp som kan være hva som helst og det burde ikke ha noe å si om det er på engelst eller at annet språk. (Dvs. det bør lokaliseres) Dette er egentlig samme mømster som med PerspectiveNode de er definert av sine relasjoner men gjenkjennbare ved sine merkelapper. Endre policy eller eiere og Ta opp medlemmer er et spørsmål om tilganger. (Å finne hvor man kan få tilganger eller sette dem kan gjøres enklere via riktig kontekst).

Han sa deretter «Ja, jeg er veldig enig i det» (15:11Z) til forslaget i tråden 14:59Z. Det forslaget sa blant annet:
- «Rollene (student, researcher, supervisor, owner, moderator) har bare en id og en merkelapp.»
- «Merkelappen er bare til gjenkjenning og lokaliseres. Id-en bærer ingen mening.»
- «Regelen bør ha en id uten mening, og teksten kommer fra lokaliseringen.»
- Tilgangene blir i hver celles Agreement-vilkår. Tilgang til en celle avgjøres bare av Agreement-vilkår, likt i Swift, Python og Go.
- En rolle bare viser tilgangene sine. Relasjonene leses fra cellene og Agreementene som godtar den.
- Å finne hvor man får eller gir en tilgang er et oppslag fra konteksten (formålet).

Dette må på plass før første ekte genesis. Regler og roller går inn i policy-hashen.

Det som står i dette notatet ut over disse punktene, er vårt forslag. Der det går lenger enn Kjetils ord, står det et spørsmål til ham i j.

## Forkortelser

- **CB** = `/home/user/cpwt/group-entity/Sources/CellBase` (gren `claude/cellbase-group-entity`, 724302e).
- **ORG** = CB/Organization. **GE** = CB/Organization/GroupEntity.
- **PY** = `/home/user/pycellprotocol/src/cellprotocol` (e7492e3). **GO** = `/home/user/gocellprotocol` (5d02d2d).
- **CS** = CellScaffold group-host, `/home/user/cswt/group-host` (766a742c).
- **HC** = `/home/user/cpwt/group-entity/commons/schemas/haven.core/Sources/HavenCoreSchemas`.

## a. Tilgang er byggesteinen

En tilgang er en handling man kan gjøre. Det finnes to slags, og de avgjøres i to lag.

1. **Lag 1: tilgang til en celle.** Det er en `Grant` (keypath og permission) i en Agreement. Agreementen har vilkår (CB/Agreement/Agreement.swift:12-13). En celle har én Agreement-mal (CB/Cells/GeneralCell/GeneralCell.swift:418).
2. **Lag 2: tilgang til å handle for gruppa.** Det er en handlingsklasse, for eksempel `role.issue`, `policy.amend` eller `membership.admit` (ORG/OwnershipAgreement.swift:15-34). Hver handlingsklasse har et signeringskrav i policyen. Hvelvet sjekker kravet før det signerer.

Kjetils eksempler er tilganger av den andre typen. «Endre policy» er `policy.amend`. «Ta opp medlemmer» er `membership.admit`. «Endre eiere» er også `policy.amend` i dag.

Evaluatoren velger kandidatregler ut fra handlingsklassen (ORG/GovernancePolicyEvaluator.swift:80-82), og returnerer den første som er oppfylt (:92-99). Evaluatoren bruker ikke regelens navn til å avgjøre noe. Men policykjeden gjør det: en endring av policyen godtas bare hvis regelen som ble oppfylt har id lik `amendmentRuleID` (ORG/OrganizationGenesis.swift:265-267). Det er derfor ikke riktig å si at regel-id-en aldri avgjør noe. Se d.

## b. En rolle er en node

En rolle har tre deler.

- **Id uten mening.** Det er den Agreement-vilkåret og beviset bærer. `GroupRoleCondition.role` må være lik `credentialSubject.role` (GE/GroupRoleCondition.swift:57-58). Id-en vises aldri som navn.
- **Merkelapp per språk.** For eksempel `{"nb-NO": "Forsker", "en-US": "Researcher"}`. Merkelappen er bare for gjenkjenning. Den går aldri inn i et vilkår, i policy-hashen eller i en hash som signeres.
- **Relasjoner.** Rollen er definert av hva den henger sammen med:
  - hvilke tilganger den gir (lest fra Agreementer og signeringsregler, se c og d);
  - hvilke formål den brukes i;
  - hvilken gruppe som utsteder den.

I dag har en rolle én merkelapp som én streng: `GroupRole {id, label}` (GE/GroupDefinition.swift:19-27). Id-en er ofte et ord, for eksempel `student` eller `researcher`.

**Format på id-en (forslag, spm. 7).** I dag godtas all skrivbar Unicode opp til 64 tegn (GE/GroupDefinition.swift:63-68), og `GroupRoleCondition` trimmer før den sjekker (GE/GroupRoleCondition.swift:95). Det er en risiko for at Swift, Python og Go ikke gir byte-like id-er. Forslag: alle rolle-, regel- og mal-id-er er ASCII `[a-z0-9-]` med fast lengde, og alt annet avvises likt i tre språk. En fixture med en ikke-ASCII id skal avvises i alle tre.

## c. Tilgangen bor i cellen. Rollen viser den

Hver celle bestemmer selv hvem den slipper inn. Det står i cellens Agreement-vilkår. Rollen eier ingen tilgang.

- En celle godtar en rolle med `GroupRoleCondition` (GE/GroupRoleCondition.swift:50-67).
- Rollens tilganger er da `grants` i de Agreementene som har et `GroupRoleCondition` med samme gruppe og samme rolle-id.
- Rollen lagrer ikke denne lista. Lista leses når noen spør. Den er bare en visning.
- Endrer en celle vilkåret sitt, endres det rollen viser. Ingen annen kopi må oppdateres.

**Gruppecellen i dag.** Malen har ett vilkår, `target.admission.admitted == true` (GE/GroupEntityCell.swift:187-189), og gir alle implementerte nøkler (:193-194). Innslipp har to porter: `admittedDecision` krever både signert kontrakt og `isAdmitted` (:1151-1161). Svaret på `isAdmitted` kommer fra `isOwner`, som slår opp `ledger.policy.owners` (:1121, :1126-1136). I tillegg slår hver handling opp forslagsstilleren eller godkjenneren med `storedOwner` (GE/GroupEntityCell+Proposals.swift:257-263, :269, :793; GE/GroupEntityCell+Catalogue.swift:141). En moderator med tilgangen `membership.admit` slipper derfor ikke inn, og kan ikke foreslå eller godkjenne noe.

**Hvorfor det ikke er nok å utvide innslippet.** Svarer gruppecellen «ja» til alle som har en rolle en regel nevner, får en moderator alle nøklene malen gir: tilstand, logg, forslag, katalog. Å avgrense det per handling inne i cellen er ikke et Agreement-vilkår, og bryter prinsippet Kjetil sa ja til.

**Forslag (spm. 10, ikke avgjort).** Moderatorer får en egen celle for medlemskap, med egen Agreement-mal. Den gir bare nøklene for å foreslå, godkjenne og avvise `membership.admit` og `membership.revoke`. Vilkåret der er «har en rolle som en regel for `membership.*` nevner». Gruppecellens mal og innslipp er som før, bare for eiere. Lag 2 (signeringsregelen i hvelvet) avgjør fortsatt selve handlingen. I begge celler byttes `storedOwner` ut med «medlem av policyen med en rolle i en regel som dekker forslagets handlingsklasse».

Dette er vår utvidelse. Kjetil har sagt at «ta opp medlemmer» er en tilgang, og at tilgang avgjøres av Agreement-vilkår. Han har ikke sagt at moderatorer skal slippe inn noe sted.

## d. Kvorum henger på tilgangen, ikke på et regelnavn

I dag heter reglene `roles`, `governance` og `membership` (ORG/OwnershipAgreement.swift:85, :88, :93). Navnene går inn i policy-hashen (ORG/GovernancePolicy.swift:171-177). Koden gir dem mening flere steder:

- Flaten velger tekst ved å sammenligne med de tre id-ene (GE/GroupMessages.swift:195-202). Ukjent id vises rå (GE/GroupMessages.swift:376-378).
- Kvorum vises som «roller-kvorum» hvis id-en er `roles`, ellers som «styrings-kvorum» (GE/GroupEntityCell+State.swift:76). For medlemskapsregelen viser den derfor feil krav. Den ignorerer moderator-klausulen.
- Avtalelista på flaten slår opp regelen ved id (GE/GroupEntityCell+State.swift:188-189).
- Policykjeden krever at regelen som ble oppfylt har id lik `amendmentRuleID` (ORG/OrganizationGenesis.swift:265-267).
- Regel-id-er sjekkes ikke for unikhet. `rule(id:)` tar første treff (ORG/GovernancePolicy.swift:179-181).

Ny modell:

- Et signeringskrav er «handlingsklasse X krever N personer med rolle R». Det står allerede slik i `SigningRule.anyOf` og `actionClasses` (ORG/GovernancePolicy.swift:104-128).
- Regel-id-en blir en id uten mening. Den brukes bare til å peke på regelen, for eksempel i `amendmentRuleID`.
- Regel-id-er må være unike i en policy. Policyvalideringen avviser duplikater, likt i tre språk.
- En endring av policyen evalueres direkte mot regelen `amendmentRuleID` peker på, ikke mot den første regelen som dekker `policy.amend`. Ellers kan en gyldig endring avvises med `amendmentRuleNotUsed` når flere regler dekker `policy.amend`, fordi evaluatoren returnerer første treff (ORG/GovernancePolicyEvaluator.swift:92-99).
- En flate finner regelen fra handlingsklassen med samme filter som evaluatoren. `rule(for:)` finnes (GE/GroupEntityCell+State.swift:101-104). Den må returnere alle regler som dekker klassen, ikke bare den første.
- En flate sier kravet med tilgangens merkelapp og rollens merkelapp. For eksempel «Ta opp medlemmer: 1 moderator, eller så mange eiere som malen krever for å gi roller». I koden er eierkravet for medlemskap `rolesRequired`, som avhenger av malen (ORG/OwnershipAgreement.swift:125, :146-147).
- Eierskapsmalenes id-er (`roles-one-governance-all` og de andre, ORG/OwnershipAgreement.swift:110-116) følger samme regel. Mal-id-en går inn i policy-hashen som evidens (:194). Navnet kommer i dag fra koden `agreement.template.<id>` (GE/GroupMessages.swift:20-23).

## e. Oppslag fra kontekst

To spørsmål skal kunne besvares fra et formål.

1. **Hvor får jeg denne tilgangen?** Hvilke celler godtar rolle R fra gruppe G, med hvilke grants, i formål P.
2. **Hvem gir denne tilgangen?** Hvilke roller og hvor mange personer kreves for `role.issue` eller `membership.admit` i gruppa.

I dag finnes svaret bare for én celle om gangen. `advertise` gir cellens offentlige Agreement-mal (CB/Cells/GeneralCell/GeneralCell.swift:1890-1910), med vilkårene beholdt (CB/Agreement/Agreement.swift:158-169). `GroupRoleCondition` er dermed synlig der den brukes. Det finnes ingen indeks over hvilke celler som godtar en rolle. Grep etter `GroupRoleCondition(` i CB og CS gir ingen konstruksjon. Ingen celle bruker vilkåret ennå.

Forslag:

- **Et avledet oppslag.** Det bygges fra `advertise().contractTemplate` og fra formålene cellene allerede oppgir i konfigurasjonskatalogen (`purposeRefs`, CB/ConfigurationCatalog/ConfigurationCatalogContracts.swift:37-60). Det gir celle, grants og formål for en (gruppe, rolle).
- **Hva oppslaget ikke dekker.** Det ser bare celler som bruker `groupRole` og står i katalogen. Celler som slipper inn med `LookupCondition`, for eksempel gruppecellen selv (GE/GroupEntityCell.swift:187-189) og tekstanalyserommet (CS `Sources/App/Cells/TextAnalysis/TextAnalysisRoomCell.swift:171`), kan ikke knyttes til en rolle. `GroupRoleCondition` gir dessuten bare tilgang når noden har ført opp gruppa for `trustContextID` (GE/GroupRoleCondition.swift:213-238). Oppslaget viser derfor også om noden har ført opp gruppa.
- **«Hvem gir»** leses fra policyen (regler og roller), ikke fra cellene.
- **Oppslaget avgjør aldri.** Til slutt spør man målcellen selv. CellScaffold har et mønster med en prøvebeslutning: `remoteEventAccessRequirements` (CS `Sources/App/Cells/ConfigurationCatalog/ConfigurationCatalogCell.swift:150-161`, :473-492; samme linjer på origin/main). Det mønsteret ORer inn et frigivelsesflagg (`publiclyReleased || decision.allowed`, :486). Det skal ikke kopieres: oppslaget viser bare cellens egen beslutning.
- **En lesenøkkel på gruppecellen** for «hvem kan godkjenne handlingsklasse X». Den gir rolle og antall, ikke hvem personene er.
- **Ved avvisning** kan `GroupRoleCondition` peke på hvor man får rollen. I dag gir den bare generell veiledning. Den implementerer ikke `ConnectChallengeProvidingCondition` (CB/Agreement/Condition/Implementation/ProvedClaimCondition.swift:11 gjør det, GroupRoleCondition gjør det ikke).

Oppslaget går ikke inn i noen hash. Når det skal bygges, er spm. 9.

## f. Forhold til PerspectiveNode og lokalisering som finnes

**PerspectiveNode.** Kjetils egne ord 16.09, om interesse-noder (PerspectiveNode): «Lebelen er for gjenkjennelighet mens noden er definert av sine relasjoner til andre noder» (`/home/user/cpwt/group-entity/Docs/EntityData-Review-2026-09-11/GJENNOMGANG_KJETIL_2026-09-16.md:149`). Rollen følger samme mønster.

Rollen bør likevel ikke arve koden i `PerspectiveNode` slik den er:
- `reference` faller tilbake til `name` når `nodeIdentifier` mangler (CB/PurposeAndInterest/PerspectiveNode.swift:66-79). Da blir navnet identitet.
- `==` sammenligner på navn (CB/PurposeAndInterest/PerspectiveNode.swift:111-116).
- `name` er én streng uten språk (CB/PurposeAndInterest/PerspectiveNode.swift:42).
- Python og Go har ingen PerspectiveNode (grep i PY og GO: 0 treff).

Kjetil besluttet 22.09 at `nodeIdentifier` alltid skal være satt (`/home/user/cpwt/group-entity/Docs/EntityData-Review-2026-09-11/BESLUTNING-UUID-OG-GRUPPER-2026-09-22.md:114`). Det er ikke bygd i Swift (samme fil :5). Rollen følger beslutningen fra start.

**Lokalisering som finnes og kan gjenbrukes.**
- `Term` har `termId` uten mening og `labels: [String: String]` per språk (HC/RegistryTypes.swift:138, :200). `kind` kan allerede være `role` (HC/RegistryTypes.swift:149-156).
- Det finnes rolletermer med formål. `role.investor` har merkelapper på nb-NO og en-US og relasjonen `used_with` til `purpose.invest` (`/home/user/cpwt/group-entity/commons/taxonomies/haven.core/package.json:351-358`). Merk at term-id-en `role.investor` selv er et ord. Den samme regelen om id-er uten mening gjelder der (spm. 11).
- `LocalizationDefaults.resolveText` velger språk med reserve: ønsket språk, basisspråk, så `nb-NO`, `nb`, `en-US`, `en`, så første tilgjengelige, så reserveverdi (HC/LocalizationContracts.swift:8, :36-70). Obligatoriske språk er nb-NO og en-US (HC/LocalizationContracts.swift:7).
- To feil må rettes før den brukes: (1) Løkken som normaliserer nøklene går over en uordnet dictionary, og den første nøkkelen vinner når to nøkler normaliseres likt (HC/LocalizationContracts.swift:43-47). Utfallet er da ikke deterministisk. Nøklene må sorteres først. (2) Funksjonen finnes ikke i Python og Go (grep i PY og GO: 0 treff). Den må porteres.
- CellBase avhenger allerede av `HavenCoreSchemas` (`/home/user/cpwt/group-entity/Package.swift:77`).

**Gruppas meldingstabell** er én tabell per gruppe, ikke per språk (GE/GroupMessages.swift:329-372). Den ligger i definisjonsfila og er utelatt fra definisjons-hashen (GE/GroupDefinition.swift:681-704). Det er nodeoperatøren som styrer den, ikke eierne. Bare rollekatalogen er styrt av eierne (GE/GroupEntityCell+Catalogue.swift:11-16). Merkelapper som en godkjenner stoler på, skal derfor ikke komme fra meldingstabellen (se g og spm. 8).

## g. Hva som må endres

### Før første ekte genesis (går inn i hasher)

**CellBase (Swift)**
- `GroupRole.label: String` blir `labels: [språk: String]` (GE/GroupDefinition.swift:19-27). Wire-formatet til katalogen endres. Merkelapper må være unike per språk i en katalog; i dag sjekkes bare id-en (GE/GroupDefinition.swift:74-80).
- Rolle-id-er i katalogen blir id-er uten mening, i formatet fra b. Merkelappene Student, Forsker og Veileder blir merkelapper.
- Policyrollene `owner` og `moderator` (ORG/GovernancePolicy.swift:31, :38) blir id-er uten mening (retning besvart 3.12, se spm. 6).
- **Eier og medlem blir felt i policyen (spm. 6).** I dag finner koden eierne ved strengen `owner` (`policy.owners`, ORG/OwnershipAgreement.swift:200-202). Det brukes i innslipp (GE/GroupEntityCell.swift:1121), i flaten (GE/GroupEntityCell+State.swift:176, :965) og i sammendraget for policyendring (ORG/OrganizationGenesis.swift:194-197). Å utlede «eier» som «rollen amendment-regelen krever» er tvetydig: en regel kan ha flere klausuler og roller, for eksempel `*`-regelen i `soleProprietorship` (ORG/GovernancePolicy.swift:196-202) eller medlemskapsregelen med moderator-klausul (ORG/OwnershipAgreement.swift:143-149). En endring av amendment-regelen kunne da gjøre andre roller til «eiere» med fullt innslipp, uten at noen ser det. Forslag: policyen får et eksplisitt felt `ownerRoleID`, inne i hashen. `isOwner`, `storedOwner`, tilstand og sammendrag bruker det, likt i tre språk.
- **Medlemsrollen.** `memberRole = "member"` (ORG/OrganizationRoles.swift:39) er i dag det eneste som knytter innholdet i beviset til handlingsklassen. Hvelvet nekter `issueRole` for et medlemsbevis (ORG/OrganizationVault.swift:588-590), krever medlemsbevis i `admitMember` (:598-602), og krever ved gjenoppretting at `isMembership` stemmer med `membership.admit` (:420-425). `unsigned()` krever `role == member` nøyaktig når `admittedVia` er satt (ORG/OrganizationRoles.swift:78, :121-123). Å si «medlem er rollen som utstedes med `membership.admit`» er en sirkeldefinisjon. Uten et fast holdepunkt kunne et forslag som én moderator godkjenner under `membership.admit`, signere et bevis med hvilken som helst rolle-id. Det bryter `test.mod.scope-negative` i medlemsbevis-PDD-en (`/mnt/project-files/masterhaven26/pdd-medlemsbevis/FORMAALSSPEC.md:352`, formål `moderator-admits` :44, G1 godkjent 25.11 :389). Forslag: policyen får et eksplisitt felt `memberRoleID`, inne i hashen, som bare kan endres med `policy.amend`. Hvelvet krever `credential.role == policy.memberRoleID` for `membership.admit` og `!=` for `role.issue`, likt i tre språk.
- Regel-id-er og mal-id-er blir id-er uten mening (ORG/OwnershipAgreement.swift:85, :88, :93, :110-116). Regel-id-er må være unike (d). Policyendring evalueres mot regelen `amendmentRuleID` peker på (d).
- `soleProprietorship` bruker regel-id `signatur` (ORG/GovernancePolicy.swift:197, :202). Den følger samme regel.
- `nextPolicy` bygger ny policy med `ownerGroup` uten moderatorer og uten medlemskapsregel (GE/GroupEntityCell+Proposals.swift:226-235). En eierendring i en gruppe med moderatorer ville fjerne dem. Det må rettes i samme endring. Ingen test dekker det i dag (ikke verifisert ut over grep).
- **Sammendrag som signeres (spm. 8).** `payloadSummary` går inn i proposalHash (ORG/OrganizationApproval.swift:29-31, :69-75). Hvelvet regner sammendraget ut på nytt og krever likhet (ORG/OrganizationVault.swift:778), og det sammenlignes ved gjenoppretting (:354). Viser sammendraget en merkelapp, blir hashen avhengig av språk og av merkelappen i øyeblikket. En omdøping mellom forslag og signering ville stoppe signeringen. Forslag: sammendraget som signeres er språknøytralt, en meldingskode med id-er og argumenter. Merkelappen settes inn først når det vises. Godkjenningsbildet viser i tillegg et kort fingeravtrykk av id-ene. Det gjelder alle sammendrag som signeres i dag, som alle er norske setninger:
  - rolleutstedelse (ORG/OrganizationRoles.swift:102-113);
  - statusliste ved tilbaketrekking (ORG/OrganizationRoles.swift:195-197);
  - statusliste ved opprettelse (ORG/OrganizationVault.swift:716-717);
  - policyendring (ORG/OrganizationGenesis.swift:192-207). Dette sammendraget viser i dag bare eierendringer og rå mal-id. Det viser ikke moderatorer, medlemskapsregel, `amendmentRuleID` eller rolle-id-er. En godkjenner kan altså signere en endring som legger til en moderator uten å se det. Det nye sammendraget skal ha koder for alle disse.
- **Gruppecellens innslipp** endres bare hvis Kjetil sier ja til spm. 10, og da som en egen medlemskapscelle (c). Gruppecellens mal står som før.

**Python og Go**
- Begge har fortsatt `medlemskap` som regel-id (PY/interop/organization.py:194, GO/interop/organization.go:55). Swift har `membership`. En policy med medlemskap gir i dag ulik hash i Swift og i Py/Go.
- Testene omdøper id-er i Swift-bytes før sammenligning (PY sin `tests/test_interop_organization.py:349-357`, GO sin `interop/group_membership_test.go:26`). Shimmene fjernes.
- `rule.membership` mangler i meldingstabellene (PY/interop/group.py:448-449, :624; GO/interop/group_messages.go:392-393). Det er et paritetsbrudd i lesing av definisjoner, ikke bare en manglende tekst. Begge avviser en hel meldingstabell med ukjent kode (PY/interop/group.py:599-604; GO/interop/group_messages.go:190-192). Group-host-malen har `rule.membership` (CS `Deployment/config/group-entity/informasjonssystemer.group.json.template:87`), så Python og Go avviser hele definisjonen. Go-delen er lest i koden, ikke kjørt.
- Samme wire-format for katalog med merkelapper per språk (PY/interop/group.py:665-732; GO/interop/group_definition.go:61-181).
- `resolveText` porteres, med sorterte nøkler (f).
- Policyfeltene `ownerRoleID` og `memberRoleID`, unike regel-id-er og id-formatet fra b.
- Python og Go har ingen gruppecelle og evaluerer ikke `groupRole` eller `ProvedClaimCondition`. Python har bare `LookupCondition` (PY/agreement.py:134-178). `groupRole` finnes bare som dekoding og feilkoder (PY/interop/group.py:2098; GO/interop/group_contract.go:338-348). Tester for innslipp kjøres derfor i Swift. Python og Go dekker paritet for evaluator og fixtures.

**Fixtures** (`/home/user/cpwt/group-entity/fixtures/interop/v1`)
- Alle `org.policy.*`, `org.approval.*`, `org.bundle.*`, `org.proposal.*` og `org.genesis.*` får ny hash eller nytt innhold.
- `group.seal-hash`, `group.definition-hash` (mal-id) og `group.catalogue-wire.{open,closed}`.
- `org.membership.*`, `org.role.*`, `group.role-condition.*` og tilgangsmatrisene, fordi rolle-id-ene endres.
- Nye: id med ikke-ASCII som skal avvises; group-host-malen dekodet i Py og Go.
- Py og Go kopierer de samme filene på nytt.

**Policy-hashen** endres for alle maler. Det er greit bare hvis ingen ekte genesis finnes. Det er ikke verifisert (se i).

### Etter genesis går fint (går ikke inn i hasher)
- Flater som viser rå id i dag, skal vise merkelapp:
  - utstedt rolle (GE/GroupEntityCell+State.swift:254-255);
  - åpen katalog, der `label` settes til id (GE/GroupEntityCell+Proposals.swift:696);
  - forhåndsvisning av ny rolle (GE/GroupEntityCell+Proposals.swift:721);
  - katalogsammendraget (GE/GroupEntityCell+Catalogue.swift:158).
- Mangler en merkelapp på alle språk, viser flaten en nøytral plassholder («ukjent rolle») med et kort fingeravtrykk av id-en, og hullet rapporteres. Det påvirker aldri en beslutning. Rå id vises aldri som navn.
- Kravtekst fra handlingsklasse i stedet for regel-id (GE/GroupEntityCell+State.swift:76, :188-189).
- Oppslag fra kontekst (e).

**CellScaffold**
- Group-host-malen oversetter de faste regel-id-ene (CS `Deployment/config/group-entity/informasjonssystemer.group.json.template:85-87`) og har blandet språk i én merkelapp, for eksempel «Forsker (researcher)» (:37-49). Den skrives om til merkelapper per språk.
- `GroupApprovalCeremony.swift:160` setter alltid rollen `owner` i godkjenningen (CS `Sources/GroupEntityWebHost/GroupApprovalCeremony.swift:160`, `role: .owner`). Den skal bruke rollen godkjenneren faktisk har.
- De godkjente G1-GUI-bildene viser rå id-er og regelnavn: «researcher» og «student» under Utstedte roller og i journalen, malvalget «Roller: én eier · Styring: alle eiere» (`images/gruppe-eier-fylt-laptop-v1.png`), «Regel «roller»: én eier er nok» (`images/gi-rolle-laptop-v1.png`), og «researcher» og «Regel «styring» krever alle eiere» (`images/gruppe-forslag-laptop-v1.png`). Studentens visning (`images/min-rolle-gyldig-laptop-v1.png`) viser merkelapper. Eierbildene og gi-rolle-bildene må rendres på nytt, og G1-GUI spørres på nytt for dem.

### Forbrukere som berøres
- **Tillitsoppføringer (`trust.list`).** Oppføringen lagrer `expectedValue` ordrett i `claimSchema` (GE/GroupEntityHost+Directory.swift:565-575; GE/GroupDirectoryCell+Access.swift:593-598). TrustedIssuer sammenligner den med `credentialSubject.role` og feiler med `claim_predicate_not_met` ved ulikhet (CB/VerifiableCredentials/TrustedIssuerCell.swift:1182-1192). Alle oppføringer på alle noder, House inkludert, må føres opp på nytt med de nye id-ene. Forslag: ved oppføring slås id-en opp i gruppas katalog; forbrukeren skriver aldri ordet. Test: en oppføring med merkelapp feiler, en oppføring med id godtas.
- **Mistral-studentkvote (CellScaffold #527, lokal ref `pr527`).** `StudentRoleEligibility.swift` har `role = "student"` skrevet inn (:20). Rollen brukes i vilkåret (`ProvedClaimCondition`, :26) og i `trustPolicy.claimSchema.expectedValue` (:87-92). Det er disse som avgjør tilgang. Sjekken på :45-48 er bare diagnose for svaret «status ukjent». Alle tre brekker når id-en ikke lenger er ordet `student`. Rolle-id-en må komme fra oppsettet eller fra et oppslag i konteksten `informasjonssystemer.student` (:19). Lest med `git show`, ikke kjørt.
- **Medlemsbevis.** Moderatorrollen, `membership.admit` og den reserverte rollen `member` er flettet inn (CellProtocol #120, Py #6, Go #39). PDD-en ligger i `/mnt/project-files/masterhaven26/pdd-medlemsbevis/FORMAALSSPEC.md` (G1 25.11, :389). Den finnes ikke i CellProtocolDocuments. `memberRoleID` (over) holder `test.mod.scope-negative` (:352) grønn. Verdien `moderator` i `admittedVia` (ORG/OrganizationRoles.swift:44) er en protokollkode i beviset, ikke en rolle-id (spm. 11).
- **Palazzo House.** Kontrakten (`/mnt/project-files/masterhaven26/pdd-informasjonssystemer/kontraktssvar-house-adapter-2026-12-01.md:14-30`, :53-55) leser rolle-id fra oppsett eller katalog. Den tåler id-er uten mening. Om det finnes House-kode: ikke verifisert.

## h. Hva som ikke endres

- **Tilgang til en celle avgjøres bare av Agreement-vilkår**, likt i Swift, Python og Go. Ingen rolle, ingen merkelapp og intet oppslag kan gi tilgang. Unntaket er eierbeviset på egen celle: cellens eier (gruppas eieridentitet) bruker sitt eget bevis på `ownerOnlyReads` og `ownerOnlyMutations` i hvelvcellen (GE/GroupEntityContract.swift:17-24). Det er en egen sti utenom Agreement, godtatt som grunntilfelle i beslutning 2 (`GRUPPEENTITET-I-CELLBASE-DESIGN.md`:579). Det står som før.
- **Gruppecellens mal** står som før: bare eiere slipper inn. Moderatorer får eventuelt en egen celle (spm. 10).
- **Fail-closed.** Ukjent rolle oppfyller aldri en klausul (ORG/GovernancePolicy.swift:22-23). Ukjent eller gammel status feiler lukket. Et oppslag som ikke svarer, gir ingen tilgang. En manglende merkelapp påvirker aldri en beslutning.
- **Evaluatoren** behandler allerede id-er som ugjennomsiktige strenger (ORG/GovernancePolicyEvaluator.swift:80-100). Den endres ikke. Policykjeden endres (d).
- **Katalogen er gruppetilstand**, ikke en del av policy-hashen (beslutning 6).

Handlingsklassene (`role.issue`, `policy.amend`, `membership.admit`) og andre faste protokollkoder er ikke avgjort her. De står som spm. 11.

## i. Migrering

At ingen ekte genesis finnes, er **ikke verifisert**. Designbeslutning 1 tillater at grupper erklæres og opprettes mens noden kjører (`GRUPPEENTITET-I-CELLBASE-DESIGN.md`:578). Påstanden må derfor gjelde alle noder og alle grupper laget mens noden kjører, ikke bare Informasjonssystemer på staging.

Finnes ingen ekte genesis, trengs ingen policyendring og ingen ny policyversjon. Alt over gjøres da som én endring i kode og fixtures i tre språk.

Rekkefølge:
1. Kjetil godkjenner G1 for iterasjon 6. Planen (G2) utvides.
2. Swift endres. Fixtures lages på nytt fra Swift.
3. Py og Go endres mot de nye fixturene, uten shim.
4. CellScaffold-malen og `pr527` får rolle-id fra oppsett. Eierbildene rendres på nytt (G1-GUI).
5. Tillitsoppføringer (`trust.list`) føres opp på nytt med id fra katalogen, på alle noder.
6. **Port før fletting:** gruppekatalogen og ledgeren leses på staging og på andre noder. Funnet dokumenteres. Finnes en ekte genesis, stopper vi her.
7. Første ekte genesis.

Skjer en ekte genesis før dette, må hver gruppe ha en policyendring etter gjeldende regel for å bytte id-er.

## j. Åpne spørsmål til Kjetil

Samme nummer som FORMAALSSPEC §6. Hvert har et forslag. De tekniske ordene står i forslaget.

6. **Skal policyen selv si hvilken rolle som er «eier» og hvilken som er «medlem», i stedet for at koden kjenner igjen ordene?**
   Retningen er besvart 3.12: rollene, også owner og moderator, har en id uten mening og en merkelapp («Id-en bærer ingen mening», forslaget 14:59Z, som du sa ja til 15:11Z). Medlemsrollen ble ikke nevnt. Det som står igjen er hvordan koden vet hvem som er eier og medlem.
   Forslag: Ja. Policyen får to felt, `ownerRoleID` og `memberRoleID`, som går inn i policy-hashen og bare endres med `policy.amend`. Eierfeltet avgjør hvem som slipper inn i gruppecellen. Medlemsfeltet sørger for at en moderator bare kan gi medlemskap, aldri andre roller (hvelvet sjekker det). Å utlede eier fra amendment-regelen er tvetydig og kan gi nye roller eiertilgang uten at noen ser det.

7. **Skal kodene som peker på regler, roller og maler være tilfeldige koder i et fast format?**
   Forslag: Ja. Feltene `ruleID` og `amendmentRuleID` beholdes (minst endring i tre språk). Alle id-er er ASCII `[a-z0-9-]` med fast lengde; alt annet avvises likt i Swift, Python og Go. Malene har faste id-er; rolle-id-ene i katalogen lages per gruppe og står i definisjonen, slik at fixtures blir deterministiske. Regel-id-er må være unike. En policyendring sjekkes direkte mot regelen `amendmentRuleID` peker på. Ingen kode sammenligner en id med et ord.

8. **Hvor skal navnene på skjermen bo, og hva er det eierne faktisk signerer?**
   Forslag: Rollenavn bor i rollekatalogen, som eierne styrer, per språk i samme form som `Term.labels`, og må være unike per språk. Navn på handlinger og maler følger med CellBase per språk. Gruppas meldingstabell i definisjonsfila, som nodeoperatøren styrer, kan ikke endre det en godkjenner ser. Ingenting av dette står i policyen, så en ny oversettelse endrer aldri policy-hash eller segl. Det som signeres er språknøytralt: en meldingskode med id-er (`payloadSummary`). Navnet settes inn bare ved visning, i godkjennerens språk, med et kort fingeravtrykk av id-ene. Da endrer ny oversettelse heller ikke proposalHash. Mangler et navn, vises en nøytral plassholder med fingeravtrykk, og hullet rapporteres.

9. **Skal vi bygge «hvor får jeg denne tilgangen, og hvem gir den?» i denne oppgaven, og når?**
   Forslag: Ja, etter første genesis, fordi det ikke går inn i noen hash. Først en lesenøkkel på gruppecellen («hvem kan godkjenne handlingsklasse X», roller og antall) og et avledet oppslag over cellenes `advertise`-maler med formål fra konfigurasjonskatalogen. Det dekker bare celler som bruker `groupRole`, og viser om noden har ført opp gruppa. Intet nytt felt i Agreement nå.

10. **Skal en moderator kunne ta opp medlemmer fra en flate, og i så fall hvordan slipper hen inn?**
    Forslag: Ja, men i en egen medlemskapscelle med egen Agreement-mal som bare gir nøklene for å foreslå og godkjenne `membership.admit` og `membership.revoke`. Gruppecellen er fortsatt bare for eiere. Signeringsregelen i hvelvet avgjør handlingen som før. Testen for innslipp kjøres i Swift; Python og Go har ingen gruppecelle.

11. **Kan de faste kodene for handlinger (for eksempel «gi rolle», «endre policy», «ta opp medlem») beholde sine lesbare navn i protokollen?**
    Forslag: Ja. Handlingsklassene (`role.issue`, `policy.amend`, `membership.admit` og de andre), meldingskodene (`agreement.template.*`, `rule.*`), `admittedVia`-verdiene og term-id-er som `role.investor` beholdes som faste protokoll-id-er. De er verb og koder i protokollen i tre språk, ikke noe en gruppe navngir. Flatene viser alltid et lokalisert navn for dem, aldri koden. Rolle-, regel- og mal-id-er som en gruppe lager, får id uten mening.

## Svar fra Kjetil

2026-12-03 15:54Z: «6. ja 7. ja 8. rollenavn i rollekatalogen 9. ja 10. i en egen medlemskapscelle 11. ja G1 godkjent.» Alle spørsmålene er besvart som anbefalt.
