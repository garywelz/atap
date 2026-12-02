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


def _premise_rich_encoding() -> dict:
    """A premise PM with an incoming and an outgoing edge (both with metadata), membership in two
    assumption scopes, and capsule membership plus a capsule input reference."""
    def node(i, role, **kw):
        return {"id": i, "role": role, "label": i, "statement": f"statement {i}", **kw}
    g = {
        "nodes": [node("Q", "premise", premise_subtype="axiom"), node("A1", "assumption"), node("A2", "assumption"),
                  node("PM", "premise", premise_subtype="definition", capsule_id="c1", notes="judgment call"),
                  node("K", "algorithm_capsule", capsule_id="c1"), node("S", "assertion"),
                  node("I1", "inference"), node("I2", "inference"), node("T", "conclusion")],
        "edges": [{"from": "Q", "to": "PM", "notes": "into the premise"},
                  {"from": "A1", "to": "K"}, {"from": "PM", "to": "K", "dependency_type": "OR", "notes": "alt"},
                  {"from": "A2", "to": "K", "dependency_type": "OR"}, {"from": "K", "to": "S"},
                  {"from": "S", "to": "I1"}, {"from": "A1", "to": "I1"}, {"from": "I1", "to": "I2"},
                  {"from": "A2", "to": "I2"}, {"from": "I2", "to": "T"}],
        "capsules": [{"capsule_id": "c1", "member_node_ids": ["PM", "K"], "inputs": ["PM", "A1"],
                      "outputs": ["S"], "description": "toy"}],
        "assumptions": [{"assumption_node_id": "A1", "scope_node_ids": ["K", "PM", "S"], "discharged_by_node_id": "I1"},
                        {"assumption_node_id": "A2", "scope_node_ids": ["PM", "K", "S", "I1"], "discharged_by_node_id": "I2"}],
    }
    return {"encoding_id": "toy.premise-rich", "argument_id": "toy.arg", "provenance": "new",
            "encoder": {"model_family": "t", "model": "t", "prompt_version": "t", "date": "2026-12-02"},
            "blind": True, "status": "example", "pi_informed_review": None, "blinded_independent_review": None,
            "graph": g}


class PremiseMoveTests(unittest.TestCase):
    """remove_premise then restore_premise must reproduce the graph EXACTLY (Codex review of PR #14)."""

    def _round_trip(self, record, node_id):
        before = copy.deepcopy(record)
        removed = moves.remove_premise(record, node_id, derived_id=f"rt.minus.{node_id}", created="2026-12-02")
        self.assertEqual(record, before)  # original untouched
        g = removed["graph"]
        self.assertNotIn(node_id, {n["id"] for n in g["nodes"]})
        self.assertFalse(any(node_id in (e["from"], e["to"]) for e in g["edges"]))
        self.assertFalse(any(node_id in a["scope_node_ids"] for a in g.get("assumptions", [])))
        self.assertFalse(any(node_id in c.get(f, []) for c in g.get("capsules", [])
                             for f in moves.CAPSULE_REF_FIELDS))
        self.assertEqual(gm.check_graph(g), [])
        restored = moves.restore_premise(removed, derived_id=f"rt.back.{node_id}", created="2026-12-02")
        # Full graph content, list order included: nodes with all fields, edges with metadata,
        # capsules and assumptions.
        self.assertEqual(restored["graph"], record["graph"])
        return removed

    def test_round_trip_induction_example(self):
        ex = example()
        enc_ = ex["encodings"][0]
        for pid in ("P1", "P2"):
            self._round_trip(enc_, pid)
        # Scope records still resolve against the restored graph.
        restored = moves.restore_premise(moves.remove_premise(enc_, "P2", derived_id="d", created="2026-12-02"),
                                         derived_id="b", created="2026-12-02")
        bundle = {"atlas_schema_version": "0.1.0", "record_type": "bundle",
                  "encodings": [dict(enc_, graph=restored["graph"])], "scopes": ex["scopes"]}
        self.assertEqual(gm.check_bundle(bundle), [])

    def test_round_trip_keeps_scope_membership_codex_case(self):
        # Codex's reproduction: P1 in scope [S1, S2, P1] must survive the round trip.
        enc_ = copy.deepcopy(example()["encodings"][0])
        enc_["graph"]["assumptions"][0]["scope_node_ids"].append("P1")
        self.assertEqual(gm.check_graph(enc_["graph"]), [])
        removed = self._round_trip(enc_, "P1")
        self.assertEqual(removed["transform"]["parameters"]["scope_memberships"],
                         [{"assumption_node_id": "A1", "position": 2}])

    def test_round_trip_hourglass(self):
        for pid in ("P1", "P2"):
            self._round_trip(enc("hourglass"), pid)

    def test_round_trip_edges_metadata_scopes_and_capsules(self):
        rec = _premise_rich_encoding()
        self.assertEqual(gm.check_graph(rec["graph"]), [])
        removed = self._round_trip(rec, "PM")
        p = removed["transform"]["parameters"]
        self.assertEqual(len(p["removed_edges"]), 2)  # one incoming, one outgoing, with metadata
        self.assertEqual(len(p["scope_memberships"]), 2)
        self.assertEqual(sorted((r["field"], r["position"]) for r in p["capsule_refs"]),
                         [("inputs", 0), ("member_node_ids", 0)])

    def test_round_trip_self_loop_inside_capsule_codex_case(self):
        # Codex final check of PR #14: a PM->PM edge inside the capsule. The original passes
        # check_graph; removal records the loop; restore must rebuild the graph exactly.
        rec = _premise_rich_encoding()
        loop = {"from": "PM", "to": "PM", "notes": "self-loop inside capsule c1"}
        rec["graph"]["edges"].insert(3, loop)
        self.assertEqual(gm.check_graph(rec["graph"]), [])
        removed = self._round_trip(rec, "PM")
        recorded = removed["transform"]["parameters"]["removed_edges"]
        self.assertIn({"index": 3, "edge": loop}, recorded)
        restored = moves.restore_premise(removed, derived_id="rt.loop.back", created="2026-12-02")
        self.assertEqual(restored["graph"]["edges"][3], loop)  # position and metadata

    def test_refuses_sole_capsule_member(self):
        rec = _premise_rich_encoding()
        rec["graph"]["capsules"][0]["member_node_ids"] = ["PM"]
        rec["graph"]["nodes"][4].pop("capsule_id")  # K no longer a member
        rec["graph"]["nodes"][4]["role"] = "assertion"
        with self.assertRaises(ValueError):
            moves.remove_premise(rec, "PM", derived_id="x")

    def test_restore_requires_a_removal_record(self):
        with self.assertRaises(ValueError):
            moves.restore_premise(moves.subdivide(enc("hourglass"), "W", "X", derived_id="d", created="2026-12-02"),
                                  derived_id="x")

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
