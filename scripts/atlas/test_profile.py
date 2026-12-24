"""Tests for scripts/atlas/atlas_profile.py (needs networkx; see requirements.txt).

Run: python -m pytest scripts/atlas
"""
from __future__ import annotations

import copy
import json
import random
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

try:
    import networkx  # noqa: F401
except ImportError:  # pragma: no cover
    raise unittest.SkipTest("networkx not installed; see scripts/atlas/requirements.txt")

import atlas_profile as P  # noqa: E402
import moves  # noqa: E402
import reference as ref  # noqa: E402

FIX = HERE / "fixtures"


def load(name: str) -> dict:
    return json.loads((FIX / f"{name}.json").read_text(encoding="utf-8"))


def prof(doc: dict, view: str = "labeled") -> dict:
    out = P.profile_document(doc)
    assert len(out) == 1, out
    return out[0]["views"][view]


def waist(doc: dict) -> dict:
    return prof(doc)["structure"]["waist"]


def strip(v: dict, *keys) -> dict:
    v = copy.deepcopy(v)
    for k in keys:
        v.pop(k, None)
    return v


class RequiredCases(unittest.TestCase):
    def test_hourglass_has_waist(self):
        w = waist(load("hourglass"))
        self.assertEqual(w["dominators_of_t"], ["W"])
        self.assertEqual(w["noncapsule_w1prime"], ["W"])
        c = w["candidates"][0]
        self.assertEqual((c["B"], c["C"], c["V"], c["position"]), (True, 2, 2, "interior"))

    def test_chain_has_no_waist(self):
        w = waist(load("chain"))
        self.assertEqual(w["dominators_of_t"], [])
        self.assertEqual(w["noncapsule_w1prime"] + w["capsule_w1prime"], [])

    def test_single_final_step_absorbed_waist_still_detected(self):
        s = prof(load("single_final_step"))["structure"]
        self.assertEqual(s["absorbed_into_t"], {"count": 1, "members": ["Z"], "roles": ["assertion"]})
        self.assertEqual(s["waist"]["noncapsule_w1prime"], ["W"])

    def test_late_entering_root_is_not_a_bypass(self):
        self.assertEqual(waist(load("late_root"))["noncapsule_w1prime"], ["W"])

    def test_derived_auxiliary_lemma_is_a_bypass_documented_limitation(self):
        # Documented limitation: L is fed only by a root, so it enters G_N at in-degree 0, is
        # joined to the super-source, and bypasses W. W no longer dominates t.
        w = waist(load("aux_lemma"))
        self.assertEqual(w["dominators_of_t"], [])
        self.assertIn("Derived auxiliary lemma", P.__doc__)

    def test_and_vs_or_identical_documented_limitation(self):
        a, b = prof(load("hourglass")), prof(load("hourglass_or"))
        self.assertEqual(b["limitations"]["dependency_types"], {"AND": 6, "OR": 2})
        self.assertEqual(strip(a, "limitations"), strip(b, "limitations"))
        self.assertIn("AND vs OR", P.__doc__)

    def test_two_dominators_in_sequence(self):
        w = waist(load("two_dominators"))
        self.assertEqual(w["dominators_of_t"], ["W2", "W1"])  # nearest first
        by = {c["node"]: c for c in w["candidates"]}
        self.assertEqual((by["W2"]["C"], by["W2"]["V"]), (2, 2))
        self.assertEqual(by["W1"]["V"], 1)  # every W1->t path passes through W2
        self.assertEqual(w["noncapsule_w1prime"], ["W2"])

    def test_at_most_one_w1prime_waist_per_target_on_every_fixture(self):
        for f in sorted(FIX.glob("*.json")):
            if f.stem == "legacy":
                continue
            w = waist(load(f.stem))
            self.assertLessEqual(len(w["noncapsule_w1prime"]) + len(w["capsule_w1prime"]), 1, f.stem)

    def test_capsule_boundary_blocks_contraction(self):
        s = prof(load("capsule_boundary"))["structure"]
        ids = {n["id"]: n for n in s["reduced_graph"]["nodes"]}
        self.assertIn("A", ids)  # A->capsule not contracted
        self.assertEqual(ids["capsule:c1"]["members"], ["K1", "K2"])
        self.assertIn(["capsule:c1", "T"], s["reduced_graph"]["edges"])  # capsule->t not contracted
        self.assertFalse(any(e.get("rule") == "series-contraction" for e in prof(load("capsule_boundary"))["provenance"]))
        self.assertEqual(s["waist"]["capsule_bottleneck"], ["capsule:c1"])

    def test_initial_construction_then_branching_is_initial_waist(self):
        w = waist(load("initial_branching"))
        self.assertEqual(w["noncapsule_w1prime"], ["Cn"])
        self.assertEqual(w["candidates"][0]["position"], "initial")

    def test_contraction_into_t_keeps_provenance(self):
        v = prof(load("single_final_step"))
        merges = [e for e in v["provenance"] if e.get("rule") == "series-contraction"]
        self.assertEqual(len(merges), 1)
        self.assertEqual((merges[0]["into"], merges[0]["absorbed_members"], merges[0]["absorbed_roles"]),
                         ("T", ["Z"], ["assertion"]))
        t_node = next(n for n in v["structure"]["reduced_graph"]["nodes"] if n["id"] == "T")
        self.assertEqual((t_node["members"], t_node["roles"]), (["T", "Z"], ["assertion", "conclusion"]))

    def test_redundant_transitive_edge_sensitivity_reported(self):
        v = prof(load("redundant_transitive"))
        self.assertEqual(v["structure"]["waist"]["noncapsule_w1prime"], [])
        tr = v["sensitivity"]["transitive_reduction"]
        self.assertEqual(tr["waist"]["noncapsule_w1prime"], ["W"])
        self.assertEqual(tr["edges_removed_by_transitive_reduction"], 1)
        self.assertAlmostEqual(tr["fraction_edges_removed_by_transitive_reduction"], 1 / 9)

    def test_parallel_relays_differ_by_labels_same_w1prime(self):
        a, b = prof(load("parallel_relays")), prof(load("parallel_relays_relabeled"))
        self.assertNotEqual(a["structure"]["reduced_graph"], b["structure"]["reduced_graph"])
        self.assertEqual(a["structure"]["waist"]["noncapsule_w1prime"], ["U"])
        self.assertEqual(a["structure"]["waist"]["noncapsule_w1prime"], b["structure"]["waist"]["noncapsule_w1prime"])
        strip_ids = lambda w: [{k: c[k] for k in ("node", "B", "C", "V", "w1prime", "position")} for c in w["candidates"]]
        self.assertEqual(strip_ids(a["structure"]["waist"]), strip_ids(b["structure"]["waist"]))

    def test_pure_subdivision_preserves_measures_of_original_vertices(self):
        # The L-004 proposition: subdivide a derived edge; after reduction every measure on the
        # original (protected) vertices is unchanged.
        for name, (u, v) in [("hourglass", ("W", "X")), ("hourglass", ("A", "W")), ("two_dominators", ("W1", "X")),
                             ("two_dominators", ("W2", "Y2")), ("initial_branching", ("Cn", "Y"))]:
            doc = load(name)
            enc = doc["encodings"][0]
            der = moves.subdivide(enc, u, v, new_id="S0", derived_id=f"{enc['encoding_id']}.sub", created="2026-11-30")
            doc2 = copy.deepcopy(doc)
            doc2["derived"] = [der]
            base = P.profile_document(doc)[0]["views"]["labeled"]["structure"]
            sub = [p for p in P.profile_document(doc2) if p["record_id"].endswith(".sub")][0]["views"]["labeled"]["structure"]
            originals = {n["id"] for n in enc["graph"]["nodes"]}
            def on_originals(w):
                return [{k: c[k] for k in ("node", "B", "C", "V", "w1prime", "position")}
                        for c in w["candidates"] if c["node"] in originals]
            self.assertEqual(on_originals(base["waist"]), on_originals(sub["waist"]), (name, u, v))
            self.assertEqual([d for d in base["waist"]["dominators_of_t"]],
                             [d for d in sub["waist"]["dominators_of_t"] if d in originals], (name, u, v))
            self.assertEqual(base["after_reduction"]["raw"]["nodes"], sub["after_reduction"]["raw"]["nodes"], (name, u, v))
            self.assertEqual(base["after_reduction"]["raw"]["edges"], sub["after_reduction"]["raw"]["edges"], (name, u, v))

    def test_reordered_input_identical_output(self):
        for name in ("hourglass", "two_dominators", "capsule_boundary", "single_final_step"):
            doc = load(name)
            shuffled = copy.deepcopy(doc)
            g = shuffled["encodings"][0]["graph"]
            rng = random.Random(7)
            rng.shuffle(g["nodes"])
            rng.shuffle(g["edges"])
            self.assertEqual(P.dumps(P.profile_document(doc)[0]), P.dumps(P.profile_document(shuffled)[0]), name)

    def test_unrelated_component_has_no_effect(self):
        a, b = prof(load("hourglass")), prof(load("unrelated_component"))
        self.assertEqual(b["dropped_not_ancestor_of_t"], {"count": 2, "roles": {"assertion": 1, "premise": 1}})
        drop2 = lambda v: [e for e in v["provenance"] if e["step"] != 2]
        self.assertEqual(drop2(a), drop2(b))
        self.assertEqual(strip(a, "dropped_not_ancestor_of_t", "provenance"), strip(b, "dropped_not_ancestor_of_t", "provenance"))

    def test_t_is_root_no_waist_with_status(self):
        w = waist(load("t_is_root"))
        self.assertTrue(w["status"].startswith("t is a structural root"))
        self.assertEqual(w["candidates"], [])

    def test_legacy_record_is_refused(self):
        with self.assertRaises(ValueError) as cm:
            P.profile_document(load("legacy"))
        self.assertIn("legacy", str(cm.exception))


