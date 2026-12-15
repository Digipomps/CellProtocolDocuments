#!/usr/bin/env python3
"""Sjekker regelmalen for giverkrets mot de forventede tilfellene (ren stdlib).

Dette er en liten etterligning av regelmotorens kjerne (rolle, minste antall,
distinkte personer, handlingsklasse) — nok til å vise at MALEN sier det
spesifikasjonen sier. Det beviser ingenting om Swift-koden; den prøves i AP-ene.
Kjør:  python3 validate_contract.py   (exit 0 = grønn)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
template = json.load(open(os.path.join(HERE, "giverkrets_regelmal_v0.json")))
contract = json.load(open(os.path.join(HERE, "gruppeeid_celle_contract_v0.json")))
cases = json.load(open(os.path.join(HERE, "fixtures", "giverkrets_tilfeller_v0.json")))["cases"]
errors = []


def roles_of(person, owners):
    if person == "K":
        return {"inviter"}
    if person in owners:
        return {"owner"}
    return set()


def clause_met(clause, approvers, owners):
    people = set(approvers) if clause.get("distinctPersons", True) else list(approvers)
    for req in clause["requirements"]:
        minimum = req["minimum"]
        if minimum == "allOwners":
            if not owners:
                return False
            minimum = max(len(owners), req.get("atLeast", 1))
        if sum(1 for p in people if req["role"] in roles_of(p, owners)) < minimum:
            return False
    return True


def evaluate(case):
    owners = case["owners"]
    if case.get("frozen"):          # cellen sjekker tilstanden før regelen
        return "rejected", None
    for rule in template["rules"]:
        if case["action"] not in rule["actionClasses"]:
            continue
        if case["action"].startswith("role.") and case.get("role") not in rule.get("roleScope", [case.get("role")]):
            continue
        if any(clause_met(c, case["approvers"], owners) for c in rule["anyOf"]):
            if rule.get("cellEnforces") == "approver == subject" and case["approvers"] != [case.get("subject")]:
                return "rejected", None
            return "accepted", rule["ruleID"]
    return "rejected", None


for case in cases:
    got, rule = evaluate(case)
    if got != case["expect"] or (case.get("rule") and rule != case["rule"]):
        errors.append(f"{case['id']}: ventet {case['expect']}/{case.get('rule')}, fikk {got}/{rule}")

# Invarianter i malen selv
amend = next(r for r in template["rules"] if r["ruleID"] == template["amendmentRuleID"])
if any(req["role"] == "inviter" for c in amend["anyOf"] for req in c["requirements"]):
    errors.append("endringsregelen kan oppfylles av «inviterer»")
classes = [a for r in template["rules"] for a in r["actionClasses"]]
if len(classes) != len(set(classes)):
    errors.append("en handlingsklasse står i mer enn én regel")
if sorted(classes) != sorted(template["expectedActionClasses"]):
    errors.append("reglene dekker ikke nøyaktig de forventede handlingsklassene")
if amend["actionClasses"] != ["policy.amend"]:
    errors.append("endringsregelen gjelder noe annet enn policy.amend")
if any(req.get("minimum") != "allOwners" or req.get("atLeast", 1) < 2
       for c in amend["anyOf"] for req in c["requirements"]):
    errors.append("endringsregelen krever ikke alle eierne og minst to")
inn = next(r for r in template["rules"] if r["ruleID"] == "slipp-inn")
ut = next(r for r in template["rules"] if r["ruleID"] == "ta-ut")
if inn.get("roleScope") != ["giver"] or ut.get("roleScope") != ["giver"]:
    errors.append("role.* er ikke avgrenset til rollen giver")
# Kjetil 10.12.2026: «Nei, bare slippe inn» — inviterer skal ikke staa i noen regel som tar ut.
REMOVING = {"role.revoke", "owner.remove", "cell.remove"}
for r in template["rules"]:
    if REMOVING & set(r["actionClasses"]) and any(req["role"] == "inviter" for c in r["anyOf"] for req in c["requirements"]):
        errors.append("«inviterer» kan ta ut (" + r["ruleID"] + ")")
if not any(req["role"] == "inviter" for c in inn["anyOf"] for req in c["requirements"]):
    errors.append("«inviterer» kan ikke slippe inn alene")
tested = {c["action"] for c in cases}
if not set(template["expectedActionClasses"]) <= tested:
    errors.append("handlingsklasser uten tilfelle: " + ", ".join(sorted(set(template["expectedActionClasses"]) - tested)))
tests = set(contract["testRequirements"])
if not {"test.group.no-single-owner", "test.group.key-change"} <= tests:
    errors.append("kontrakten mangler påkrevde tester")
if any(d["who"] == "inviter" for d in contract["mustDeny"]) is False:
    errors.append("kontrakten sier ikke hva «inviterer» nektes")

print(f"{len(cases)} tilfeller, {len(errors)} feil")
for e in errors:
    print("FEIL:", e)
sys.exit(1 if errors else 0)
