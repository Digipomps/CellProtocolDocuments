import assert from "node:assert/strict";
import { loadPurposeKnowledge } from "./purpose_resolver.mjs";

const resolver = loadPurposeKnowledge();
const ref = "purpose://assess-evidence";
const cases = [
  ["Vi har en faktura for varen. Kan du se om den er betalt?", true],
  ["To grupper ble sammenlignet. Beviser funnet en årsak?", true],
  ["Mange var påmeldte. Kan vi fastslå faktisk fremmøte?", true],
  ["Vi har en faktura som er betalt. Skriv en takkemelding.", false],
  ["Vi er tre grupper. Foreslå et møtested.", false],
  ["Hvem møtte? Her er oppmøtelisten.", false]
];
for (const [text, expected] of cases) {
  assert.equal(resolver.resolvePrompt(text).topPurposeRefs[0] === ref, expected, text);
}
console.log(cases.length + " evidence-sufficiency checks passed");
