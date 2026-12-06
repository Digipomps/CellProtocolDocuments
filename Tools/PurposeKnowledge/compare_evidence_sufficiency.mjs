// Replay frozen controls and the existing corpus; never fit on these controls.
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";

const [baseline, output] = process.argv.slice(2);
if (!baseline || !output) throw new Error("Usage: node Tools/PurposeKnowledge/compare_evidence_sufficiency.mjs BASELINE_REPO OUTPUT_DIR");
fs.mkdirSync(output, { recursive: true });
const ref = "purpose://assess-evidence";
const fixturePath = "Tools/PurposeKnowledge/fixtures/evidence_sufficiency.v1.json";
const fixture = JSON.parse(fs.readFileSync(fixturePath));
const hash = file => createHash("sha256").update(fs.readFileSync(file)).digest("hex");
const books = {};
const results = {};
for (const [label, repo] of [["before", baseline], ["after", process.cwd()]]) {
  const { loadPurposeKnowledge } = await import(pathToFileURL(path.resolve(repo, "Tools/PurposeKnowledge/purpose_resolver.mjs")));
  const knowledgePath = path.join(repo, "Book/haven_purpose_knowledge_base_v0.json");
  const indexPath = path.join(repo, "Book/haven_purpose_knowledge_base_index_v0.json");
  books[label] = JSON.parse(fs.readFileSync(knowledgePath));
  const resolver = loadPurposeKnowledge({ knowledgePath, indexPath });
  const rows = fixture.rows.map(row => ({ ...row, top: resolver.resolvePrompt(row.text).topPurposeRefs[0] }));
  const goldPath = path.resolve(output, `gold-${label}.json`);
  execFileSync(process.execPath, [path.resolve(repo, "Tools/PurposeKnowledge/evaluate_purpose_cases.mjs"),
    "--knowledge", knowledgePath, "--index", indexPath, "--cases", "Tools/PurposeKnowledge/fixtures/purpose_eval_cases.v0.jsonl",
    "--out", goldPath, "--allow-failures"], { timeout: 30000 });
  const gold = JSON.parse(fs.readFileSync(goldPath));
  results[label] = { rows, gold, knowledgeSHA256: hash(knowledgePath), indexSHA256: hash(indexPath),
    resolverSHA256: hash(path.join(repo, "Tools/PurposeKnowledge/purpose_resolver.mjs")),
    positive: rows.filter(row => row.positive === true && row.top === ref).length,
    falsePositive: rows.filter(row => row.positive === false && row.top === ref).length };
}
const beforeNodes = new Map(books.before.nodes.map(node => [node.purposeRef, node]));
const afterNodes = new Map(books.after.nodes.map(node => [node.purposeRef, node]));
const changedExistingNodes = [...beforeNodes].filter(([ref, node]) => JSON.stringify(node) !== JSON.stringify(afterNodes.get(ref))).map(([ref]) => ref);
const prior = new Map(results.before.gold.results.map(row => [row.id, row]));
const newIssues = results.after.gold.results.flatMap(row => row.issues.filter(issue => !prior.get(row.id).issues.includes(issue)).map(issue => ({ id: row.id, issue })));
const goldTopChanges = results.after.gold.results.filter(row => JSON.stringify(row.actual.topPurposeRefs) !== JSON.stringify(prior.get(row.id).actual.topPurposeRefs)).map(row => row.id);
const scores = Object.fromEntries(Object.entries(results).map(([label, r]) => [label, {positive: r.positive, falsePositive: r.falsePositive, goldPass: r.gold.passed, goldCount: r.gold.caseCount}]));
const report = { ref, fixtureSHA256: hash(fixturePath), corpusSHA256: hash("Tools/PurposeKnowledge/fixtures/purpose_eval_cases.v0.jsonl"),
  scores, newIssues, goldTopChanges, changedExistingNodes, nodeCounts: [beforeNodes.size, afterNodes.size],
  eligible: results.after.positive > results.before.positive && results.after.falsePositive === 0 && newIssues.length === 0 && changedExistingNodes.length === 0,
  results };
fs.writeFileSync(path.join(output, "comparison.json"), JSON.stringify(report, null, 2) + "\n");
console.log(JSON.stringify({ scores, newIssues, goldTopChanges, changedExistingNodes, eligible: report.eligible }));
if (!report.eligible) process.exitCode = 1;
