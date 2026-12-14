# Kontrakt — Butler-samtaler for partnersider (utkast til G2)

## 1. GET /butler/api/conversations
Krever innlogget HAVEN-økt. Svar 200:
```json
{"ownerID":"<uuid>","events":[{"threadID":"…","title":"…","dateText":"…","venue":"…","group":false,
  "unread":3,"lastMessageAt":"…"}],
 "conversations":[{"threadID":"…","title":"…","preview":"…","unread":1,"lastMessageAt":"…"}],
 "moreConversations":4}
```
`events`: samtaler med `event` der gjesten er deltaker og samtykke er «yes», eller vert; pluss grupper med `originEventThreadID`.
`conversations`: resten, samme filter og rekkefølge som Samtaler, høyst 5. 401 uten økt.

## 2. POST /butler/api/conversation
Body `{"ownerID":"<uuid>","threadID":"…"}` (threadID valgfri). Header `X-HAVEN-Butler`. 409 når ownerID ikke er den innloggede; 404 når samtalen ikke er gjestens. Setter `conversation.select`.

## 3. Hendelse `haven:butler-closed`
`butler-widget.js` sender den på `window` når panelet minimeres; siden henter lista på nytt (én gang).
