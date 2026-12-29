"""Score one test-set record by pre-registration §4-§5 (pipeline 0.2.0 + moves.remove_premise).
Usage: python3 -I score_w1p.py ATAP_REPO RECORD.json OUT.json CREATED
CREATED is the date (YYYY-MM-DD) recorded on the derived records made by moves.remove_premise,
the date the transform is run."""
import copy, hashlib, json, platform, sys, importlib.metadata as md
repo, rec_path, out_path, created = sys.argv[1:5]
sys.path.insert(0, f"{repo}/scripts/atlas")
import atlas_profile as ap, moves, networkx
BLOBS = {"docs/atlas/ENCODER_PACKET.md": "caec21490eafac139e01f5d452712ba0563f2a15",
 "docs/atlas/ENCODING_PROTOCOL.md": "54431c4861f66a77b88f31a3a31782757cca45cb",
 "docs/atlas/OPERATOR_GUIDE.md": "ae40893ccc6bfe01108f4f2670ef744b4e0d353f",
 "docs/atlas/schema/atlas.schema.json": "2faee5575253310907e249a9f26015c8dfd1c5ca",
 "scripts/atlas/atlas_profile.py": "39a5da2c6b5744c2d403ef234a67560c64ebe01e",
 "scripts/atlas/moves.py": "3ad8ddb675941e50bc077af6356d5de2dd1ccf29",
 "scripts/atlas/gen_mermaid.py": "5068fcbfde117edb06620b6207997da5c189c962"}
def blob(p):
    b = open(f"{repo}/{p}", "rb").read(); return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
used = {p: blob(p) for p in BLOBS}
assert used == BLOBS, used
doc = json.load(open(rec_path, encoding="utf-8"))
enc = doc["encodings"][0]; scope = doc["scopes"][0]
def summ(prof):
    w = prof["views"]["labeled"]["structure"]["waist"]
    q = [c for c in w["candidates"] if c["w1prime"]]
    return {"waist": bool(q), "status": w["status"],
            "node": q[0]["node"] if q else None, "members": q[0]["members"] if q else None,
            "C": q[0]["C"] if q else None, "V": q[0]["V"] if q else None,
            "capsule": q[0]["capsule"] if q else None,
            "candidates": [{k: c[k] for k in ("node", "members", "C", "V", "w1prime", "capsule")} for c in w["candidates"]]}
def profile(derived=None):
    d = copy.deepcopy(doc)
    if derived: d["derived"] = [derived]
    profs = ap.profile_document(d)
    rid = derived["derived_id"] if derived else enc["encoding_id"]
    m = [p for p in profs if p["record_id"] == rid and p["scope_id"] == scope["scope_id"]]
    assert len(m) == 1; return m[0]
out = {"record": rec_path, "encoding_id": enc["encoding_id"], "scope_id": scope["scope_id"],
       "environment": {"blobs_used": used, "pipeline_version": ap.PIPELINE_VERSION, "moves_version": moves.MOVES_VERSION,
                       "python": platform.python_version(), "networkx": networkx.__version__,
                       "jsonschema": md.version("jsonschema")}}
base = profile(); out["primary"] = summ(base)
out["primary_sensitivity"] = {"transitive_reduction_waist": base["views"]["labeled"]["sensitivity"]["transitive_reduction"]["waist"]["noncapsule_w1prime"] + base["views"]["labeled"]["sensitivity"]["transitive_reduction"]["waist"]["capsule_w1prime"],
                              "original_w1": base["views"]["labeled"]["sensitivity"]["original_w1"]}
defs = sorted(n["id"] for n in enc["graph"]["nodes"] if n.get("premise_subtype") == "definition")
out["definition_premises"] = defs
if not defs:
    out["without_definitions"] = {"result": "repeats primary (no definition premise)", **out["primary"]}
else:
    try:
        rec = enc
        for i, nid in enumerate(defs):
            rec = moves.remove_premise(rec, nid, derived_id=f"{enc['encoding_id']}.nodefs{i+1}", created=created)
        out["without_definitions"] = {"chain": defs, **summ(profile(rec))}
    except Exception as e:
        out["without_definitions"] = {"result": "not computable", "reason": repr(e)}
out["single_removals"] = {}
for nid in defs:
    try:
        r = moves.remove_premise(enc, nid, derived_id=f"{enc['encoding_id']}.minus-{nid}", created=created)
        s = summ(profile(r)); out["single_removals"][nid] = {**s, "flips_primary": s["waist"] != out["primary"]["waist"]}
    except Exception as e:
        out["single_removals"][nid] = {"result": "not computable", "reason": repr(e)}
out["full_profile_primary"] = base
json.dump(out, open(out_path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(json.dumps({k: out[k] for k in ("encoding_id", "primary", "definition_premises", "without_definitions", "single_removals")}, indent=1, ensure_ascii=False)[:4000])
