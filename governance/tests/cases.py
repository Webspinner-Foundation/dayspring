import json
ok = {"kind": "public-site", "authorized": True, "milestone_closed": True, "tests_passed": True, "secrets_found": 0,
      "pii_found": 0, "eye_reviewed": True, "qa_findings": 0, "licenses_ok": True, "vulns": 0, "signed": False,
      "docs_updated": True, "from_allowlist": True}
def R(name, change, decision, reason=None):
    e = {"decision": decision}
    if reason: e["reason"] = reason
    return {"name": name, "table": "release", "facts": {**ok, **change}, "expect": e}
cases = [
 R("clean public site passes", {}, "allow"),
 R("unknown kind refused", {"kind": "tweet"}, "deny", "unknown kind of release"),
 R("secret blocks even a private commit", {"kind": "private-commit", "secrets_found": 1}, "deny"),
 R("private commit needs no owner sign-off", {"kind": "private-commit", "authorized": False, "milestone_closed": False}, "allow"),
 R("no authorization, no public release", {"authorized": False}, "deny", "the owner has not authorized this milestone's release"),
 R("PII blocks public repo", {"kind": "public-repo", "pii_found": 2}, "deny", "personal or confidential data found"),
 R("not from allowlist blocked", {"from_allowlist": False}, "deny"),
 R("eye review required", {"eye_reviewed": False}, "deny"),
 R("open QA findings block", {"qa_findings": 3}, "deny", "QA findings are open"),
 R("open milestone blocks", {"milestone_closed": False}, "deny", "the milestone review is not closed"),
 R("unsigned app build blocked", {"kind": "app-build"}, "deny", "app builds must be signed and notarized"),
 R("signed app build passes", {"kind": "app-build", "signed": True}, "allow"),
 R("app build ignores public-only PII rule? no: app has no PII check, still passes", {"kind": "app-build", "signed": True, "pii_found": 0}, "allow"),
 R("licence violation blocks", {"licenses_ok": False}, "deny"),
 R("vulnerability blocks", {"vulns": 1}, "deny"),
 R("docs not updated blocks", {"docs_updated": False}, "deny"),
]
rv = {"dod_met": True, "blockers": 0, "demo_recorded": True, "retro_written": True, "lessons_filed": True, "owner_accepted": True}
def M(name, change, outcome): return {"name": name, "table": "review", "facts": {**rv, **change}, "expect": {"outcome": outcome}}
cases += [M("all met closes", {}, "closed"), M("blocker holds", {"blockers": 1}, "held"),
          M("no demo holds", {"demo_recorded": False}, "held"), M("awaits owner", {"owner_accepted": False}, "awaiting-owner"),
          M("no retro holds", {"retro_written": False}, "held")]
json.dump(cases, open(__file__.replace("cases.py", "cases.json"), "w"), indent=1)