class ReferenceAgreement(unittest.TestCase):
    """The slow exhaustive-path reference must agree with the networkx implementation on every
    toy graph, for every derived node: dominance in G_N, C and V, and original-W1 dominance."""

    def _graphs(self):
        for f in sorted(FIX.glob("*.json")):
            if f.stem == "legacy":
                continue
            doc = load(f.stem)
            for e in doc["encodings"]:
                for s in doc["scopes"]:
                    yield f.stem, e["graph"], s["target_node_id"]
        ex = json.loads((HERE / "examples" / "example_induction.json").read_text(encoding="utf-8"))
        yield "example_induction", ex["encodings"][0]["graph"], ex["scopes"][0]["target_node_id"]

    def test_agreement(self):
        checked = 0
        for name, graph, target in self._graphs():
            for tr in (False, True):
                p = P.prepare(graph, target, transitive_reduction=tr)
                G, t, roots = p.G, p.t, set(p.roots)
                if t in roots:
                    continue
                N = [x for x in G if x not in roots]
                GN = G.subgraph(N)
                gn_edges = list(GN.edges()) + [(P.SUPER, x) for x in N if GN.in_degree(x) == 0]
                adj_gn = ref.adjacency(gn_edges)
                full_edges = list(G.edges()) + [(P.SUPER, r) for r in roots]
                adj_full = ref.adjacency(full_edges)
                adj_red = ref.adjacency(G.edges())
                # dominance of t in G_N
                doms_ref = ref.dominators(adj_gn, P.SUPER, t)
                self.assertEqual(set(P.waist_measures(p)["dominators_of_t"]), doms_ref, (name, tr))
                # C and V for every derived node
                full = G.copy()
                full.add_edges_from((P.SUPER, r) for r in roots)
                for w in N:
                    if w == t:
                        continue
                    self.assertEqual(P.disjoint_paths(full, P.SUPER, w), ref.max_disjoint_paths(adj_full, P.SUPER, w), (name, tr, w, "C"))
                    self.assertEqual(P.disjoint_paths(G, w, t), ref.max_disjoint_paths(adj_red, w, t), (name, tr, w, "V"))
                    checked += 1
                # original W1 (no reduction)
                pw = P.prepare(graph, target, reduce=False)
                adj0 = ref.adjacency(list(pw.G0.edges()) + [(P.SUPER, r) for r in pw.roots])
                w1 = {d["node"] for d in P.original_w1(pw)["dominators_of_t"]}
                self.assertEqual(w1, ref.dominators(adj0, P.SUPER, pw.t), (name, tr, "W1"))
        self.assertGreater(checked, 50)


