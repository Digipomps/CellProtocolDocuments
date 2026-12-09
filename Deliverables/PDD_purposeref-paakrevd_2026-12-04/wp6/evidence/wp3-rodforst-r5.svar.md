# WP3 purposeref-paakrevd: CellScaffold-suiter 2026-12-09T12:37:41Z
Kjøremappe: /Volumes/HavenBygg/purposeref-20261204/wp3-20261209T123741Z · ulimit -f: unlimited
CELLPROTOCOL_DOCUMENTS_ROOT=/Volumes/HavenBygg/purposeref-20261204/cpd-tree-bcbd1c28 (CellProtocolDocuments bcbd1c28)

## rodprobe e069a1d97 filter=PurposeRefRequiredTests
EXIT=1 sekunder=1087 bundles=0/0 tester=0 feil=0 hoppet=0 krasj=0 komplett=0
    bygg:     |                                                                                                 `- error: cannot convert value of type 'CellConfigurationDiscovery?' to expected argument type 'PersonalCopilotCloudStore'
    bygg:     |                                                                                            `- error: cannot convert value of type 'CellConfigurationDiscovery?' to expected argument type 'PersonalCopilotCloudStore'
    bygg:     |                                                                            `- error: extraneous argument label 'discovery:' in call
    bygg:     |                                                                        `- error: extraneous argument label 'discovery:' in call
    bygg:     |                                                  `- error: 'entityExtensionPurposeRefs' is inaccessible due to 'private' protection level
    bygg:     |                                              `- error: 'entityExtensionPurposeRefs' is inaccessible due to 'private' protection level
    bygg:     |                                     `- error: value of type 'ButlerSignalMatch' (aka 'TextSignalMatch') has no member 'purposeRef'
    bygg:     |         |- error: type 'Any' cannot conform to 'Equatable' [#]8;;https://docs.swift.org/compiler/documentation/diagnostics/protocol-type-non-conformance\ProtocolTypeNonConformance]8;;\]
    bygg:  32 |             print("Loading storage data failed with error: \(error)")
    bygg:  40 |             print("SMICell setupPermissions conditions failed with error: \(error)")
    bygg: /Volumes/HavenBygg/purposeref-20261204/cs-src/Tests/AppTests/PurposeRefRequiredTests.swift:140:37: error: value of type 'ButlerSignalMatch' (aka 'TextSignalMatch') has no member 'purposeRef'
    bygg: /Volumes/HavenBygg/purposeref-20261204/cs-src/Tests/AppTests/PurposeRefRequiredTests.swift:71:50: error: 'entityExtensionPurposeRefs' is inaccessible due to 'private' protection level
    bygg: /Volumes/HavenBygg/purposeref-20261204/cs-src/Tests/AppTests/PurposeRefRequiredTests.swift:71:76: error: extraneous argument label 'discovery:' in call
    bygg: /Volumes/HavenBygg/purposeref-20261204/cs-src/Tests/AppTests/PurposeRefRequiredTests.swift:71:97: error: cannot convert value of type 'CellConfigurationDiscovery?' to expected argument type 'PersonalCopilotCloudStore'
    bygg: /Volumes/HavenBygg/purposeref-20261204/cs-src/Tests/AppTests/PurposeRefRequiredTests.swift:72:9: error: type 'Any' cannot conform to 'Equatable' [#]8;;https://docs.swift.org/compiler/documentation/diagnostics/protocol-type-non-conformance\ProtocolTypeNonConf

## katalogetter 21beaf8b8 filter=WP6CatalogContractDumpTests
EXIT=75 sekunder=1 bundles=0/0 tester=0 feil=0 hoppet=0 krasj=0 komplett=0

Logger: /Volumes/HavenBygg/purposeref-20261204/wp3-20261209T123741Z
Slutt 2026-12-09T12:56:59Z
