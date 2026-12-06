#!/usr/bin/env python3
"""Evaluate a Dayspring governance table with the ZEN Engine.

  run_gate.py release   facts.json     -> prints {"decision","reason"}; exit 0 only on allow
  run_gate.py review    facts.json     -> prints {"outcome","reason"}; exit 0 only on closed
  run_gate.py work      facts.json     -> prints {"decision","reason"}; exit 0 only on proceed
  run_gate.py --test                   -> runs tests/*.json cases against both tables
Facts are gathered by CI steps (tests, gitleaks, cargo-deny, cargo-audit, the PII scan) and by recorded owner
decisions; this script only asks the table. No decision lives in this code.
"""
import glob, json, os, sys
import zen

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = {"release": "release-gate.json", "review": "milestone-review.json", "work": "work-gate.json"}
PASS = {"release": ("decision", "allow"), "review": ("outcome", "closed"), "work": ("decision", "proceed")}

def decide(which, facts):
    eng = zen.ZenEngine()
    d = eng.create_decision(open(os.path.join(HERE, TABLES[which])).read())
    return d.evaluate(facts)["result"]

if sys.argv[1] == "--test":
    bad = n = 0
    for f in sorted(glob.glob(os.path.join(HERE, "tests", "*.json"))):
        for c in json.load(open(f)):
            n += 1
            got = decide(c["table"], c["facts"])
            ok = all(got.get(k) == v for k, v in c["expect"].items())
            if not ok:
                bad += 1; print(f"FAIL {os.path.basename(f)} :: {c['name']}: got {got}, expected {c['expect']}")
    print(f"{n - bad} of {n} cases pass"); sys.exit(1 if bad else 0)
which, path = sys.argv[1], sys.argv[2]
res = decide(which, json.load(open(path)))
print(json.dumps(res))
k, v = PASS[which]
sys.exit(0 if res.get(k) == v else 1)