class PipelineAndViews(unittest.TestCase):
    def test_step4_condenses_cycle_with_warning(self):
        g = {"nodes": [{"id": i, "role": r, "label": i, "statement": i} for i, r in
                       [("P1", "premise"), ("A", "assertion"), ("B", "assertion"), ("T", "conclusion")]],
             "edges": [{"from": "P1", "to": "A"}, {"from": "A", "to": "B"}, {"from": "B", "to": "A"}, {"from": "B", "to": "T"}]}
        p = P.prepare(g, "T", validate=False)
        self.assertTrue(p.warnings and "proof level should be acyclic" in p.warnings[0])
        self.assertTrue(any(e["rule"] == "scc-condensation" for e in p.provenance))
        with self.assertRaises(ValueError):
            P.prepare(g, "T")  # validation rejects it in normal use

    def test_unlabeled_view_omits_only_role_measures(self):
        out = P.profile_document(load("two_dominators"))[0]["views"]
        lab, unl = out["labeled"], out["unlabeled"]
        self.assertIn("roles", lab)
        self.assertNotIn("roles", unl)
        self.assertEqual(set(lab["roles"]) - {"role_distribution_note", "role_transition_matrix_note"},
                         {"role_distribution", "role_transition_matrix", "premise_subtypes", "roots_by_role"})
        self.assertEqual(strip(lab, "roles"), unl)  # pipeline, capsule protection and waists identical

    def test_role_measures(self):
        r = prof(load("hourglass"))["roles"]
        self.assertEqual(r["role_distribution"]["source"], 0)
        self.assertEqual(len(r["role_transition_matrix"]), 8)
        self.assertEqual(r["role_transition_matrix"]["premise"]["assertion"], 2)
        self.assertEqual(r["role_transition_matrix"]["assertion"]["conclusion"], 2)
        self.assertEqual(r["premise_subtypes"]["axiom"], 2)
        self.assertEqual(r["roots_by_role"], {"premise": ["P1", "P2"]})

    def test_normalizations(self):
        s = prof(load("hourglass"))["structure"]["before_reduction"]
        raw, nrm = s["raw"], s["normalized"]
        self.assertEqual((raw["nodes"], raw["depth"]), (8, 4))
        self.assertAlmostEqual(nrm["depth"], 4 / 7)
        self.assertAlmostEqual(nrm["max_width"], raw["max_width"] / 8)
        self.assertEqual(len(nrm["width_by_level"]), raw["depth"] + 1)
        self.assertAlmostEqual(prof(load("hourglass"))["structure"]["fraction_nodes_removed_by_reduction"], 1 / 8)
        one = prof(load("t_is_root"))["structure"]["before_reduction"]["normalized"]
        self.assertEqual(one["depth"], 0.0)

    def test_assumption_measures_on_example(self):
        ex = json.loads((HERE / "examples" / "example_induction.json").read_text(encoding="utf-8"))
        v = P.profile_document(ex)[0]["views"]["labeled"]
        self.assertEqual(v["assumptions"], {"introduced": 1, "discharged": 1, "max_nesting_depth": 1})
        self.assertEqual(v["roles"]["roots_by_role"], {"assumption": ["A1"], "premise": ["P1", "P2"]})

    def test_output_carries_versions(self):
        out = P.profile_document(load("hourglass"))[0]
        self.assertEqual((out["pipeline_version"], out["source_encoding_id"], out["transform"], out["transform_version"]),
                         (P.PIPELINE_VERSION, "fixture.hourglass", None, None))
        doc = load("hourglass")
        doc["derived"] = [moves.subdivide(doc["encodings"][0], "W", "X", derived_id="d1", created="2026-11-30")]
        der = next(p for p in P.profile_document(doc) if p["record_id"] == "d1")
        self.assertEqual((der["source_encoding_id"], der["transform_version"]), ("fixture.hourglass", moves.MOVES_VERSION))


