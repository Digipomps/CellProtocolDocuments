#!/usr/bin/env node
// Checks that the commons taxonomies (CellProtocol/commons/taxonomies) and the
// Book 23 purpose registry share one tree with one root.
//
// Rules:
//  1. Every commons term with kind "purpose" has mappings.purposeRef.
//  2. That ref follows the purpose notation and exists in Book 23.
//  3. purpose.human-equal-worth maps to purpose://root (one root).
//  4. Every Book 23 node with scope "commons" that came from commons is the
//     target of at least one commons term (no orphans in the commons branch).
//
// Usage: node Tools/PurposeKnowledge/check_commons_mapping.mjs <path-to-CellProtocol/commons/taxonomies> [knowledge.json]

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const [, , taxonomiesDir, knowledgePath = "Book/haven_purpose_knowledge_base_v0.json"] = process.argv;
if (!taxonomiesDir) {
  console.error("usage: check_commons_mapping.mjs <CellProtocol/commons/taxonomies> [knowledge.json]");
  process.exit(2);
}

// Regelen står ett sted: Book/haven_purpose_notation_v1.json. Ingen egen regex her.
const notationPath = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "Book", "haven_purpose_notation_v1.json");
const notation = JSON.parse(fs.readFileSync(notationPath, "utf8"));
const refPattern = new RegExp(notation.ref.pattern);
const REF = { test: (ref) => typeof ref === "string" && ref.length <= notation.ref.maxLength && refPattern.test(ref) };
const kb = JSON.parse(fs.readFileSync(knowledgePath, "utf8"));
const nodes = new Map(kb.nodes.map((n) => [n.purposeRef, n]));
const errors = [];
const targets = new Map();

for (const dir of fs.readdirSync(taxonomiesDir).sort()) {
  const file = path.join(taxonomiesDir, dir, "package.json");
  if (!fs.existsSync(file)) continue;
  const pkg = JSON.parse(fs.readFileSync(file, "utf8"));
  for (const term of pkg.terms) {
    if (term.kind !== "purpose") continue;
    const ref = term.mappings?.purposeRef;
    if (!ref) { errors.push(`${pkg.namespace}/${term.term_id}: mangler mappings.purposeRef`); continue; }
    if (!REF.test(ref)) errors.push(`${pkg.namespace}/${term.term_id}: ugyldig ref ${ref}`);
    if (!nodes.has(ref)) errors.push(`${pkg.namespace}/${term.term_id}: ${ref} finnes ikke i Book 23`);
    targets.set(ref, [...(targets.get(ref) ?? []), term.term_id]);
  }
}

const rootRef = [...targets].find(([, ids]) => ids.includes("purpose.human-equal-worth"))?.[0];
if (rootRef !== kb.rootPurposeRef) errors.push(`purpose.human-equal-worth peker til ${rootRef}, ikke ${kb.rootPurposeRef}`);

// The commons-derived branch: nodes whose ref is the mechanical translation of a commons term id.
for (const node of kb.nodes) {
  if (node.scope !== "commons") continue;
  const termId = "purpose." + node.purposeRef.slice("purpose://".length);
  const fromCommons = [...targets.values()].flat().includes(termId);
  if (!fromCommons) continue;
  if (!(targets.get(node.purposeRef) ?? []).includes(termId)) errors.push(`${node.purposeRef}: commons ${termId} peker et annet sted`);
}

const termCount = [...targets.values()].flat().length;
if (errors.length) {
  for (const e of errors) console.error("FEIL: " + e);
  console.error(`${errors.length} feil (${termCount} commons-formål, ${targets.size} Book 23-noder)`);
  process.exit(1);
}
console.log(`OK: ${termCount} commons-formål peker til ${targets.size} Book 23-noder; én rot (${kb.rootPurposeRef}).`);
