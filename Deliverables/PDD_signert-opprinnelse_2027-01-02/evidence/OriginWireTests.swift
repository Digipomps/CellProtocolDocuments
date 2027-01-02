import XCTest
@testable import CellBase
final class OriginWireTests: XCTestCase {
  func element(_ v: FlowElementValueType, _ t: FlowElementContentType?) -> FlowElement {
    var e = FlowElement(id:"e1", title:"t", content:v, properties: t.map{ .init(type:.event, contentType:$0) })
    e.topic="x"; e.origin="cell-A"; return e }
  func testWire() async throws {
    let v = MockIdentityVault(); let me = await v.identity(for:"private", makeNewIfNotFound:true)!
    let o: (ValueType)->FlowElementValueType = { .object(["k":$0]) }
    let cases: [(String, FlowElementValueType, FlowElementContentType?)] = [
      ("string", .string("hei"), .string), ("data", .data(Data([1,2,3])), .base64),
      ("obj.string", o(.string("a")), .object), ("obj.string-UUID", o(.string("3F2504E0-4F89-11D3-9A0C-0305E82C3301")), .object),
      ("obj.string-base64like", o(.string("aGVp")), .object),
      ("obj.string-dato", o(.string("2027-01-02T11:00:00Z")), .object),
      ("obj.bool", o(.bool(true)), .object), ("obj.integer", o(.integer(5)), .object), ("obj.number", o(.number(5)), .object),
      ("obj.float 1.5", o(.float(1.5)), .object), ("obj.float 2.0", o(.float(2.0)), .object), ("obj.data", o(.data(Data([1,2,3]))), .object),
      ("obj.null", o(.null), .object), ("obj.list strings", o(.list([.string("a"),.string("b")])), .object),
      ("obj.list tom", o(.list([])), .object), ("obj.nested", o(.object(["a":.string("b"),"n":.integer(1)])), .object),
      ("obj.tom", o(.object([:])), .object), ("obj.identity", o(.identity(me)), .object),
      ("number top", .number(3), nil), ("list top", .list([.string("a")]), nil), ("string uten type", .string("a"), nil)]
    for (n, c, t) in cases {
      let e = element(c,t); let h = try FlowHasher.payloadHash(for:e)
      var out = "?"
      do { let d = try JSONEncoder().encode(BridgeCommand(cmd:"response", payload:.flowElement(e), cid:1))
        let b = try JSONDecoder().decode(BridgeCommand.self, from:d)
        if case let .flowElement(r)? = b.payload {
          let en = JSONEncoder(); en.outputFormatting = [.sortedKeys]
          let w1 = try en.encode(e), w2 = try en.encode(r)
          print("MAAL2|\(n)|\(w1==w2 ? "LIK" : "ULIK")")
          out = try FlowHasher.payloadHash(for:r)==h ? "LIK" : "ULIK -> \(String(data: try FlowCanonicalEncoder.canonicalData(for:r.content), encoding:.utf8)!.prefix(170))"
        } else { out = "ikke flowElement: \(String(describing:b.payload).prefix(80))" }
      } catch { out = "FEIL \(error)".prefix(200).description }
      print("MAAL|\(n)|\(out)") }
  }
  func testClaims() async throws {
    let v = MockIdentityVault(); let att = await v.identity(for:"attacker", makeNewIfNotFound:true)!
    let p = element(.string("x"), .string) // origin = cell-A
    let env = try FlowEnvelope(streamId:"s", sequence:1, domain:"d", producerCell:"cell-OFFER", producerIdentity:att.uuid, payload:p)
    let s = try await FlowEnvelopeSigner.sign(env, with:att)
    let ok = (try? await FlowEnvelopeVerifier.verify(s, producerIdentity:att, requireProvenanceSignature:true)) ?? false
    print("MAAL|angriper signerer for cell-OFFER, payload.origin=cell-A|verify=\(ok)")
    var extra = try JSONSerialization.jsonObject(with: JSONEncoder().encode(p)) as! [String:Any]
    extra["provenance"] = ["originCell":"c"]
    let old = try? JSONDecoder().decode(FlowElement.self, from: JSONSerialization.data(withJSONObject: extra))
    print("MAAL|dagens dekoder med ukjent felt provenance|\(old != nil ? "godtar" : "avviser")")
    var t = Date(); for _ in 0..<1000 { _ = try await att.sign(data: Data(repeating:1,count:200)) }
    print("MAAL|signering (testhvelv) us|\(Date().timeIntervalSince(t)*1000)")
    t = Date(); for _ in 0..<1000 { _ = try FlowHasher.payloadHash(for:p) }
    print("MAAL|hash us|\(Date().timeIntervalSince(t)*1000)")
  }
}