def _definition_toy() -> dict:
    """A toy bundle in which a definition premise D supplies the second converging input to W.
    R1 -> X -> W, D -> W, W -> Y1 -> T, W -> Y2 -> T. With D, W qualifies as a W1' waist (C = 2);
    without D, only R1 converges (C = 1)."""
    def node(i, role, **kw):
        return {"id": i, "role": role, "label": i, "statement": i, **kw}
    nodes = [node("R1", "premise", premise_subtype="background_fact"), node("D", "premise", premise_subtype="definition"),
             node("X", "assertion"), node("W", "assertion"), node("Y1", "assertion"), node("Y2", "assertion"),
             node("T", "conclusion")]
    edges = [("R1", "X"), ("X", "W"), ("D", "W"), ("W", "Y1"), ("W", "Y2"), ("Y1", "T"), ("Y2", "T")]
    enc = {"encoding_id": "toy.defpremise", "argument_id": "toy.arg", "provenance": "new",
           "encoder": {"model_family": "fixture", "model": "hand-built", "prompt_version": "n/a", "date": "2026-12-02"},
           "blind": True, "status": "example", "pi_informed_review": None, "blinded_independent_review": None,
           "graph": {"nodes": nodes, "edges": [{"from": a, "to": b} for a, b in edges], "capsules": [], "assumptions": []}}
    return {"atlas_schema_version": "0.1.0", "record_type": "bundle", "encodings": [enc],
            "scopes": [{"scope_id": "toy.defpremise.scope", "encoding_id": "toy.defpremise", "target_node_id": "T",
                        "target_kind": "conclusion", "description": "toy"}]}


