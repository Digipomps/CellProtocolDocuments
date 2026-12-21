# Dataflyt — entitetsrepresentasjon ved omtale

```
Student (nettleser)
  │ conversation.mention.choose / setKind        (K1)
  ▼
PersonalChatHubCell ── conversation.send med mentions ──▶ ConversationCell (meldingen, K2)
  │                                                          │ Flow: ny melding (K3)
  │ EntityMentionBridge.record (K4)                          ▼
  ▼                                             PersonalChatHubCell hos mottaker
EntityAnchor hos avsender                          │ mentionOffers på meldingen
  relations.records.<id>                           │ conversation.mention.save (K5) / dismiss (K6)
        ▲                                          ▼
        │ entities.save / entities.delete (K7)   EntityAnchor hos mottaker
MentionedEntitiesCell («Personer og grupper») ── leser relations.records (K8)
```

| Kant | Fra | Til | Endepunkt eller hendelse | Kontrakt |
|---|---|---|---|---|
| K1 | Nettleser | PersonalChatHubCell | `chatHub.conversation.mention.choose`, `…mention.setKind` | contract/mention_contract_v0.json `actions` |
| K2 | PersonalChatHubCell | ConversationCell | `conversation.send` med feltet `mentions` | `message.mentions` |
| K3 | ConversationCell | PersonalChatHubCell hos hver deltaker | Flow, eksisterende meldingshendelse | uendret, feltet `mentions` følger meldingen |
| K4 | PersonalChatHubCell | avsenderens EntityAnchor | `EntityBatchPersistEnvelope` til `relations.records.<id>` | `record` |
| K5 | Nettleser hos mottaker | mottakerens EntityAnchor, via PersonalChatHubCell | `chatHub.conversation.mention.save` | `actions`, `record` |
| K6 | Nettleser hos mottaker | PersonalChatHubCell | `chatHub.conversation.mention.dismiss` | `actions` |
| K7 | Nettleser | eierens EntityAnchor, via MentionedEntitiesCell | `entities.save`, `entities.delete` | `actions`, `record`, `tombstone` |
| K8 | MentionedEntitiesCell | eierens EntityAnchor | les `relations.records` | `record` |

Ingen kant går fra én students celle til en annen students EntityAnchor. Ingen kant er tidsstyrt: K4, K5 og K7 utløses av et trykk, K3 av en melding.
