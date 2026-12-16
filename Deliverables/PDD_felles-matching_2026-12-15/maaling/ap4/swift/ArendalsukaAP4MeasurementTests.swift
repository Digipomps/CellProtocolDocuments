// HD-0695 AP4. Legges inn i byggetreet av cs-test.sh når det måles. Hører ikke til produktet.
import CellBase
import XCTest
@testable import App

final class ArendalsukaAP4MeasurementTests: XCTestCase {
    private struct Profiles: Decodable {
        struct Profile: Decodable { let id: String; let interesser: [String] }
        let profiler: [Profile]
    }
    private struct Row: Encodable { let id: String; let score: Double; let reasons: [String] }

    func testWriteSuggestionsAndMeasureTime() async throws {
        let env = ProcessInfo.processInfo.environment
        guard let program = env["AP4_PROGRAM"], let output = env["AP4_UT"] else { throw XCTSkip("AP4 måles ikke nå") }
        let sessions = try JSONDecoder().decode([ValueType].self, from: Data(contentsOf: URL(fileURLWithPath: program)))
        let seed = try ArendalsukaInterestTaxonomySeed.load()
        let clock = ContinuousClock()
        var start = clock.now
        let candidates = ArendalsukaSessionInterestMatching.candidates(sessions: sessions, seed: seed)
        let candidateTime = clock.now - start
        start = clock.now
        let cache = ArendalsukaSessionInterestIndexCache()
        _ = await cache.index(for: candidates)
        let buildTime = clock.now - start
        print("AP4 kandidater=\(candidates.count) lag=\(candidateTime) indeks=\(buildTime)")

        var profiles = [(id: "ki", interests: ["KI"]), (id: "helse", interests: ["helse", "psykisk helse", "skole", "kommune"])]
        if let path = env["AP4_PROFILER"] {
            profiles += try JSONDecoder().decode(Profiles.self, from: Data(contentsOf: URL(fileURLWithPath: path)))
                .profiler.map { ($0.id, $0.interesser) }
        }
        var rows = [String: [Row]]()
        var slowest = Duration.zero
        for profile in profiles {
            start = clock.now
            let again = ArendalsukaSessionInterestMatching.candidates(sessions: sessions, seed: seed)
            let index = await cache.index(for: again)
            let result = try await InterestFieldMatcher.match(interests: profile.interests, in: index, tokenPrefix: "ap4")
            slowest = max(slowest, clock.now - start)
            XCTAssertTrue(result.complete, profile.id)
            rows[profile.id] = result.matches.prefix(12).map {
                Row(id: $0.candidateID, score: $0.score, reasons: ArendalsukaSessionInterestMatching.reasons(for: $0))
            }
        }
        print("AP4 tregeste lesing=\(slowest) av \(profiles.count)")
        let encoder = JSONEncoder()
        encoder.outputFormatting = [.sortedKeys, .prettyPrinted]
        try encoder.encode(rows).write(to: URL(fileURLWithPath: output))
    }
}