class QualificationReport(unittest.TestCase):
    """For every W1' candidate the profile names the inputs that make it qualify (Gary, 2026-12-02)."""

    def test_hourglass_reports_c_inputs_and_v_first_nodes(self):
        c = waist(load("hourglass"))["candidates"][0]
        self.assertEqual(c["node"], "W")
        self.assertEqual(sorted((i["root"], i["entry"]) for i in c["C_inputs"]), [("P1", "A"), ("P2", "B")])
        self.assertEqual(sorted(c["V_first_nodes"]), ["T", "Y"])
        self.assertEqual((len(c["C_paths"]), len(c["V_paths"])), (c["C"], c["V"]))

    def test_reported_paths_are_real_and_disjoint(self):
        for f in sorted(FIX.glob("*.json")):
            if f.stem == "legacy":
                continue
            doc = load(f.stem)
            p = P.prepare(doc["encodings"][0]["graph"], doc["scopes"][0]["target_node_id"])
            for c in P.waist_measures(p)["candidates"]:
                for paths, end in ((c["C_paths"], c["node"]), (c["V_paths"], p.t)):
                    inner = set()
                    for path in paths:
                        self.assertEqual(path[-1], end, f.stem)
                        for a, b in zip(path, path[1:]):
                            self.assertTrue(p.G.has_edge(a, b), (f.stem, a, b))
                        mid = set(path[1:-1])
                        self.assertFalse(inner & mid, (f.stem, "paths share an internal vertex"))
                        inner |= mid
                # C paths may share no root either (roots are internal to super-source paths)
                roots = [cp[0] for cp in c["C_paths"]]
                self.assertEqual(len(roots), len(set(roots)), f.stem)

    def test_removing_definition_premise_flips_w1prime_and_report_names_cause(self):
        doc = _definition_toy()
        base = P.profile_document(doc)[0]["views"]["labeled"]["structure"]["waist"]
        (cand,) = [c for c in base["candidates"] if "W" in c["members"]]
        self.assertTrue(cand["w1prime"])
        self.assertEqual(cand["C"], 2)
        self.assertEqual(sorted(i["root"] for i in cand["C_inputs"]), ["D", "R1"])
        self.assertIn({"root": "D", "entry": cand["node"], "root_roles": ["premise"]}, cand["C_inputs"])
        # paired check: same graph without the definition premise, through the real pipeline
        der = moves.remove_premise(doc["encodings"][0], "D", derived_id="toy.defpremise.minusD", created="2026-12-02")
        doc2 = copy.deepcopy(doc)
        doc2["derived"] = [der]
        out = {p["record_id"]: p for p in P.profile_document(doc2)}
        paired = out["toy.defpremise.minusD"]["views"]["labeled"]["structure"]["waist"]
        (cand2,) = [c for c in paired["candidates"] if "W" in c["members"]]
        self.assertFalse(cand2["w1prime"])
        self.assertEqual(cand2["C"], 1)
        self.assertEqual([i["root"] for i in cand2["C_inputs"]], ["R1"])  # D, the cause, is gone
        self.assertEqual(paired["noncapsule_w1prime"], [])


