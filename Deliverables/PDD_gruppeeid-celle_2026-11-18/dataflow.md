# Dataflyt — gruppeeid celle (tillegget for giverkrets)

G1 godkjent 19.11.2026. Ingenting av dette er bygget. «Ifi-PDD» = `../PDD_informasjonssystemer-gruppeentitet_2026-11-17/`
(på PR-gren; koden i utkast CellProtocol #91). Kantene merket **Ifi** leveres der; **her** leveres av denne oppgaven;
**bedt om** er en endring i deres kode som denne oppgaven trenger og ikke gjør selv.

| Kant | Fra → til | Hva | Hvem signerer | Leveres av | Kontrakt |
|---|---|---|---|---|---|
| G1 | inviterer → gruppecellen | stiftelse: segl + policy v1 fra regelmalen `giver-circle`, null eiere | inviterer, egen nøkkel | **bedt om** (stifter som ikke er eier) + **her** (malen) | `contract/giverkrets_regelmal_v0.json` |
| G2 | inviterer → gruppecellen | forslag «slipp inn X» / «ta ut X», og hennes godkjenning | inviterer, egen nøkkel | **Ifi** (forslag, godkjenning) + **bedt om** (rollen «inviterer», `owner.add`) | regel `inn-og-ut` |
| G3 | gruppecellen → hvelvet | godkjenningsbevis | — | **Ifi** (WP4) | — |
| G4 | hvelvet → brukscellen | avtale for X, signert med gruppens nøkkel, tatt imot som signert utenfor verten | hvelvet, gruppens nøkkel | **bedt om** (hvelvet signerer en celleavtale; #91 har bare `issueRole`, `revoke`, `amend`) + **her** (cellen tar imot, på veien som finnes i `GeneralCell`) | `contract/gruppeeid_celle_contract_v0.json` → `admission` |
| G5 | hvelvet → policykjeden | ny policyversjon med X som eier | hvelvet | **Ifi** (policykjede) + **bedt om** (`owner.add` skilt fra `policy.amend`) | regel `inn-og-ut` |
| G6 | giver → brukscellen | lesing, Flow, cellens egne handlinger | giver, egen nøkkel (per kall) | **her** | → `principals.giver` |
| G7 | giver → gruppecellen | utmelding | giver, egen nøkkel | **her** (regelen og prøven) + **bedt om** (`owner.leave` og at gruppecellen, Ifi WP11, krever at den som godkjenner er den det gjelder) | regel `meld-ut` |
| G8 | hvelvet → brukscellen | tilbaketrekking av avtalen | hvelvet | **bedt om** (hvelvet signerer tilbaketrekkingen) + **her** (cellen tar imot, på veien som finnes) | → `removal` |
| G9 | brukscellen (maskinidentitet) → annen celle | løpende lesing og Flow; noe sendt videre uten giverens navn | maskinidentiteten, egen nøkkel (per kall) | **her**; hviler på pakke 5.2 og 6.1 i identitetsplanen | → `principals.machine` |
| G10 | hvelvet → journalen | forslag, godkjennere, regel, signatur | — | **Ifi** (egen journal i #91; lesevernet ligger i hvelvcellen, WP11) + **her** (bare prøven: inviterer avvises) | → `mustDeny` |
| G11 | givere → hvelvet | nøkkelbytte: ny policyversjon med ny nøkkel; cellen følger med | alle giverne | **her** (AP10, etter Kjetils ja) — endring i `GeneralCell`, samordnet med Ifi-tråden | → `keyChange` |
| — | inviterer → brukscellen | **finnes ikke**: ingen avtale, ingen lesing, ingen Flow | — | **her** (prøves) | → `mustDeny` |

Følge av regelen som er godkjent: inviterer kan alene ta ut alle giverne (G2 → G8), og når den siste er ute, fryses cellen.

Rekkefølge når en giver slippes inn: G2 → G3 → G4 og G5. Én godkjenning fra inviterer skal være nok for begge;
om det blir ett forslag eller to er ikke avklart (`contract/…` → `admission.open`).

Det som ikke er lukket og sies åpent: den som drifter kan i første fase signere som gruppen alene, utenom G3, og kan lese lagret innhold.
