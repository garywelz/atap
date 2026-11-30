"""Tests for scripts/atlas/gen_mermaid.py. Run: python -m pytest scripts/atlas  (or python -m unittest)."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import gen_mermaid as gm  # noqa: E402

EXAMPLE = json.loads((HERE / "examples" / "example_induction.json").read_text(encoding="utf-8"))

try:
    import jsonschema  # noqa: F401

    HAVE_JSONSCHEMA = True
except ImportError:
    HAVE_JSONSCHEMA = False


def example_graph() -> dict:
    return copy.deepcopy(EXAMPLE["encodings"][0]["graph"])


def node(nid, role, **kw):
    return {"id": nid, "role": role, "label": nid, "statement": nid, **kw}


def edge(a, b, **kw):
    return {"from": a, "to": b, **kw}


class ExampleTests(unittest.TestCase):
    def test_example_passes_checks(self):
        self.assertEqual(gm.check_bundle(EXAMPLE), [])

    def test_example_renders(self):
        text = gm.render_document(EXAMPLE)
        self.assertIn("flowchart TD", text)
        self.assertIn('n_A1(["Assumption: hypothesis P(n)"])', text)
        self.assertIn('n_P1[/"Premise (axiom): induction principle"/]', text)
        self.assertIn("n_S2 --> n_I1", text)
        self.assertIn("class n_C1 conclusion", text)
        self.assertNotIn("Source", text)

    @unittest.skipUnless(HAVE_JSONSCHEMA, "jsonschema not installed")
    def test_example_matches_schema(self):
        self.assertEqual(gm.schema_errors(EXAMPLE), [])


class AcyclicityTests(unittest.TestCase):
    def test_induction_back_edge_rejected(self):
        g = example_graph()
        g["edges"].append(edge("S2", "A1"))  # the manuscript's section 4.2 back-edge
        self.assertTrue(any("proof-level cycle" in e for e in gm.check_graph(g)))

    def test_cycle_inside_member_capsule_allowed(self):
        g = {
            "nodes": [
                node("IN", "construction"),
                node("K1", "algorithm_capsule", capsule_id="cap"),
                node("K2", "construction", capsule_id="cap"),
                node("OUT", "assertion"),
            ],
            "edges": [edge("IN", "K1"), edge("K1", "K2"), edge("K2", "K1"), edge("K2", "OUT")],
            "capsules": [{"capsule_id": "cap", "member_node_ids": ["K1", "K2"], "inputs": ["IN"], "outputs": ["OUT"]}],
        }
        self.assertEqual(gm.check_graph(g), [])
        text = gm.render(g)
        self.assertIn('subgraph cap_cap["Algorithm capsule: cap"]', text)

    def test_cycle_through_capsule_boundary_rejected(self):
        g = {
            "nodes": [
                node("IN", "construction"),
                node("K1", "algorithm_capsule", capsule_id="cap"),
                node("OUT", "assertion"),
            ],
            "edges": [edge("IN", "K1"), edge("K1", "OUT"), edge("OUT", "IN")],
            "capsules": [{"capsule_id": "cap", "member_node_ids": ["K1"], "inputs": [], "outputs": []}],
        }
        self.assertTrue(any("proof-level cycle" in e for e in gm.check_graph(g)))

    def test_nested_internal_graph_form_rejected(self):
        g = {
            "nodes": [node("K", "algorithm_capsule", capsule_id="loop")],
            "edges": [],
            "capsules": [{"capsule_id": "loop", "member_node_ids": ["K"],
                          "internal_graph": {"nodes": [], "edges": []}, "inputs": [], "outputs": []}],
        }
        self.assertTrue(any("reserved and not accepted" in e for e in gm.check_graph(g)))

    @unittest.skipUnless(HAVE_JSONSCHEMA, "jsonschema not installed")
    def test_schema_rejects_nested_internal_graph_form(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["encodings"][0]["graph"]["capsules"] = [
            {"capsule_id": "loop", "internal_graph": {"nodes": [], "edges": []}, "inputs": [], "outputs": []}
        ]
        self.assertNotEqual(gm.schema_errors(doc), [])

    def test_capsule_role_node_needs_capsule(self):
        g = {"nodes": [node("K", "algorithm_capsule")], "edges": []}
        self.assertTrue(any("must belong to a capsule record" in e for e in gm.check_graph(g)))

    def test_node_with_capsule_id_must_be_listed_member(self):
        g = {
            "nodes": [node("K1", "algorithm_capsule", capsule_id="cap"), node("K2", "construction", capsule_id="cap")],
            "edges": [edge("K1", "K2")],
            "capsules": [{"capsule_id": "cap", "member_node_ids": ["K1"], "inputs": [], "outputs": []}],
        }
        self.assertTrue(any("not listed as a member" in e for e in gm.check_graph(g)))


class RoleAndReferenceTests(unittest.TestCase):
    def test_source_node_rejected(self):
        g = example_graph()
        g["nodes"].append(node("T", "source"))
        self.assertTrue(any("Source is theorem metadata" in e for e in gm.check_graph(g)))

    def test_premise_subtype_only_on_premise(self):
        g = example_graph()
        g["nodes"][2]["premise_subtype"] = "axiom"  # B1, an assertion
        self.assertTrue(any("premise_subtype" in e for e in gm.check_graph(g)))

    def test_unknown_edge_endpoint(self):
        g = example_graph()
        g["edges"].append(edge("B1", "NOPE"))
        self.assertTrue(any("unknown to node" in e for e in gm.check_graph(g)))

    def test_scope_target_must_exist(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["scopes"][0]["target_node_id"] = "NOPE"
        self.assertTrue(any("does not exist" in e for e in gm.check_bundle(doc)))

    def test_scope_conclusion_kind_checks_role(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["scopes"][0]["target_node_id"] = "S2"
        self.assertTrue(any("target_kind conclusion" in e for e in gm.check_bundle(doc)))
        doc["scopes"][0]["target_kind"] = "designated_lemma"
        self.assertEqual(gm.check_bundle(doc), [])


class AssumptionTests(unittest.TestCase):
    def test_dependence_outside_scope_rejected(self):
        g = example_graph()
        g["edges"].append(edge("A1", "C1"))  # conclusion uses the hypothesis undischarged
        self.assertTrue(any("outside its recorded scope" in e for e in gm.check_graph(g)))

    def test_check_stops_at_discharging_node(self):
        # C1 depends on A1 only through the discharging node I1. It lies outside A1's scope
        # and must not be flagged, and neither must a further step that uses C1.
        g = example_graph()
        self.assertNotIn("C1", g["assumptions"][0]["scope_node_ids"])
        g["nodes"].append(node("D1", "assertion"))
        g["edges"].append(edge("C1", "D1"))
        g["edges"].append(edge("I1", "D1"))
        self.assertEqual(gm.check_graph(g), [])

    def test_step_using_discharge_and_open_assumption_is_flagged(self):
        # A step that uses the discharge *and* the open assumption directly is still in scope.
        g = example_graph()
        g["nodes"].append(node("D1", "assertion"))
        g["edges"] += [edge("I1", "D1"), edge("A1", "D1")]
        errs = gm.check_graph(g)
        self.assertTrue(any("outside its recorded scope" in e and "D1" in e for e in errs))

    def test_unrecorded_assumption_rejected(self):
        g = example_graph()
        g["assumptions"] = []
        self.assertTrue(any("needs exactly one assumption record" in e for e in gm.check_graph(g)))

    def test_discharge_must_depend_on_assumption(self):
        g = example_graph()
        g["assumptions"][0]["discharged_by_node_id"] = "B1"
        errs = gm.check_graph(g)
        self.assertTrue(any("does not depend on it" in e for e in errs))


class RenderTests(unittest.TestCase):
    def test_or_edge_is_dashed(self):
        g = {"nodes": [node("A", "premise"), node("B", "premise"), node("C", "assertion")],
             "edges": [edge("A", "C", dependency_type="OR"), edge("B", "C", dependency_type="OR")]}
        self.assertIn("n_A -. OR .-> n_C", gm.render(g))

    def test_quotes_escaped(self):
        g = {"nodes": [node("A", "assertion", label='say "hi"')], "edges": []}
        self.assertIn("say #quot;hi#quot;", gm.render(g))

    def test_legacy_encoding_not_rendered(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["encodings"].append({
            "encoding_id": "legacy.example",
            "argument_ids": ["example.sum-of-odds.induction"],
            "provenance": "legacy",
            "status": "archived",
            "legacy_archive_path": "data/atlas/legacy/example.mmd",
            "pi_informed_review": None,
            "blinded_independent_review": None,
        })
        text = gm.render_document(doc)
        self.assertNotIn("legacy.example", text)
        with self.assertRaises(ValueError):
            gm.render_document(doc, "legacy.example")

    @unittest.skipUnless(HAVE_JSONSCHEMA, "jsonschema not installed")
    def test_schema_rejects_legacy_with_graph(self):
        doc = copy.deepcopy(EXAMPLE)
        enc = doc["encodings"][0]
        enc["provenance"] = "legacy"
        self.assertNotEqual(gm.schema_errors(doc), [])

    @unittest.skipUnless(HAVE_JSONSCHEMA, "jsonschema not installed")
    def test_schema_rejects_source_role(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["encodings"][0]["graph"]["nodes"].append(node("T", "source"))
        self.assertNotEqual(gm.schema_errors(doc), [])

    @unittest.skipUnless(HAVE_JSONSCHEMA, "jsonschema not installed")
    def test_schema_rejects_text_under_citation_only(self):
        doc = copy.deepcopy(EXAMPLE)
        doc["arguments"][0]["source_text"] = "copied text"
        self.assertNotEqual(gm.schema_errors(doc), [])

    def test_cli_writes_file(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "out.mmd"
            rc = gm.main([str(HERE / "examples" / "example_induction.json"), "-o", str(out)])
            self.assertEqual(rc, 0)
            self.assertTrue(out.read_text(encoding="utf-8").lstrip("-\n").startswith("title:"))


if __name__ == "__main__":
    unittest.main()