class AssumptionsAreRoots(unittest.TestCase):
    """Pipeline 0.2.0: an edge into an assumption node is ignored and recorded (Gary, 2026-12-24, L-020)."""

    def _toy(self):
        def node(i, role, **kw):
            return {"id": i, "role": role, "label": i, "statement": i, **kw}
        nodes = [node("D1", "premise", premise_subtype="definition"), node("D2", "premise", premise_subtype="definition"),
                 node("A", "assumption"), node("X", "assertion"), node("Y1", "assertion"), node("Y2", "assertion"),
                 node("K", "contradiction"), node("T", "conclusion")]
        edges = [("D1", "A"), ("A", "X"), ("D2", "X"), ("X", "Y1"), ("X", "Y2"), ("Y1", "K"), ("Y2", "K"),
                 ("K", "T"), ("A", "T")]
        enc = {"encoding_id": "toy.intoassumption", "argument_id": "toy.arg", "provenance": "new",
               "encoder": {"model_family": "fixture", "model": "hand-built", "prompt_version": "n/a", "date": "2026-12-24"},
               "blind": True, "status": "example", "pi_informed_review": None, "blinded_independent_review": None,
               "graph": {"nodes": nodes, "edges": [{"from": a, "to": b} for a, b in edges], "capsules": [],
                         "assumptions": [{"assumption_node_id": "A", "scope_node_ids": ["X", "Y1", "Y2", "K"],
                                          "discharged_by_node_id": "T"}]}}
        return {"atlas_schema_version": "0.1.0", "record_type": "bundle", "encodings": [enc],
                "scopes": [{"scope_id": "toy.intoassumption.scope", "encoding_id": "toy.intoassumption",
                            "target_node_id": "T", "target_kind": "conclusion", "description": "toy"}]}

    def test_edge_into_assumption_is_ignored_and_recorded(self):
        doc = self._toy()
        p = P.prepare(doc["encodings"][0]["graph"], "T")
        self.assertIn("A", p.roots)
        self.assertNotIn(("D1", "A"), set(p.G0.edges()))
        self.assertIn({"step": "1b", "rule": "edge-into-assumption-ignored", "removed_edge": ["D1", "A"]}, p.provenance)
        # D1 feeds only the assumption, so it is no longer an ancestor of t and step 2 drops it
        self.assertIn("D1", p.dropped)

    def test_assumption_as_root_moves_the_waist_to_where_it_meets_a_definition(self):
        w = waist(self._toy())
        self.assertEqual(w["noncapsule_w1prime"], ["X"])
        (c,) = [c for c in w["candidates"] if c["node"] == "X"]
        self.assertEqual((c["C"], c["V"]), (2, 2))
        self.assertEqual(sorted(i["root"] for i in c["C_inputs"]), ["A", "D2"])

    def test_ignored_edge_is_absent_from_every_measure_even_when_its_source_survives(self):
        # D1 feeds the assumption A and also X, so D1 stays an ancestor of t after step 1b.
        doc = self._toy()
        doc["encodings"][0]["graph"]["edges"].append({"from": "D1", "to": "X"})
        prof_ = P.profile_document(doc)[0]["views"]["labeled"]
        self.assertEqual(prof_["ignored_edges_into_assumptions"]["edges"], [["D1", "A"]])
        self.assertEqual(prof_["roles"]["role_transition_matrix"]["premise"]["assumption"], 0)
        self.assertEqual(prof_["input_size"]["edges"], 9)  # 10 edges in the toy, minus the ignored one
        self.assertEqual(sum(prof_["limitations"]["dependency_types"].values()), 9)

    def test_several_ignored_edges_and_a_case_split_with_a_nested_assumption(self):
        def node(i, role, **kw):
            return {"id": i, "role": role, "label": i, "statement": i, **kw}
        nodes = [node("O", "construction"), node("S", "assertion"), node("A1", "assumption"), node("R1", "assertion"),
                 node("A2", "assumption"), node("B", "assumption"), node("K", "contradiction"), node("I", "inference"),
                 node("R2", "assertion"), node("T", "conclusion")]
        edges = [("O", "S"), ("O", "A1"), ("O", "A2"), ("O", "B"), ("A1", "R1"), ("A2", "B"), ("B", "K"),
                 ("A2", "K"), ("K", "I"), ("B", "I"), ("I", "R2"), ("A2", "R2"),
                 ("S", "T"), ("A1", "T"), ("R1", "T"), ("A2", "T"), ("R2", "T")]
        enc = {"encoding_id": "toy.cases", "argument_id": "toy.arg", "provenance": "new",
               "encoder": {"model_family": "fixture", "model": "hand-built", "prompt_version": "n/a", "date": "2026-12-24"},
               "blind": True, "status": "example", "pi_informed_review": None, "blinded_independent_review": None,
               "graph": {"nodes": nodes, "edges": [{"from": a, "to": b} for a, b in edges], "capsules": [],
                         "assumptions": [{"assumption_node_id": "A1", "scope_node_ids": ["R1"], "discharged_by_node_id": "T"},
                                         {"assumption_node_id": "A2", "scope_node_ids": ["B", "K", "I", "R2"],
                                          "discharged_by_node_id": "T"},
                                         {"assumption_node_id": "B", "scope_node_ids": ["K"], "discharged_by_node_id": "I"}]}}
        doc = {"atlas_schema_version": "0.1.0", "record_type": "bundle", "encodings": [enc],
               "scopes": [{"scope_id": "toy.cases.scope", "encoding_id": "toy.cases", "target_node_id": "T",
                           "target_kind": "conclusion", "description": "toy"}]}
        p = P.prepare(enc["graph"], "T")
        ignored = sorted(pr["removed_edge"] for pr in p.provenance if pr.get("rule") == "edge-into-assumption-ignored")
        self.assertEqual(ignored, [["A2", "B"], ["O", "A1"], ["O", "A2"], ["O", "B"]])
        self.assertTrue({"A1", "A2", "B", "O"} <= set(p.roots))
        # The case assumptions reach T directly, so no derived step dominates T: no top-level waist.
        self.assertEqual(waist(doc)["noncapsule_w1prime"], [])


