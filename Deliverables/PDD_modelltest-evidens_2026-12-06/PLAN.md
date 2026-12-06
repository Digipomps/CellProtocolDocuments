# Plan — HD-0566

1. T1: Portér bare noden og signalmatcheren til docs main; bevar eksisterende noder og noter ref-overgangen. Regenerer med derive_purpose_index.mjs.
2. T2: Kjør før/etter med samme corpus og fryste kontroller. Behold både røde baseline-resultater og kandidatresultater.
3. T3: Portér Swift-patchen til main, legg til XCTest-replay. Deploy gir vindu; bygg testmål og kjør baseline-replay samt kandidatens ModelDialoguePurposeTests. Sammenlikn alle 65 corpus-førstevalg.
4. T4: Registrer eksakte revisjoner og testbevis i HD-0566; behold native-testen som åpen til den er kjørt. Neste release må integrere begge kandidatene og kjøre full gate.

Utfører er Codex; Deploy eier byggekapasiteten. Ingen parallell agent eller egen releasebane. Dette er videreføring av bestilt målejobb, ikke et nytt produktløp.
