# WP6 #katalog: Co-Pilot-katalogkontrakter før (d90e3923e) og etter (21beaf8b8)

Kilder: `katalogfoer-d90e3923e.log` og `katalogetter-21beaf8b8.log` (linjer `WP6KATALOG`, testen WP6CatalogContractDumpTests).
WP6KATALOG-ANTALL: før 163, etter 163. Lest: før 163, etter 163. Linjer satt sammen igjen etter flettet utskrift: 2.

Gyldig ref = `Notation.check_syntax` + fullmatch, samme sjekk som T7-skanneren (`purposeref_scan.py`), CPD main dc6940a0.

| Mål | Før | Etter |
|---|---|---|
| kontrakter | 163 | 163 |
| refs | 756 | 35 |
| gyldige | 24 | 35 |
| ugyldige | 732 | 0 |
| uten_refs | 0 | 147 |
| bare_gyldige | 0 | 16 |
| uregistrerte | 0 | 54 |

## Eksempler (første 12 i alfabetisk rekkefølge, begge sider)

| Konfigurasjon | purposeRefs før | purposeRefs etter |
|---|---|---|
| AI Agent Workspace | personal.ai.gateway.configure, ai, agent, og, modellgateway | – |
| AI-hjelp | få, hjelp, av, en, språkmodell | – |
| Access Requirement Prompt | admin.identity.vc.request, be, om, eller, legge, inn, tilgangs, proof, vc | – |
| Actor Directory | actor, directory | – |
| Admin Control Plane Overview | admin.scaffold-operations.observe, admin, kontrollplanoversikt | purpose://access.audit.privacy, purpose://scaffold.operations |
| Admin Copilot Workspace | admin, rådgivningsutkast | purpose://scaffold.operations |
| Admin Korrespondanse | purpose:, candidate.korrespondanse, i, admin.root | purpose://contact.communication |
| Admin Operations Workspace | admin, drift | purpose://scaffold.operations |
| Admin Product Administration | produktadministrasjon | – |
| Admin Security & Access Workspace | admin, sikkerhet, og, tilgang | purpose://access.audit.privacy |
| Agreement Workbench | avtaleverksted, og, tilgangsdesign | – |
| Analyserom | analyser, en, tekst, sammen | – |

Bare før: 0 []. Bare etter: 0 [].

## Ugyldige refs etter: 0


## Uregistrerte refs etter (gyldig form, ikke i Book 23-registeret): 54

- AI Agent Workspace: `purpose://ai-agent-workspace.pro`
- AI Agent Workspace: `purpose://ai-agent-workspace.pro.architect`
- AI Agent Workspace: `purpose://ai-agent-workspace.pro.kjor-og-se-svar`
- AI Agent Workspace: `purpose://ai-agent-workspace.pro.nokkel-trygt`
- AI Agent Workspace: `purpose://ai-agent-workspace.pro.rute-endres`
- AI Agent Workspace: `purpose://ai-agent-workspace.pro.status-forstaas`
- AI-hjelp: `purpose://ai-agent-workspace.enkel`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.feil-i-klartekst`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.forsta-uten-modell`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.komme-i-gang`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.laering-valgfri`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.sporre-og-fa-svar`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.velg-modell`
- AI-hjelp: `purpose://ai-agent-workspace.enkel.vite-hvor-det-gar`
- Arendalsuka Event Atlas: `purpose://democracy.vote.participate`
- Arendalsuka Event Atlas: `purpose://event.group-chat.vote`
- Arendalsuka Event Atlas: `purpose://event.meeting-place.agree`
- Arendalsuka Participant Program: `purpose://democracy.vote.participate`
- Arendalsuka Participant Program: `purpose://event.group-chat.vote`
- Arendalsuka Participant Program: `purpose://event.meeting-place.agree`
- Cell Configuration Architect: `purpose://capability.construct-cellconfiguration`
- Formålsdekning: `purpose://palazzo.family-belonging`
- Formålsdekning: `purpose://palazzo.guest.reachable`
- HAVENAgentD Capability Check: `purpose://capability.delivery`
- HAVENAgentD Setup: `purpose://capability.delivery`
- Personal Entity Activity — Work & Projects: `purpose://personal-entity.activity-dashboard.view`
- Questionnaire Campaign: `purpose://bookproject.group-membership`
- Questionnaire Campaign: `purpose://bookproject.group-message`
- Questionnaire Campaign: `purpose://questionnaire.response`
- Spillverksted: `purpose://game-workshop.learning.mentor-oversight.ask-mentor`
- Spillverksted: `purpose://game-workshop.learning.progression-path.level-1-edit-constants.reset-and-undo.reset`
- Spillverksted: `purpose://game-workshop.learning.progression-path.level-1-edit-constants.try-without-model.next-color`
- Spillverksted: `purpose://game-workshop.learning.progression-path.level-1-edit-constants.try-without-model.nudge-number`
- Spillverksted: `purpose://game-workshop.learning.progression-path.level-1-edit-constants.try-without-model.try`
- Spillverksted: `purpose://game-workshop.learning.progression-path.start-session`
- Spillverksted: `purpose://game-workshop.project.uses-haven-workbench.create-project`
- Spillverksted: `purpose://game-workshop.project.uses-haven-workbench.open-project`
- Spillverksted: `purpose://game-workshop.project.versioned-changes.revert-to-version`
- Spillverksted: `purpose://game-workshop.surfaces.switch-surface`
- Spillverksted: `purpose://tool-library.open-licensed-game-content.start-template`
