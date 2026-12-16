# docs: dokumentasjon og PDD-artefakter

Bare dokumenter i CellProtocolDocuments. Ingen kode er endret, og ingenting er committet (orkestratoren committer PDD-repoet). Kodestand lest 04.12: CP `4b8d851`, CS `b40958ed` (over `5e172462`), PY `b8bcfe1`, GO `a292e24`; alle lik origin (`git ls-remote`).

## Endringer

| Fil | Hva |
|---|---|
| `contract/README.md` + fem JSON-filer | Kopiert byte-likt med `git show 4b8d851:<sti>`: `group.contract.json` (sha256 `d1baa7e6…c7de`), `group.membership-contract.json` (`78212922…5523`), `group-entity-cell.contract.json`, `organization-vault-cell.contract.json`, `group-membership-cell.contract.json`. De to interop-filene er like i CP, PY og GO (`cmp`). README lister nøkler, tilganger, maler, faste verdier og hvilke tester som holder kontrakten. |
| `dataflow.md` | 24 kanter (K1 til K23, pluss K7m) med fil i koden for hver: opprettelse, forslag til rollebevis, rollebevis til tilgang, stopp. |
| `FORMAALSSPEC.md` | §0: ny setning over tabellen fra iterasjon 1 (linje 43); tillegg «Tillegg 2026-12-04: audit mot koden» med anker `#audit` (linje 67 til 85), gammel tabell uendret. §3 rad 7 (linje 157): sier nå at v2-bildene er rendret 03.12 (commit `2d461e4`) og G1-GUI godkjent, og at likhet mellom flate og bilde ikke er godkjent. §7: ny rad «6 (tillegg)». |
| `STATUS.md` | Ny seksjon «Grener (stand 2026-12-04)» (linje 34) med hodene over; den gamle grenlista under 02.12 er merket «per 02.12». Logglinje 2026-12-04 (linje 62). |
| `Book/07_Scaffold_Runtime.md` | Ny §10 «Group entities on a node (iteration 6, 2026-12-04)» (linje 397), på engelsk som resten av kapitlet: status (bare grener, ikke på `main`, ingen PR, ikke staging), tabell med kodestier i CP, CS, PY og GO, kort om iterasjon 6, hullet ved K15, lenker til PDD-en. |

## Bevis for ACCEPT

| Rad | Før | Nå | Bevis |
|---|---|---|---|
| Validering av mappa | 2 feil for mappa (`contract/` og `dataflow.md` mangler ved G2 godkjent) | 0 feil for mappa. 5 feil igjen, alle i lærdomsregisteret (`lesson.*` med `purposeRef 'purpose://candidate.testflyt-verktoycelle.haven-lenke-begge-veier'`). De samme 5 kommer når en annen PDD valideres (`PDD_agent-planlagte-jobber_2026-10-02`), så de hører ikke til denne mappa. | `python3 Tools/PurposePackages/purpose_dev.py validate Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17`: siste linje slutter med «5 feil». `gates`: G2 «✓ PLAN.md, ✓ contract/, ✓ dataflow.md» |
| test.cells.dataflow-matches-contracts | Delvis | Foreslår **oppfylt for dokumentet**: `dataflow.md` finnes, kjeden eier → forslag → hvelv → rollebevis → student → celle med vilkår er K7 til K21, hver kant med kodefil, og nøklene er de i `contract/`. Kanten K15 (beviset fra `credentials.mine` inn i innehaverens identitet) er et hull i koden og er merket som det. Evidenskolonnen i FORMAALSSPEC §5 peker fortsatt på `PLAN.md#dataflow`. | `dataflow.md`; grep `credentialKeypath` i CP `Sources/` gir bare `GroupRoleCondition.swift`; testene legger beviset selv (`presentAt`, `GroupRoleCredentialCheckTests.swift`) |
| test.cells.capability-audit | Delvis (iterasjon 1, ikke oppdatert) | Fortsatt **delvis**: tillegget dekker alle ni påstander og én ny, mot koden 04.12. Testen krever at alle har status retrieved, men to har det ikke: Petters identitet (unavailable) og juridisk enhet (recalled). | `FORMAALSSPEC.md` linje 67 til 85 |
| test.docs-updated | Ikke oppfylt | **Delvis**: Book 07 §10 sier at gruppeentiteten er en organisasjonsentitet og ikke scaffold-administrator, og peker til koden. Ikke gjort: `Docs/Organization_Entities_and_Group_Signing_NO.md` ligger i CellProtocol, og den oppgaven fikk ikke røre kodereposene. | `Book/07_Scaffold_Runtime.md:397` |
| test.status-current | Delvis | Foreslår **oppfylt** for grener og logg. G3-linja i STATUS.md er ikke rørt (tallene «0 av 8», «18 av 41» kommer fra ACCEPT.md og må følge den). | `STATUS.md:34`, `STATUS.md:62` |
| §2 rad 7 i ACCEPT (FORMAALSSPEC §3 sa «ikke rendret») | Feil i spesifikasjonen | Rettet i FORMAALSSPEC §3. Raden i ACCEPT er fortsatt delvis: merkelappene vises ikke på en kjørende flate. | `FORMAALSSPEC.md:157`; `git log -- images/*-v2.png` gir `2d461e4` (2026-12-03) |

## Funnet underveis

- CS-grenen sto på `b40958ed`, ikke `5e172462`, da dette ble skrevet (commit «Recipient resolver answers invitationAccepted …», se `accept-updates/cs-invitation.md`).
- CP-arbeidstreet har endringer som ikke er committet (`fixtures/interop/v1/README.md`, `org.access-matrix.json`, `OrganizationVaultCellSigningTests.swift`, ny `GroupSurfaceReachabilityTests.swift`) fra en annen agent. Kopiene i `contract/` er tatt fra commit `4b8d851`, ikke fra arbeidstreet.
- Medlemskapscellen har ingen flate; kontrakten sier at den venter på eget bilde (G1-GUI).
