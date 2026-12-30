"""Checks for atap_export 0.1.1 outputs. Called by run_tests.sh with the output folder and the
exit code of the non-theorem export."""
import json, sys
out, rc = sys.argv[1], int(sys.argv[2])
fails = []
def check(cond, msg):
    if not cond: fails.append(msg)

d = json.load(open(f"{out}/uses_axiom.json"))
nodes = {n["label"].split(".")[-1]: n for n in d["encodings"][0]["graph"]["nodes"]}
check(nodes["uses_axiom"]["role"] == "conclusion", "target is the conclusion")
check(nodes["double_eq"]["role"] == "assertion", "in-cut theorem is an assertion")
check(nodes["local_axiom"].get("premise_subtype") == "axiom", "in-cut axiom is typed axiom")
check(nodes["double"].get("premise_subtype") == "definition", "in-cut definition is typed definition")
check(d["encodings"][0]["blind"] is False, "blind is the operator's value")

check(rc == 2, "a non-theorem target is refused (exit code 2)")
check("not a theorem" in open(f"{out}/double.err").read(), "refusal says the target is not a theorem")

t = json.load(open(f"{out}/two.json"))
labels = {n["label"] for n in t["encodings"][0]["graph"]["nodes"]}
m = {x["name"]: x for x in json.load(open(f"{out}/m3.json"))["dropped"]}
check("AtapExport.Examples.sq_le_one" in labels, "retained: a cited theorem in the cut")
check("Nat.mul_le_mul" in labels, "retained: an imported theorem")
check("List.cons" in labels, "retained (0.1.1 baseline): a constant from omega's internals")
check("Eq" in m and m["Eq"]["reason"].startswith("infraRoots"), "dropped with reason: Eq")
check(not any(l.startswith("inst") for l in labels), "no instance name is drawn")
check(all(x["origins"] and set(x["origins"]) <= {"type", "proof term"} for x in m.values()),
      "every dropped name has an origin")

if fails:
    print("FAIL:\n  " + "\n  ".join(fails)); sys.exit(1)
print("all exporter checks passed")
