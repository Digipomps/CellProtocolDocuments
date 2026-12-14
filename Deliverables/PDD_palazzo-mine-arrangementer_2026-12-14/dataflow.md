# Dataflyt — Mine arrangementer

```
Nettleser på palazzo(.staging).digipomps.org/visitt
  │  palazzo-visitt.js  ── GET {HAVEN}/butler/api/conversations  (credentials: include, gjestens HAVEN-økt)
  │                         └─ ButlerPanelOriginPolicy (bare Palazzos to opprinnelser) → ButlerWidgetRoutes
  │                              └─ chat-hub get butler.conversations (requester = gjesten) → PersonalCopilotCloudStore
  │  «Åpne chatten» ── HavenButler.openConversation(threadID)
  │                      ├─ POST {HAVEN}/butler/api/conversation {ownerID, threadID} → chat-hub set conversation.select
  │                      └─ panelet monterer Samtaler (Porthole) med valgt samtale
  └─ Palazzos server er ikke med i noen kant.
```

| Kant | Endepunkt/hendelse | Kontrakt |
|---|---|---|
| Side → HAVEN | GET /butler/api/conversations | contract/butler-conversations.md §1 |
| Side → HAVEN | POST /butler/api/conversation | contract/butler-conversations.md §2 |
| Widget → Porthole | openPorthole(Samtaler) | eksisterende, `butler-widget.js` |
| Panel lukket → side | hendelsen `haven:butler-closed` | contract/butler-conversations.md §3 |
