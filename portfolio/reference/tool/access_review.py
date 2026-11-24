#!/usr/bin/env python3
"""Access Evidence Review: offline checks of a normalized, analyst-supplied inventory.
No cloud connection, policy evaluation, exploit execution or environment changes.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

VERSION = "1.0.0"
RULES = {
    "AE01": ("Privileged human authentication", "high", "Use federated access and phishing-resistant MFA; test recovery and exceptions."),
    "AE02": ("Non-human identity ownership", "medium", "Assign an accountable owner and replacement owner."),
    "AE03": ("Non-human credential lifetime", "high", "Prefer short-lived federation; document a bounded exception where unsupported."),
    "AE04": ("Customer-data permission boundary", "high", "Restrict actions and resources to the approved business task; validate effective policies separately."),
    "AE05": ("Dormant active access", "medium", "Confirm dependencies, then disable or justify unused access with an expiry."),
    "AE06": ("High-impact AI action approval", "high", "Enforce approval outside the model before high-impact actions; test bypass attempts."),
    "AE07": ("AI data boundary", "high", "Define allowed datasets and enforce the boundary in retrieval and tools."),
    "AE08": ("Revocation evidence", "medium", "Test removal of effective access, including issued sessions and downstream tokens."),
    "AE09": ("Attributable activity evidence", "medium", "Verify relevant reads and actions are recorded with actor, resource, time and outcome."),
}

class InventoryError(ValueError):
    pass

def validate(data):
    if not isinstance(data, dict) or data.get("schema_version") != "1.0":
        raise InventoryError("schema_version must be '1.0'")
    if not isinstance(data.get("scope"), str) or not data["scope"].strip():
        raise InventoryError("scope must be a non-empty string")
    identities=data.get("identities")
    if not isinstance(identities, list) or not identities:
        raise InventoryError("identities must be a non-empty list; an empty inventory is not a clean result")
    ids=set()
    for index, identity in enumerate(identities):
        prefix=f"identities[{index}]"
        if not isinstance(identity, dict):
            raise InventoryError(f"{prefix} must be an object")
        identifier=identity.get("id")
        if not isinstance(identifier, str) or not identifier.strip() or identifier in ids:
            raise InventoryError(f"{prefix}.id must be non-empty and unique")
        ids.add(identifier)
        if identity.get("kind") not in ("human", "workload", "saas_integration", "ai_agent"):
            raise InventoryError(f"{prefix}.kind is unsupported")
        for field in ("active", "privileged", "customer_data_access", "phishing_resistant_mfa", "approval_required"):
            if field in identity and identity[field] is not None and type(identity[field]) is not bool:
                raise InventoryError(f"{prefix}.{field} must be boolean or null")
        age=identity.get("last_used_days_ago")
        if age is not None and (type(age) is not int or age<0):
            raise InventoryError(f"{prefix}.last_used_days_ago must be a nonnegative integer or null")
        for field in ("owner", "activity_evidence_ref"):
            if field in identity and identity[field] is not None and not isinstance(identity[field], str):
                raise InventoryError(f"{prefix}.{field} must be text or null")
        for field, allowed in (("credential_type", ("temporary", "long_lived")), ("permission_scope", ("scoped", "broad")), ("impact", ("read_only", "high"))):
            if identity.get(field) is not None and identity[field] not in allowed:
                raise InventoryError(f"{prefix}.{field} is unsupported")
        datasets=identity.get("allowed_datasets")
        if datasets is not None and (not isinstance(datasets,list) or any(not isinstance(x,str) or not x.strip() for x in datasets)):
            raise InventoryError(f"{prefix}.allowed_datasets must be a list of non-empty strings or null")
        test=identity.get("revocation_test")
        if test is not None:
            if not isinstance(test,dict) or test.get("status") not in ("passed", "failed", "not_tested"):
                raise InventoryError(f"{prefix}.revocation_test is invalid")
            if test.get("evidence_ref") is not None and not isinstance(test["evidence_ref"],str):
                raise InventoryError(f"{prefix}.revocation_test.evidence_ref must be text or null")
    return data

def review(data, dormant_days=90):
    if type(dormant_days) is not int or dormant_days<1:
        raise InventoryError("dormant_days must be a positive integer")
    validate(data)
    checks=[]
    def add(rule, identity, status, fields, reason):
        title,severity,remediation=RULES[rule]
        checks.append({"rule_id":rule,"identity_id":identity["id"],"title":title,"severity":severity,
                       "status":status,"reason":reason,"evidence_fields":fields,"remediation":remediation})
    def boolean(rule,i,field,desired,reason):
        value=i.get(field)
        add(rule,i,"needs_review" if value is None else "passed" if value is desired else "failed",[field],reason)
    for i in data["identities"]:
        if i.get("active") is None:
            add("AE05",i,"needs_review",["active"],"Active status is not documented; remaining checks are provisional.")
        elif i["active"] is False:
            for rule in RULES:
                add(rule,i,"not_applicable",["active"],"Identity is recorded as inactive; verify revocation independently before relying on this field.")
            continue
        kind=i["kind"]
        if kind=="human":
            if i.get("privileged") is None:
                add("AE01",i,"needs_review",["privileged"],"Privilege level is unknown.")
            elif i["privileged"]:
                boolean("AE01",i,"phishing_resistant_mfa",True,"Privileged human sign-in must meet the selected authentication requirement.")
            else:
                add("AE01",i,"not_applicable",["privileged"],"This rule is scoped to privileged humans.")
            for rule in ("AE02","AE03"):
                add(rule,i,"not_applicable",["kind"],"Rule is scoped to non-human identities.")
        else:
            owner=i.get("owner")
            add("AE02",i,"needs_review" if owner is None else "passed" if owner.strip() else "failed",["owner"],"Ownership is required for non-human access.")
            credential=i.get("credential_type")
            add("AE03",i,"needs_review" if credential is None else "passed" if credential=="temporary" else "failed",["credential_type"],"Temporary credentials are the selected reference requirement; exceptions need human review.")
            add("AE01",i,"not_applicable",["kind"],"Human authentication rule does not apply to non-human identities.")
        access=i.get("customer_data_access")
        if access is None:
            add("AE04",i,"needs_review",["customer_data_access"],"Customer-data reachability is unknown.")
        elif not access:
            add("AE04",i,"not_applicable",["customer_data_access"],"No customer-data access is declared in this inventory.")
        else:
            scope=i.get("permission_scope")
            add("AE04",i,"needs_review" if scope is None else "passed" if scope=="scoped" else "failed",["customer_data_access","permission_scope"],"The declared permission boundary must be scoped; this is not AWS effective-policy evaluation.")
        age=i.get("last_used_days_ago")
        add("AE05",i,"needs_review" if age is None else "failed" if age>=dormant_days else "passed",["last_used_days_ago"],f"Active access unused for at least {dormant_days} days needs dependency review; this is a chosen threshold, not an AWS mandate.")
        if kind=="ai_agent":
            impact=i.get("impact")
            if impact is None:
                add("AE06",i,"needs_review",["impact"],"Action impact is unknown.")
            elif impact=="high":
                boolean("AE06",i,"approval_required",True,"High-impact actions require an external approval gate in this reference design.")
            else:
                add("AE06",i,"not_applicable",["impact"],"No high-impact action is declared.")
            datasets=i.get("allowed_datasets")
            add("AE07",i,"needs_review" if datasets is None else "passed" if datasets and "*" not in datasets else "failed",["allowed_datasets"],"An explicit, non-wildcard dataset boundary is required. Enforcement must be tested separately.")
        else:
            for rule in ("AE06","AE07"):
                add(rule,i,"not_applicable",["kind"],"Rule is scoped to AI agents.")
        test=i.get("revocation_test")
        if not test or test.get("status")=="not_tested":
            status="needs_review"
        elif test["status"]=="failed":
            status="failed"
        else:
            status="passed" if (test.get("evidence_ref") or "").strip() else "needs_review"
        add("AE08",i,status,["revocation_test"],"A passing assertion without an evidence reference is insufficient. The referenced evidence is not authenticated by this tool.")
        add("AE09",i,"passed" if (i.get("activity_evidence_ref") or "").strip() else "needs_review",["activity_evidence_ref"],"An activity-evidence reference is required; the tool cannot validate coverage, integrity or retention.")
    counts={status:sum(x["status"]==status for x in checks) for status in ("failed","needs_review","passed","not_applicable")}
    encoded=json.dumps(data,sort_keys=True,separators=(",",":")).encode()
    return {"tool":"Access Evidence Review","version":VERSION,"scope":data["scope"],"input_sha256":hashlib.sha256(encoded).hexdigest(),
            "dormant_days":dormant_days,"summary":counts,"checks":checks,
            "interpretation":"Results describe analyst-supplied metadata only. Zero failed checks is not a security, compliance or production-readiness conclusion.",
            "limitations":["No live collection or effective IAM/SCP/resource-policy evaluation.","No verification of evidence references or control enforcement.","No prompt-injection, tenant-isolation, data-location or sovereignty validation.","No credential, access or infrastructure changes."]}

def markdown(result):
    out=["# Access Evidence Review", "", f"Scope: {result['scope']}", "", result["interpretation"], "",
         f"Failed: {result['summary']['failed']} | Needs review: {result['summary']['needs_review']} | Passed: {result['summary']['passed']} | Not applicable: {result['summary']['not_applicable']}","",
         "| Rule | Identity | Status | Reason |", "| --- | --- | --- | --- |"]
    def esc(value): return str(value).replace("|","\\|").replace("\n"," ")
    for x in result["checks"]:
        out.append("| "+" | ".join(esc(x[k]) for k in ("rule_id","identity_id","status","reason"))+" |")
    out.extend(["", "## Limitations", ""]+["- "+x for x in result["limitations"]])
    return "\n".join(out)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inventory",type=Path)
    p.add_argument("--format",choices=("json","markdown"),default="json")
    p.add_argument("--dormant-days",type=int,default=90)
    p.add_argument("--output",type=Path)
    p.add_argument("--fail-on-findings",action="store_true",help="Return 1 for failed OR needs_review results; malformed input returns 2")
    a=p.parse_args()
    try:
        result=review(json.loads(a.inventory.read_text()),a.dormant_days)
        text=json.dumps(result,indent=2)+"\n" if a.format=="json" else markdown(result)
        if a.output: a.output.write_text(text)
        else: print(text,end="")
        return 1 if a.fail_on_findings and (result["summary"]["failed"] or result["summary"]["needs_review"]) else 0
    except (InventoryError,OSError,json.JSONDecodeError) as e:
        print(f"Inventory error: {e}",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
