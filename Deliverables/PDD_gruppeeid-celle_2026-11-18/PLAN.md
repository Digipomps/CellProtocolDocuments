# PLAN — gruppeeid celle (tillegget for giverkrets)

G1 godkjent 2026-11-19 · G1-GUI kreves ikke (ingen flate) · **G2: godkjent 2026-11-26**

Dette er tillegget giverrommet trenger på toppen av `../PDD_informasjonssystemer-gruppeentitet_2026-11-17/` («Ifi-PDD», på PR-gren;
koden i utkast CellProtocol #91). Planen bygger ingenting den tråden bygger, og endrer ikke koden deres.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si «G2 godkjent» eller hva som skal endres. | Ingen pakke starter før det. |
| Når Ifi-tråden har svart på forespørselen i `_losen-queue/KOORDINERING.md` | Hvis de sier at «stifter som ikke er eier» bryter med noe du har godkjent hos dem: velg mellom de to. | Du valgte at eier av listen stifter giverkretsen; koden deres krever at stifterne er eierne. |
| Hvis Ifi-tråden ikke svarer | Si om jeg skal vente, eller om forespørselen skal til deg og dem samlet. | Jeg bygger ikke rundt, og endrer ikke koden deres. |
| Når #91 er klar | Merge #91 (den andre trådens PR). | AP2, AP3, AP5, AP6 og AP9 kan ikke starte før typene er på main. |
| Når du vil at AP7 skal kunne starte | G2 for identitetsplanen (`../PDD_identitet-og-entitet-retting_2026-11-09/PLAN.md`), som har ventet siden 9.11. | AP7 hviler på pakke 5.2 og 6.1 der. |
| Før AP10 | Si uttrykkelig ja til at `GeneralCell` endres slik at en gruppes nøkkel kan byttes. Du får en side om hva som endres først. | Endring i kjernen. Planen gir ikke lov til den. Det samme gjelder AP4 hvis veien for å opprette cellen ikke kommer fra den andre tråden. |
| Ved rød baseline, eller hvis en eksisterende test må endres | Svar på det ene spørsmålet du da får. | Stoppreglene under. |
| Underveis | Merge av mine PR-er. Ingenting merges, tagges eller deployes av meg. | — |
| Til slutt | G3: les `ACCEPT.md` og testutdataene. | Leveransen er det som kjører, ikke en PR. |

## Rekkefølge

`images/plan-v1.png`. Planen har **ingen datoer**: nesten alt venter på arbeid i en annen tråd (#91 og arbeidspakke 11 der) og på
pakke 5.2 og 6.1 i identitetsplanen, der G2 venter. Det eneste som kan starte rett etter G2 er AP0, AP1 og lesingen til AP10.

## Stand 10.12.2026

- **Kjetil 10.12: «Nei, bare slippe inn».** Regelmalen er endret (`contract/`, 30 tilfeller, grønn; rød når «inviterer» legges tilbake i uttaksregelen).
- **Byggejobbene fra 27.11 ble aldri kjørt.** De ligger fortsatt på vent, og Deploy har ikke svart. I mellomtiden er `origin/main` flyttet: #119 (hvelvet skrevet om med lagring og gjenoppretting) og #120 (medlemsbevis, rollen `moderator`, `membership.admit`). Grenen må flyttes oppå dette før den kan bygges, og gjenopprettingen må lære de nye journalradene.
- **Grenen er flyttet oppå main 10.12:** `37ad74d`, én commit på `08f3625`. Lest av en uavhengig tråd (tredje lesing); rettelsene etterpå er ikke lest. Jobbene i `_losen-queue/inbox-giverkrets/` gjelder den nye tuppen.
- **«Bare slippe inn» lukker ikke alt:** eier av listen kan legge inn to egne nøkler som givere, og de to kan ta ut de andre. Det synes i giverlisten, men bare for dem som ser etter før de er ute. Regelmalen holder henne ute så lenge giverne vet hvem giverne er. Å lukke det helt krever at en eksisterende giver må godta hver ny giver, og selv da kan stifteren legge inn seg selv som første giver.
- **Nytt på main som ligner:** `moderator` slipper inn og tar ut medlemmer uten å være eier, og ingen kan godkjenne sitt eget medlemskap. Giverkretsen bruker fortsatt egen rolle «inviterer» og gjør giverne til medeiere, slik G1 sier. Om «inviterer» bør være samme rolle som `moderator`, er et spørsmål til den andre tråden.

## Stand 27.11.2026

- **Kjetil 27.11: «Ja, egen PR»** på spørsmålet «Skal jeg bygge de seks endringene i gruppemodellen selv, i en egen PR?». Løfte: HD-0459. Stoppregelen om `Sources/CellBase/Organization/` er løftet av ham for denne ene PR-en (se stoppreglene).
- **Skrevet, ikke kompilert:** gren `claude/giverkrets-gruppemodell-20261127` i worktree `_worktrees/cellprotocol-giverkrets-20261127`, commits `8a6e6d7`, `1424f01` og `38e44bd` på `80f87ce`. Den inneholder de seks forespørslene, regelmalen (AP2) og stiftelsen (AP3) som typer og tester, og hvelvets halvdel av AP5. Ingenting er pushet.
- **To ting er med som ikke sto blant de seks**, fordi malen ikke lar seg uttrykke uten: `RoleCount.everyHolder` («alle som har rollen, og minst N») og at en eierendring bare gjelder under en regel som navngir handlingsklassen (`*` teller ikke).
- **Ett av de 26 tilfellene er ikke med:** `fryst-ingen-innslipp`. Fryst er en tilstand cellen sjekker før den spør (AP8), ikke en regel. Hvelvet nekter altså ikke en fryst gruppe i denne endringen.
- **Rettet etter uavhengig lesing (commit `1424f01`):** bare en giver kan slippes inn i cellen (`cellAccessRole`), så giverlisten er hele listen over hvem som kan lese. Inviterer kan ikke slippes inn under sin egen nøkkel.
- **Ikke løst, og følger av reglene fra G1:** inviterer kan alene legge til en nøkkel hun selv har som giver (den står da i giverlisten), og kan alene ta ut alle andre. To givere kan ta ut de andre og så være «alle giverne». Dette er et spørsmål til Kjetil om regelmalen, ikke om gruppemodellen.
- **Ikke løst, mindre:** mens hvelvet signerer en celleavtale, avvises alle andre kall (de må prøves på nytt), og et hvelv som henger sperrer til omstart. Minnet om uttak ligger bare i prosessen. Rollebevisets øvrige felt (kull, organisasjon) sjekkes ikke mot avgrensningen.
- **Ikke løst, hører til AP5:** et uttak som når cellen før giveren har lagt frem avtalen sin, setter ingen grense i cellen.
- **Bygg og tester venter på vindu fra Deploy.** Tre jobber ligger på vent i `_losen-queue/inbox-giverkrets/` (bygg + seks testklasser, fjorten mutasjoner, full testmengde). Forespørsel i `_losen-queue/KOORDINERING.md` 27.11.
- **Kolliderer med den andre trådens umergede gren** `claude/organization-vault-restore` (samme hvelvfil; gjenopprettingen deres kjenner ikke de nye journalradene). Meldt i KOORDINERING.

## Stand 26.11.2026

- **AP0 og AP1 er gjort uten bygg på Macen.** Målingene AP1 ba om fantes allerede som tester på `origin/main`, og GitHubs macOS-kjøring 25.11 på `80f87ce` har hele mengden grønn. Utdata i `TESTRESULT.md`.
- **AP10, første steg er gjort:** `NOKKELBYTTE.md`. Funnet der: nøkkelbytte for personer er planlagt i identitetsplanen (fase 8), så AP10 bør bygges sammen med den, ikke for seg.
- **#91 ble merget 22.11.** Ingen av de seks tingene jeg ba om i `_losen-queue/KOORDINERING.md` 19.11 er bygget, og ingen har svart. Etter stoppregelen sier jeg det til Kjetil og bygger ikke rundt.
- **At gruppen eier celler på scaffolden (WP11 hos den andre tråden) er ikke startet:** grenen deres i CellScaffold inneholder bare flytting av pin.
- Alt annet (AP2–AP9, AP11, AP12) venter fortsatt.
- Ny regel 23.11: Swift-bygg og -tester på Macen går bare gjennom et vindu fra Deploy. Planens «køen på Macen bygger og kjører» betyr dette.

## Arbeidspakker

Formål er `purpose://candidate.gruppeeid-celle.<navn>`. Utfører er forslag: Claude skriver kode og tester; køen på Macen
(`_losen-queue`) bygger og kjører, fordi CellApple ikke bygges i Linux-CI. Hver pakke er «skrevet, ikke verifisert» til bygg og de
navngitte testene er grønne på ren eksport.

| AP | Formål | Hva | Venter på | Tester som skal bli grønne | Utfører |
|---|---|---|---|---|---|
| AP0 | `single-owner-cells-unchanged` (før-tall til `test.group.single-owner-unchanged`) | Baseline: ren klon av CellProtocol `origin/main` med submoduler (`git clone --recurse-submodules`, ikke `git archive` — en annen tråds læring 19.11), bygg og full testkjøring; antall tester lest fra linjen etter «Test Suite 'All tests'», skrevet ned. Rød baseline er et spørsmål, ikke en opplysning. | — | `test.build`, `test.regression` (før) | Køen |
| AP1 | avhengighetene A4 og A7 | **Måling, ingen endring i `Sources/`.** Én test per påstand: en celle tar imot en avtale signert utenfor verten når eierens nøkkel ikke finnes på verten; det samme for tilbaketrekking; cellen blir klar og setter opp bindingene sine uten eiernøkkel; lokalt opptak på vilkår feiler da med `wrongVault`; en avtale signert utenfor verten kan fornyes før den løper ut (ikke lest ennå). | — | — (måling) → `TESTRESULT.md#dependencies` | Claude skriver, køen kjører |
| AP2 | `informal-group`, `membership-changes-by-rule` | Regelmalen `giver-circle` som data i Swift, lik `contract/giverkrets_regelmal_v0.json`, og de 16 tilfellene i `contract/fixtures/` som Swift-tester. | #91 merget; forespørselen (rollen «inviterer», `owner.add`) | `test.group.informal-template`, `test.group.membership-by-rule`, `test.cell.contract-fixtures` | Claude |
| AP3 | `founded-without-founder-ownership` | Stiftelse fra malen med «inviterer» som eneste deltaker og null eiere. | Forespørselen (stifter som ikke er eier) | `test.group.founder-not-member` | Claude |
| AP4 | `group-owned-cell-created` | En brukscelle opprettes med gruppens identitet som eier, lagres og lastes; mange grupper på samme scaffold. Bare faste nøkler. | Ifi-PDD WP11 (`owns-cells`); AP1 | `test.group.cell-created-and-restored` | Claude |
| AP5 | `members-have-access` | Godkjent innslipp → hvelvet signerer avtalen for cellen (`cell.admit`); uttak og utmelding → tilbaketrekking; fornyelse så lenge giveren står i policyen. Om det blir ett forslag eller to avklares med Ifi-tråden. | #91 merget; forespørselen (hvelvet signerer celleavtale og tilbaketrekking); AP1; AP4 | `test.group.member-access` | Claude |
| AP6 | `no-single-owner` | De negative prøvene i `contract/…` → `mustDeny`. Skrives før AP4–AP5 er ferdige og skal være røde først. En uavhengig tråd leser testfilen. | AP2 (typene) | `test.group.no-single-owner`, `test.cell.auth-negative`, `test.no-access-bypass` | Claude |
| AP7 | `group-acts-as-one` | Maskinidentitet med avtale og snevert mandat: leser en annen celle løpende, får Flow, sender videre uten giverens navn. Ingen lenke som samme entitet. | Pakke 5.2 og 6.1 i identitetsplanen | `test.group.acts-as-one` | Claude |
| AP8 | `survives-members-leaving` | Inn, ut, inn igjen; nystiftet uten givere er åpen; siste giver ut → fryst, også når det er inviterer som tar ut den siste. | AP5; forespørselen (`owner.leave`) | `test.group.members-leave` | Claude |
| AP9 | `acts-are-traceable` | Giverne leser journalen; inviterer og utenforstående avvises. | #91 merget (journalen); AP5 | `test.group.journal` | Claude |
| AP10 | `group-key-can-change` | Først en side (`NOKKELBYTTE.md`, skrevet 26.11). Så Kjetils ja. Så endringen, samordnet med Ifi-tråden og med pakke 8.1 i identitetsplanen, som planlegger nøkkelbytte for personer. | Kjetils uttrykkelige ja; identitetsplanens G2 og pakke 8.1; Ifi-tråden | `test.group.key-change`, `test.group.single-owner-unchanged` | Claude skriver; uavhengig tråd leser endringen |
| AP11 | `honest-about-custody`, `single-owner-cells-unchanged` (etter) | Dokumentasjon i samme endring: avsnitt om uformell gruppe og gruppen som eier av en brukscelle i gruppesigneringsdokumentet (statuslinjen der oppdateres av Ifi-tråden, WP20 hos dem), Book 03/04. Full regresjon i CellProtocol og nedstrøms bygg (CellScaffold, Binding). | AP2–AP10 | `test.group.honest-copy`, `test.group.single-owner-unchanged`, `test.docs-updated`, `test.regression` (etter) | Claude + køen |
| AP12 | alle | `TESTRESULT.md` og `ACCEPT.md` bygget fra bevisfilene; uavhengig tråd kontrollerer dem; overlevering til `../PDD_onskeliste-celle_2026-11-18/` (AP3 der). | AP11 | — → G3 | Claude + Kjetil |

## Stoppregler

- **Løftet 27.11 for én PR (Kjetil: «Ja, egen PR»):** de seks endringene i gruppemodellen bygges på grenen `claude/giverkrets-gruppemodell-20261127`. Utenfor den PR-en gjelder regelen som før: Ingen endring i filer som finnes i `Sources/CellBase/Organization/`, og ingenting på grenen `claude/organization-entity-informasjonssystemer` eller `claude/organization-vault-restore`. Trenger jeg noe der, blir det en linje i `_losen-queue/KOORDINERING.md`. Regelmalen (AP2) legges i en egen, ny fil etter at #91 er merget — og bare hvis Ifi-tråden ikke heller vil ha den hos seg.
- Ingen endring i `GeneralCell.swift`, `CellAuthorization.swift` eller resolveren uten Kjetils uttrykkelige ja for akkurat den endringen. Det gjelder AP10, og AP4 hvis WP11 hos Ifi-tråden ikke gir veien for å opprette cellen.
- Enhver committet test som må endres, også en jeg selv har skrevet tidligere: spørsmål til Kjetil først.
- En negativ prøve teller bare hvis den først har vært rød fordi påstanden feilet. Rød fordi koden ikke kompilerte, teller ikke.
- Rød måling i AP1: AP4, AP5 og AP8 hviler på den og starter ikke. Kjetil får vite hvilken måling det var. Jeg bygger ikke rundt.
- Ingen push til `main`, ingen merge, ingen tag, ingen deploy. Draft-PR er lov. Ingen push som starter GitHub Actions før bygg, tester og lint er kjørt lokalt eller i køen på Macen.
- Svarer ikke Ifi-tråden på forespørselen, sier jeg det til Kjetil. Jeg endrer ikke koden deres og bygger ikke en egen stiftelse eller et eget hvelv.

## Pakkeartefakter

- `contract/gruppeeid_celle_contract_v0.json`, `contract/giverkrets_regelmal_v0.json`, `contract/fixtures/giverkrets_tilfeller_v0.json`, `contract/validate_contract.py` (26 tilfeller, grønn 19.11.2026). Den etterligner regelmotoren i liten skala og beviser at *malen* sier det spesifikasjonen sier — ikke noe om Swift-koden. `contract/mutasjonsprove-20261119.json` viser de ti feilene jeg la inn i malen (bl.a. inviterer i endringsregelen, én giver alene slipper inn, «alle» byttet til tre, uttak flyttet til feil regel); sjekken ble rød på alle ti.
- `dataflow.md`.

<a id="dataflow"></a>
## To følger av regelmalen som ikke sto i §6 da G1 ble gitt

1. ~~Inviterer kan alene ta ut alle giverne.~~ **Opphevet 10.12.2026** (Kjetil: «Nei, bare slippe inn»). Inviterer slipper inn alene og tar ikke ut. Å ta ut krever to givere. Nye følger: med én giver kan ingen tas ut, og en invitasjon kan ikke trekkes av eier av listen når giveren er inne.
2. **Å endre reglene krever alle giverne, og minst to.** «Minst to» er mitt tillegg. Uten det kunne første giver alene skrevet om reglene før de andre var inne.

Sier Kjetil «G2 godkjent» uten flere ord, gjelder begge.

## Dataflyt → kontrakt

Kantene G1–G11 står i `dataflow.md`, hver med hvem som leverer den. G1, G2 og G5 dekkes av regelmalen (AP2, AP3); G4, G6 og G8 av
AP4–AP5; G7 av AP8; G9 av AP7; G10 av AP9; G11 av AP10. Kanten som ikke finnes (inviterer → brukscellen) dekkes av AP6.
