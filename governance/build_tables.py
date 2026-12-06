#!/usr/bin/env python3
"""Writes the governance decision tables as ZEN Engine JDM files (GoRules, MIT).

The JSON files are the source of truth once written: edit them in the GoRules visual editor or here, then run
run_gate.py --test. Rows are read top to bottom; the first matching row decides (hit policy "first"), so every
"deny" row comes before the one "allow" row. An empty cell matches anything.
"""
import json

def table(name, inputs, outputs, rules):
    ins = [{"id": f"i{k}", "name": n, "field": f, "type": "expression"} for k, (n, f) in enumerate(inputs)]
    outs = [{"id": f"o{k}", "name": n, "field": f, "type": "expression"} for k, (n, f) in enumerate(outputs)]
    rows = []
    for r, (conds, res) in enumerate(rules):
        row = {"_id": f"r{r:02d}"}
        for k, (_, f) in enumerate(inputs): row[f"i{k}"] = conds.get(f, "")
        for k, (_, f) in enumerate(outputs): row[f"o{k}"] = res[f]
        rows.append(row)
    return {"nodes": [
        {"id": "in", "type": "inputNode", "position": {"x": 100, "y": 200}, "name": "Request"},
        {"id": "t", "type": "decisionTableNode", "position": {"x": 380, "y": 200}, "name": name,
         "content": {"hitPolicy": "first", "inputs": ins, "outputs": outs, "rules": rows}},
        {"id": "out", "type": "outputNode", "position": {"x": 700, "y": 200}, "name": "Response"}],
        "edges": [{"id": "e1", "sourceId": "in", "targetId": "t", "type": "edge"},
                  {"id": "e2", "sourceId": "t", "targetId": "out", "type": "edge"}]}

def q(s): return json.dumps(s)
D = lambda why: {"decision": q("deny"), "reason": q(why)}

release = table("Release gate",
    [("Kind of release", "kind"), ("Owner authorized this milestone", "authorized"),
     ("Milestone review closed", "milestone_closed"), ("Tests passed", "tests_passed"),
     ("Secrets found (gitleaks)", "secrets_found"), ("Personal/confidential findings", "pii_found"),
     ("Every page and picture reviewed by eye", "eye_reviewed"), ("QA findings open", "qa_findings"),
     ("Licences allowed (cargo-deny)", "licenses_ok"), ("Known vulnerabilities (cargo-audit)", "vulns"),
     ("Signed and notarized", "signed"), ("Journal, docs and changelog updated", "docs_updated"),
     ("Built from the export allowlist", "from_allowlist")],
    [("Decision", "decision"), ("Reason", "reason")],
    [({"kind": 'not ($ in ["private-commit", "public-repo", "public-site", "app-build"])'}, D("unknown kind of release")),
     ({"tests_passed": "false"}, D("tests did not pass")),
     ({"secrets_found": "> 0"}, D("a secret was found; nothing ships until it is removed and rotated")),
     ({"kind": '"private-commit"'}, {"decision": q("allow"), "reason": q("private commit: tests pass and no secrets")}),
     ({"docs_updated": "false"}, D("journal, docs or changelog not updated: a change is not done until it is written down")),
     ({"licenses_ok": "false"}, D("a dependency licence is not on the allowed list")),
     ({"vulns": "> 0"}, D("a dependency has a known vulnerability")),
     ({"qa_findings": "> 0"}, D("QA findings are open")),
     ({"milestone_closed": "false"}, D("the milestone review is not closed")),
     ({"authorized": "false"}, D("the owner has not authorized this milestone's release")),
     ({"kind": '"public-repo", "public-site"', "from_allowlist": "false"}, D("public releases are built only from the export allowlist")),
     ({"kind": '"public-repo", "public-site"', "pii_found": "> 0"}, D("personal or confidential data found")),
     ({"kind": '"public-repo", "public-site"', "eye_reviewed": "false"}, D("not every page and picture has been reviewed by eye")),
     ({"kind": '"app-build"', "signed": "false"}, D("app builds must be signed and notarized")),
     ({}, {"decision": q("allow"), "reason": q("every gate passed")})])

