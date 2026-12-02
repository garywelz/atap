"""Tests for scripts/atlas/moves.py. Run: python -m pytest scripts/atlas"""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import gen_mermaid as gm  # noqa: E402
import moves  # noqa: E402

FIX = HERE / "fixtures"


def enc(name: str) -> dict:
    return json.loads((FIX / f"{name}.json").read_text(encoding="utf-8"))["encodings"][0]


def example() -> dict:
    return json.loads((HERE / "examples" / "example_induction.json").read_text(encoding="utf-8"))


def as_bundle(source: dict, derived: dict) -> dict:
    return {"atlas_schema_version": "0.1.0", "record_type": "bundle", "encodings": [source], "derived": [derived]}


class SubdivideTests(unittest.TestCase):
    def test_creates_derived_record_and_leaves_original_untouched(self):
        e = enc("hourglass")
        before = copy.deepcopy(e)
        d = moves.subdivide(e, "W", "X", derived_id="hg.sub", created="2026-11-30")
        self.assertEqual(e, before)
        self.assertEqual((d["source_encoding_id"], d["transform"]["name"], d["transform"]["version"]),
                         ("fixture.hourglass", "subdivide", moves.MOVES_VERSION))
        edges = {(x["from"], x["to"]) for x in d["graph"]["edges"]}
        self.assertNotIn(("W", "X"), edges)
        self.assertTrue({("W", "W.sub.X"), ("W.sub.X", "X")} <= edges)
        self.assertEqual(gm.check_bundle(as_bundle(e, d)), [])
        self.assertEqual(gm.schema_errors(as_bundle(e, d)), [])

    def test_refuses_non_derived_edge(self):
        with self.assertRaises(ValueError):
            moves.subdivide(enc("hourglass"), "P1", "A", derived_id="x")

    def test_refuses_edge_inside_capsule(self):
        with self.assertRaises(ValueError):
            moves.subdivide(enc("capsule_boundary"), "K1", "K2", derived_id="x")

    def test_subdivision_inside_assumption_scope_stays_valid(self):
        ex = example()
        e = ex["encodings"][0]
        d = moves.subdivide(e, "S1", "S2", new_id="S1b", derived_id="ex.sub", created="2026-11-30")
        self.assertIn("S1b", d["graph"]["assumptions"][0]["scope_node_ids"])
        self.assertEqual(gm.check_graph(d["graph"]), [])
        # downstream of the discharge: not added to the scope
        d2 = moves.subdivide(e, "I1", "C1", new_id="I1b", derived_id="ex.sub2", created="2026-11-30")
        self.assertNotIn("I1b", d2["graph"]["assumptions"][0]["scope_node_ids"])
        self.assertEqual(gm.check_graph(d2["graph"]), [])

    def test_refuses_legacy(self):
        leg = json.loads((FIX / "legacy.json").read_text(encoding="utf-8"))["encodings"][0]
        with self.assertRaises(ValueError):
            moves.subdivide(leg, "A", "B", derived_id="x")

    def test_or_stays_on_the_edge_into_v(self):
        d = moves.subdivide(enc("hourglass_or"), "X", "T", new_id="S0", derived_id="x", created="2026-11-30")
        by = {(e["from"], e["to"]): e for e in d["graph"]["edges"]}
        self.assertEqual(by[("S0", "T")].get("dependency_type"), "OR")
        self.assertNotIn("dependency_type", by[("X", "S0")])

    def test_chains_on_derived_record(self):
        d1 = moves.subdivide(enc("hourglass"), "W", "X", derived_id="d1", created="2026-11-30")
        d2 = moves.subdivide(d1, "W", "Y", derived_id="d2", created="2026-11-30")
        self.assertEqual(d2["source_encoding_id"], "fixture.hourglass")
        self.assertEqual(d2["transform"]["parameters"]["applied_to_derived"], "d1")


class TransitiveEdgeTests(unittest.TestCase):
    def test_adds_transitive_edge(self):
        d = moves.add_transitive_edge(enc("hourglass"), "A", "T", derived_id="hg.tr", created="2026-11-30")
        self.assertIn({"from": "A", "to": "T"}, d["graph"]["edges"])
        self.assertEqual(gm.check_graph(d["graph"]), [])

    def test_refuses_existing_or_unreachable(self):
        with self.assertRaises(ValueError):
            moves.add_transitive_edge(enc("hourglass"), "W", "X", derived_id="x")  # exists
        with self.assertRaises(ValueError):
            moves.add_transitive_edge(enc("hourglass"), "X", "Y", derived_id="x")  # no path