class LocalWaistProfile(unittest.TestCase):
    """Exploratory local waist profile (Gary, 2026-11-30)."""

    def test_induction_no_binding_waist_but_local_waist_at_step(self):
        v = prof(load("induction_local_waist"))
        self.assertEqual(v["structure"]["waist"]["dominators_of_t"], [])  # binding: none
        self.assertEqual(v["structure"]["waist"]["noncapsule_w1prime"], [])
        local = v["exploratory"]["local_waist_profile"]
        by = {w["node"]: w for w in local["waists"]}
        self.assertIn("W", by)
        self.assertIn("I1", by["W"]["targets"])  # the inductive step's conclusion
        self.assertNotIn("T", by["W"]["targets"])
        self.assertEqual(local["count"], len(local["waists"]))

    def test_local_and_binding_agree_on_hourglass(self):
        v = prof(load("hourglass"))
        local = v["exploratory"]["local_waist_profile"]
        self.assertEqual([w["node"] for w in local["waists"]], v["structure"]["waist"]["noncapsule_w1prime"])
        self.assertEqual(local["waists"][0]["targets"], ["T"])
        self.assertEqual(local["targets_analyzed"], 6)  # derived nodes A, B, W, X, Y, T

    def test_local_profile_never_changes_binding_result(self):
        for f in sorted(FIX.glob("*.json")):
            if f.stem == "legacy":
                continue
            doc = load(f.stem)
            g = doc["encodings"][0]["graph"]
            t = doc["scopes"][0]["target_node_id"]
            p = P.prepare(g, t)
            before = P.waist_measures(p)
            P.local_waist_profile(p)
            self.assertEqual(before, P.waist_measures(p), f.stem)

    def test_derived_without_source_is_refused(self):
        doc = load("hourglass")
        der = moves.subdivide(doc["encodings"][0], "W", "X", derived_id="d1", created="2026-11-30")
        bare = {"atlas_schema_version": "0.1.0", "record_type": "bundle", "derived": [der], "scopes": doc["scopes"]}
        with self.assertRaises(ValueError):
            P.profile_document(bare)

    def test_cli_fails_when_nothing_profiled(self):
        import contextlib
        import io
        import tempfile
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stderr(io.StringIO()) as err:
            rc = P.main([str(FIX / "hourglass.json"), "--scope", "no.such.scope", "--out-dir", d])
            self.assertEqual(rc, 1)
            self.assertEqual(list(Path(d).glob("*.json")), [])
        self.assertIn("nothing profiled", err.getvalue())

    def test_missing_target_in_derived_record_warns(self):
        import contextlib
        import io
        doc = load("hourglass")
        spec = {"nodes": [{"id": "T2", "role": "conclusion", "label": "t2", "statement": "t2"}],
                "edges": [{"from": "X", "to": "T2"}, {"from": "Y", "to": "T2"}], "output": "T2"}
        doc["derived"] = [moves.expand_lemma(doc["encodings"][0], "T", spec, derived_id="d1", created="2026-11-30")]
        with contextlib.redirect_stderr(io.StringIO()) as err:
            out = P.profile_document(doc)
        self.assertEqual([p["record_id"] for p in out], ["fixture.hourglass"])
        self.assertIn("skipped for 'd1'", err.getvalue())

    def test_dry_run_inputs_are_refused(self):
        import contextlib
        import io
        import shutil
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            dry = Path(d) / "data" / "atlas" / "raw" / "dry-runs"
            dry.mkdir(parents=True)
            f = dry / "rehearsal.json"
            shutil.copyfile(FIX / "hourglass.json", f)  # a perfectly valid bundle, but a dry run
            out = Path(d) / "profiles"
            with contextlib.redirect_stderr(io.StringIO()) as err:
                rc = P.main([str(f), "--out-dir", str(out)])
            self.assertEqual(rc, 1)
            self.assertIn("refused", err.getvalue())
            self.assertIn("not atlas data", err.getvalue())
            self.assertFalse(out.exists())
        # the real dry-run file in the repo is refused too
        real = HERE.parents[1] / "data" / "atlas" / "raw" / "dry-runs" / "2026-12-02-sqrt2-claude-incognito.md"
        self.assertTrue(P.is_dry_run_path(real))
        self.assertFalse(P.is_dry_run_path(FIX / "hourglass.json"))

    def test_cli_writes_profile(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            rc = P.main([str(FIX / "hourglass.json"), "--out-dir", d])
            self.assertEqual(rc, 0)
            files = list(Path(d).glob("*.json"))
            self.assertEqual([f.name for f in files], ["fixture.hourglass__fixture.hourglass.scope.json"])


if __name__ == "__main__":
    unittest.main()
