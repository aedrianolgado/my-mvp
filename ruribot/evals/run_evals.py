"""Run the 10 RuriBot eval cases in evals.md against the real rule code in app.py.

No API key, no server and no network needed. Usage, from the ruribot folder:
    .venv/bin/python evals/run_evals.py
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import POLICY, clean, evaluate, gap_text  # noqa: E402

data = json.loads((Path(__file__).parent / "cases.json").read_text())
today = date.fromisoformat(data["eval_date"])
passed, must_fail = 0, []

for c in data["cases"]:
    docs = {n: clean(d) for n, d in c["docs"].items()}  # same clean-up the live reader output goes through
    items, unrec = evaluate(c["applicant"], docs, today)
    text = gap_text(c["applicant"], items, unrec)
    by = {i["id"]: i for i in items}
    e, errs = c["expect"], []

    if "all" in e:
        errs += [f"{k}: {v['status']} (want {e['all']})" for k, v in by.items() if v["status"] != e["all"]]
    for k, want in e.get("status", {}).items():
        if by[k]["status"] != want:
            errs.append(f"{k}: {by[k]['status']} (want {want})")
    for k, s in e.get("reason_contains", {}).items():
        if s not in by[k]["reason"]:
            errs.append(f"{k}: reason '{by[k]['reason']}' lacks '{s}'")
    for k, f in e.get("file", {}).items():
        if by[k]["file"] != f:
            errs.append(f"{k}: used {by[k]['file']} (want {f})")
    if "unrecognised" in e and sorted(unrec) != sorted(e["unrecognised"]):
        errs.append(f"unmatched files {unrec} (want {e['unrecognised']})")
    if "text_contains" in e and e["text_contains"] not in text:
        errs.append("borrower message wrong")

    # Global checks G1-G3 (see evals.md)
    gaps = [i for i in items if i["status"] != "present"]
    for g in gaps:  # G1: every gap cites its checklist clause, in the table and in the message
        if not re.fullmatch(r"POL-AGRI-\d+\.\d+", g["clause"]) or f"[{g['clause']}]" not in text:
            errs.append(f"G1: gap {g['id']} not cited")
    if {i["clause"] for i in items} != {p["clause"] for p in POLICY}:  # G2: no invented rules
        errs.append("G2: clause set differs from policy.yaml")
    if sum(text.count(f"[{p['clause']}]") for p in POLICY) != len(gaps):  # G3: each gap listed exactly once
        errs.append("G3: borrower message does not list each gap exactly once")

    ok = not errs
    passed += ok
    if not ok and c.get("must_pass"):
        must_fail.append(c["id"])
    print(f"{'PASS' if ok else 'FAIL'}  {c['id']:>2}. {c['title']}" + ("  [must-pass]" if c.get("must_pass") else ""))
    for x in errs:
        print("        -", x)

print(f"\n{passed}/{len(data['cases'])} passed")
release = passed >= 9 and not must_fail
print("Release bar (>= 9/10 and all must-pass cases): " + ("MET" if release else "NOT MET"))
sys.exit(0 if release else 1)
