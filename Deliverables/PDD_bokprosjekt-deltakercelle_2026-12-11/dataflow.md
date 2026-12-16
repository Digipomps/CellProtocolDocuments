# Dataflyt — bokprosjekt-deltakercelle

```
kjetil2 (admin) ──upload──▶ ParticipantRegister ──write──▶ kjetil2 entity: relations.records.<id>
                                   │ invite.create
                                   ▼
                         PersonalCopilot collaboration invite (token-hash, 30 d)
                                   │ lenke (kjetil2 sender selv)
                                   ▼
deltaker ──/chat/join|/invite/<token>──▶ passkey ──▶ ProjectRoom.members ──▶ relations.records.<id>.identity
                                                         │
                         ┌───────────────────────────────┼───────────────────────────────┐
                         ▼                               ▼                               ▼
                 TextAnalysisRoom                  RichDocument                    Samtaler (tråder)
                         │ AIGateway (teller V8)         │ assist (teller V8)            │ meldinger
                         └───────────────┬───────────────┴───────────────┬───────────────┘
                                         ▼                               ▼
                              ProjectRoom.log.event ──applying──▶ relations.records.<id>.interactions
```

| Kant | Fra → til | Endepunkt / hendelse | Kontrakt |
|---|---|---|---|
| E1 | Admin-flate → ParticipantRegister | `import.file` (set), `import.mapping` (set), `import.confirm` (set) | contract/participant-register_contract_v1.json |
| E2 | ParticipantRegister → kjetil2s entitet | `relations.records.<relationID>` (EntityRelationRecordV1, origin file-import) | CellBase EntityRelationRecordV1 |
| E3 | ParticipantRegister → invitasjon | `register.invite` → collaboration invite (token, lifetime ≤ 30 d) | participant-register v1 + PersonalCopilot |
| E4 | Invitasjon → ProjectRoom | `invite.accept` → `members.add` | contract/project-room_contract_v1.json |
| E5 | Invitasjon → ParticipantRegister | `invite.never` → `register.deletePerson` + sperreliste | participant-register v1 |
| E6 | ProjectRoom → TextAnalysisRoom | `room.open {tool: analysis}` → resolve `cell:///TextAnalysisRoom` med `context.projectRoomID` | project-room v1 |
| E7 | ProjectRoom → RichDocument | `room.open {tool: writing}` | project-room v1 |
| E8 | ProjectRoom → Samtaler | `chat.newGroup`, `chat.openGroup` → thread med valgte deltakere | project-room v1 |
| E9 | Verktøy → ProjectRoom | flow `projectroom.activity` (type, tid, ref) | project-room v1 |
| E10 | ProjectRoom → kjetil2s entitet | `relations.records.<id>` interactions via `applying(_:chronicleRef:)` | CellBase |
| E11 | Verktøy → ProjectRoom | `quota.consume` før AIGateway-kall; nekt ved 10/måned | project-room v1 |
