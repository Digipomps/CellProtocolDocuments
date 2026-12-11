# Samsvarsfixtures for kø-kontrakten

`tre-jobber.json`: tre ventende jobber i to baner, og en rekke operasjoner med forventet rekkefølge og exit-kode.
Kopien som testene bruker, ligger i `_losen-queue/verktoy/fixtures/ko/` (testen `KontraktTest.test_fixture_start_og_operasjoner`
i `verktoy/test_ko.py`). Hver ny adapter (hd, `.agent-spool`, AgentJobs, WorkItem) skal kjøres mot de samme stegene.
`mtime` er sekunder siden epoken. Køen setter ankomst og rang fra den.