class PremiseMoveTests(unittest.TestCase):
    def test_remove_then_add_restores_the_graph(self):
        e = enc("hourglass")
        before = copy.deepcopy(e)
        d = moves.remove_premise(e, "P1", derived_id="hg.minusP1", created="2026-12-02")
        self.assertEqual(e, before)  # original untouched
        self.assertNotIn("P1", {n["id"] for n in d["graph"]["nodes"]})
        self.assertFalse(any("P1" in (x["from"], x["to"]) for x in d["graph"]["edges"]))
        self.assertEqual(gm.check_graph(d["graph"]), [])
        params = d["transform"]["parameters"]
        back = moves.add_premise(d, params["removed_node"], params["removed_edges"], derived_id="hg.back",
                                 created="2026-12-02")
        key = lambda g: (sorted(json.dumps(n, sort_keys=True) for n in g["nodes"]),
                         sorted((x["from"], x["to"]) for x in g["edges"]))
        self.assertEqual(key(back["graph"]), key(e["graph"]))
        self.assertEqual(back["source_encoding_id"], "fixture.hourglass")

    def test_refuses_non_premise_and_unknown(self):
        with self.assertRaises(ValueError):
            moves.remove_premise(enc("hourglass"), "W", derived_id="x")
        with self.assertRaises(ValueError):
            moves.remove_premise(enc("hourglass"), "nope", derived_id="x")

    def test_add_premise_validates(self):
        e = enc("hourglass")
        with self.assertRaises(ValueError):
            moves.add_premise(e, {"id": "P1", "role": "premise", "label": "x", "statement": "x"}, [], derived_id="x")
        with self.assertRaises(ValueError):
            moves.add_premise(e, {"id": "Q", "role": "assertion", "label": "x", "statement": "x"}, [], derived_id="x")


class LemmaExpansionStubTests(unittest.TestCase):
    def test_manual_expansion_splices_and_validates(self):
        spec = {"nodes": [{"id": "W.a", "role": "assertion", "label": "first half", "statement": "first half"},
                          {"id": "W.b", "role": "assertion", "label": "second half", "statement": "second half"}],
                "edges": [{"from": "A", "to": "W.a"}, {"from": "B", "to": "W.a"}, {"from": "W.a", "to": "W.b"}],
                "output": "W.b", "note": "toy expansion"}
        d = moves.expand_lemma(enc("hourglass"), "W", spec, derived_id="hg.exp", created="2026-11-30")
        ids = {n["id"] for n in d["graph"]["nodes"]}
        self.assertNotIn("W", ids)
        edges = {(x["from"], x["to"]) for x in d["graph"]["edges"]}
        self.assertTrue({("W.b", "X"), ("W.b", "Y")} <= edges)
        self.assertEqual(gm.check_graph(d["graph"]), [])

    def test_repeated_edge_is_deduplicated(self):
        spec = {"nodes": [{"id": "W.a", "role": "assertion", "label": "a", "statement": "a"}],
                "edges": [{"from": "A", "to": "W.a"}, {"from": "B", "to": "W.a"}, {"from": "W.a", "to": "X"}],
                "output": "W.a"}
        d = moves.expand_lemma(enc("hourglass"), "W", spec, derived_id="x", created="2026-11-30")
        pairs = [(e["from"], e["to"]) for e in d["graph"]["edges"]]
        self.assertEqual(len(pairs), len(set(pairs)))
        self.assertIn(("W.a", "X"), pairs)

    def test_output_may_reuse_the_expanded_id(self):
        spec = {"nodes": [{"id": "W.a", "role": "assertion", "label": "a", "statement": "a"},
                          {"id": "W", "role": "assertion", "label": "w", "statement": "w"}],
                "edges": [{"from": "A", "to": "W.a"}, {"from": "B", "to": "W.a"}, {"from": "W.a", "to": "W"}],
                "output": "W"}
        d = moves.expand_lemma(enc("hourglass"), "W", spec, derived_id="x", created="2026-11-30")
        self.assertIn("W", {n["id"] for n in d["graph"]["nodes"]})
        self.assertEqual(gm.check_graph(d["graph"]), [])

    def test_clash_message_names_only_real_clashes(self):
        spec = {"nodes": [{"id": "W", "role": "assertion", "label": "w", "statement": "w"},
                          {"id": "X", "role": "assertion", "label": "x", "statement": "x"}],
                "edges": [], "output": "W"}
        with self.assertRaises(ValueError) as cm:
            moves.expand_lemma(enc("hourglass"), "W", spec, derived_id="x")
        self.assertIn("['X']", str(cm.exception))

    def test_bad_spec_refused(self):
        with self.assertRaises(ValueError):
            moves.expand_lemma(enc("hourglass"), "W", {"nodes": [], "edges": [], "output": "nope"}, derived_id="x")
        with self.assertRaises(ValueError):
            moves.expand_lemma(example()["encodings"][0], "I1",
                               {"nodes": [{"id": "Z", "role": "assertion", "label": "z", "statement": "z"}],
                                "edges": [], "output": "Z"}, derived_id="x")


if __name__ == "__main__":
    unittest.main()