review = table("Milestone review",
    [("Every story meets the Definition of Done", "dod_met"), ("Open blockers", "blockers"),
     ("Demo recorded (screens or film of the working result)", "demo_recorded"),
     ("Retrospective written: what to keep, what to change", "retro_written"),
     ("Lessons filed in the journal", "lessons_filed"), ("Owner accepted the demo", "owner_accepted")],
    [("Outcome", "outcome"), ("Reason", "reason")],
    [({"blockers": "> 0"}, {"outcome": q("held"), "reason": q("blockers are open")}),
     ({"dod_met": "false"}, {"outcome": q("held"), "reason": q("a story does not meet the Definition of Done; it moves to the next milestone or the milestone waits")}),
     ({"demo_recorded": "false"}, {"outcome": q("held"), "reason": q("no demo: show it working, do not describe it")}),
     ({"retro_written": "false"}, {"outcome": q("held"), "reason": q("no retrospective")}),
     ({"lessons_filed": "false"}, {"outcome": q("held"), "reason": q("lessons not filed in the journal")}),
     ({"owner_accepted": "false"}, {"outcome": q("awaiting-owner"), "reason": q("ready for the owner's review")}),
     ({}, {"outcome": q("closed"), "reason": q("milestone closed")})])

S = lambda why: {"decision": q("stop"), "reason": q(why)}
work = table("Work gate (keeps backlog work on track)",
    [("Phase: start or close", "phase"), ("This item is next in the owner's order", "in_order"),
     ("A committed script for this item exists", "item_script"), ("Kind of owner gate", "gate"),
     ("Owner approved this item (recorded words)", "owner_approved"),
     ("Touches a protected database", "touches_protected"), ("Owner approved that specific change", "protected_approved"),
     ("Public sites answer and a baseline is saved", "sites_ok"), ("Drift check clean", "drift_clean"),
     ("The item's own checks passed", "checks_passed"), ("Public sites no worse than the baseline", "sites_unchanged"),
     ("Evidence file written", "evidence"), ("Handbook and state file updated", "docs_updated"),
     ("Committed and pushed", "committed")],
    [("Decision", "decision"), ("Reason", "reason")],
    [({"phase": 'not ($ in ["start", "close"])'}, S("unknown phase")),
     ({"touches_protected": "true", "protected_approved": "false"}, S("this item touches a protected database: the owner must approve that specific change")),
     ({"phase": '"start"', "in_order": "false"}, S("not the next item in the owner's order")),
     ({"phase": '"start"', "item_script": "false"}, S("no committed script for this item: write the script and its checks first")),
     ({"phase": '"start"', "gate": '"security", "delete", "spend", "public"', "owner_approved": "false"}, S("owner gate: his approval of this item is not recorded")),
     ({"phase": '"start"', "sites_ok": "false"}, S("the public sites did not answer or no baseline was saved")),
     ({"phase": '"start"', "drift_clean": "false"}, S("the drift check is not clean: fix that first")),
     ({"phase": '"start"'}, {"decision": q("proceed"), "reason": q("in order, scripted, approved where needed, sites and drift clean")}),
     ({"phase": '"close"', "checks_passed": "false"}, S("the item's own checks did not pass")),
     ({"phase": '"close"', "sites_unchanged": "false"}, S("a public site answers worse than before: roll back")),
     ({"phase": '"close"', "evidence": "false"}, S("no evidence file: done needs evidence")),
     ({"phase": '"close"', "drift_clean": "false"}, S("the drift check is not clean at close: this item left something unowned or out of line")),
     ({"phase": '"close"', "docs_updated": "false"}, S("handbook or state file not updated: a change is not done until it is written down")),
     ({"phase": '"close"', "committed": "false"}, S("not committed and pushed")),
     ({"phase": '"close"'}, {"decision": q("proceed"), "reason": q("checked, sites unchanged, written down, pushed: mark done and start the next item")})])

json.dump(release, open("release-gate.json", "w"), indent=1)
json.dump(work, open("work-gate.json", "w"), indent=1)
json.dump(review, open("milestone-review.json", "w"), indent=1)
print("wrote release-gate.json, milestone-review.json, work-gate.json")
