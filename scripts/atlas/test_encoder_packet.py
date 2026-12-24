"""Guards for docs/atlas/ENCODER_PACKET.md, the only document a blind encoder receives (L-016).

Run: python -m pytest scripts/atlas   (standard library; schema check runs if jsonschema is installed)
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import gen_mermaid as gm  # noqa: E402

ROOT = HERE.parents[1]
PACKET = ROOT / "docs" / "atlas" / "ENCODER_PACKET.md"
PROTOCOL = ROOT / "docs" / "atlas" / "ENCODING_PROTOCOL.md"
SCHEMA = ROOT / "docs" / "atlas" / "schema" / "atlas.schema.json"

# Which schema definition each field-block line corresponds to.
SCHEMA_DEF = {"theorems": "theorem", "arguments": "argument", "source": "source", "encodings": "encoding",
              "encoder": "encoder", "scopes": "scope", "nodes": "node", "edges": "edge",
              "capsules": "capsule", "assumptions": "assumption"}


def field_block(path: Path) -> dict:
    blocks = re.findall(r"```fields\s*\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
    assert len(blocks) == 1, f"{path.name}: expected exactly one ```fields block, found {len(blocks)}"
    out = {}
    for line in blocks[0].strip().splitlines():
        rec, _, fields = line.partition(":")
        out[rec.strip()] = [f.strip() for f in fields.split(",") if f.strip()]
    return out


def role_list(path: Path, column_is_json: bool) -> list:
    """Role names, in table order, from the first column of the roles table."""
    text = path.read_text(encoding="utf-8")
    rows = re.findall(r"(?m)^\| ([^|]+?) \| [^|]+ \|$", text)
    roles = []
    for cell in rows:
        name = cell.strip().strip("`")
        if name in ("Role", "Role (JSON value)", "---"):
            continue
        roles.append(name if column_is_json else name.lower().replace(" ", "_"))
    return roles

# Terms that would reveal the research questions or the corpus (brief of 2026-12-01, plus
# pointers to other encodings). Case-insensitive unless noted.
FORBIDDEN = {
    "waist": r"waist",
    "dominator / dominance": r"dominat",
    "hypothesis / hypotheses": r"hypothes",
    "H-R label": r"\bH-R\b",
    "H-D label": r"\bH-D\b",
    "grid": r"grid",
    "legacy graphs": r"legacy",
    "manuscript": r"manuscript",
    "inventory": r"inventory",
}
# P-number labels P1..P11, with optional a/b suffix (case-sensitive; P(n) is fine).
P_LABELS = r"\bP(?:1[01]|[1-9])[ab]?\b"


# Rules mirrored word for word in the packet and the protocol (dry run 1 and the Codex review of
# PR #13, 2026-12-02). Compared after collapsing whitespace and removing ** emphasis.
MIRRORED_RULES = [
    "When the assumption is exactly the negation of the theorem, the conclusion node discharges it directly; do not add a separate inference node.",
    "Every definition a step relies on gets a premise node (premise_subtype definition), even when the source does not state the definition. A step relies on a definition when it moves between a claim and its defining conditions, in either direction (for example, from \"the matrix M is symmetric\" to \"M equals its transpose\", or back); mere use of a defined term does not create a premise. Test: if the step would not follow without unpacking or packing the defined term, it relies on the definition. Other background facts get a premise node only if the source states them as facts or cites them; a fact that appears only inside a displayed step stays in that step; record all others in notes, never as premise nodes.",
    "A cited result used more than once is one node, with an edge to every step that uses it, even where the source does not re-cite it; note the uncited uses.",
    "One node per inference, even within one sentence; a chain of equalities or inequalities displayed as one expression, or joined in one sentence by \"so\", \"hence\" or \"and therefore\", counts as one inference; steps in separate sentences are separate nodes.",
    'When a step re-chooses objects (for example, "choose the smallest such n instead"), a later step has a direct edge from the re-choice node only if the step itself uses the re-chosen objects; otherwise its dependence may be transitive.',
    "Exercises and lemmas cited from elsewhere are imported_lemma; named theorems, and numbered propositions or theorems cited from elsewhere (for example \"by Proposition 4.2\"), are imported_theorem. If the source gives only the reference, state the result as the step uses it and say so in the node's notes.",
    "Omit the notes field on nodes with no judgment call.",
    "Repair text-extraction artifacts in the source (for example, a symbol rendered as a stray letter) and record each repair in the encoding's notes.",
    "Leave the encoder fields, the date, the pages, the URL, the public-domain status, the text policy and the blind field empty; the operator fills them in after the run, setting blind after reading your exposure declaration.",
    "The discharging node always has a direct edge from the assumption it discharges.",
    "The operator always names the scope target; if none is named, the default is the conclusion.",
    "Record exactly one scope, targeting the node the operator names: the conclusion, or a designated lemma when the operator requests a lemma-only scope.",
    "Every id (theorem, argument, encoding, scope, node and capsule) uses ASCII characters only: it starts with an ASCII letter or digit and continues with ASCII letters, digits, '.', '_' or '-'.",
    # Role descriptions that changed in 0.4.0 (Codex's review of PR #21): the role tables must match too.
    "An established fact or background requirement the proof uses: an axiom, a definition, an imported theorem or lemma, a background fact, or one of the theorem's own conditions. It is never discharged.",
    "A claim that follows from earlier steps, including algebraic and computational steps.",
    "A step whose main job is a rule of reasoning rather than a calculation: discharging an assumption, combining cases, or generalizing from an arbitrary object.",
    "The theorem's own conditions (for example, \"the group G is abelian\", \"f is continuous\") are premise nodes with premise_subtype theorem_condition, grouped as the statement groups them.",
    "Objects the proof introduces as given or arbitrary (\"let a and b be the given integers\", \"pick any element s of S\") are construction nodes. A supposition made to prove a claim about every such object (\"let u and v be roots of the polynomial\", \"suppose n is odd\") is an assumption; an inference node that states the general claim discharges it.",
    "An `assumption` node has no incoming edges: it is supposed, not derived. If the assumption mentions objects introduced earlier, or a definition is needed to restate it, draw those edges into the first step that uses the assumption, not into the assumption itself.",
    "A step the source gives as \"applying this repeatedly\", or as \"by induction\" with no base case or inductive step, is one assertion node; record in its notes that it is an implicit induction.",
    "The step that states the cases (\"either n is even or n is odd\") is an assertion node.",
    "Each case (for example \"suppose n is even\") is an assumption node. Its scope is every node derived in that case, including any assumption made inside the case and that assumption's scope.",
    "The step that combines the cases discharges every case assumption: an inference, or the conclusion when the conclusion itself combines them. It has a direct edge from each case assumption, from each case's result and from the step that states the cases.",
    "A sentence that only repeats a fact from an earlier step, or only announces what will be shown (\"I say that ...\"), is not a node; steps that use the fact get an edge from the step that first gave it.",
]


def normalized(text: str) -> str:
    return " ".join(text.replace("**", "").split())


def operator_fill(doc: dict) -> dict:
    """What the operator does after the run (OPERATOR_GUIDE.md §3): fill the metadata the encoder left empty."""
    import copy
    d = copy.deepcopy(doc)
    for a in d["arguments"]:
        a["source"].update({"pages": "1-2", "public_domain": False, "url": "https://example.org/source"})
        a["text_policy"] = "citation-only"
    for e in d["encodings"]:
        e["encoder"] = {"model_family": "test", "model": "test-model", "prompt_version": "ENCODER_PACKET 0.4.0",
                        "date": "2026-12-02"}
        e["blind"] = True  # set by the operator after reading the exposure declaration
    return d


def packet_text() -> str:
    return PACKET.read_text(encoding="utf-8")


def template() -> dict:
    blocks = re.findall(r"```json\s*\n(.*?)```", packet_text(), re.S)
    assert len(blocks) == 1, f"expected exactly one JSON template, found {len(blocks)}"
    return json.loads(blocks[0])


class ForbiddenTerms(unittest.TestCase):
    def test_no_forbidden_terms(self):
        text = packet_text()
        hits = []
        for name, pat in FORBIDDEN.items():
            for m in re.finditer(pat, text, re.I):
                line = text.count("\n", 0, m.start()) + 1
                hits.append(f"{name!r} at line {line}: {text[max(0, m.start() - 30):m.end() + 30]!r}")
        for m in re.finditer(P_LABELS, text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append(f"P-label {m.group()!r} at line {line}")
        self.assertEqual(hits, [], "forbidden terms in ENCODER_PACKET.md:\n  " + "\n  ".join(hits))

    def test_detector_catches_each_term(self):
        # The patterns must actually fire on the words they are meant to block.
        samples = ["the waist test", "a dominator tree", "the hypotheses", "H-R", "H-D", "design grid",
                   "legacy graph", "the manuscript", "the inventory"]
        for s in samples:
            self.assertTrue(any(re.search(p, s, re.I) for p in FORBIDDEN.values()), s)
        for s in ["P1", "P7b", "P11"]:
            self.assertRegex(s, P_LABELS)
        for s in ["P(n)", "P(n+1)", "P12"]:
            self.assertNotRegex(s, P_LABELS)


class PacketContent(unittest.TestCase):
    def test_template_is_structurally_valid_as_the_encoder_leaves_it(self):
        self.assertEqual(gm.check_bundle(template()), [])

    def test_template_leaves_operator_fields_empty(self):
        doc = template()
        self.assertEqual(doc["encodings"][0]["encoder"],
                         {"model_family": "", "model": "", "prompt_version": "", "date": ""})
        src = doc["arguments"][0]["source"]
        self.assertEqual((src["pages"], src["public_domain"], src["url"], doc["arguments"][0]["text_policy"]),
                         ("", None, "", ""))
        self.assertIsNone(doc["encodings"][0]["blind"])

    def test_template_is_schema_valid_after_operator_fill(self):
        doc = operator_fill(template())
        self.assertEqual(gm.check_bundle(doc), [])
        self.assertEqual(gm.schema_errors(doc), [])  # empty if jsonschema is not installed

    def test_conclusion_discharges_a_negation_assumption(self):
        g = template()["encodings"][0]["graph"]
        roles = {n["id"]: n["role"] for n in g["nodes"]}
        (a,) = g["assumptions"]
        self.assertEqual(roles[a["discharged_by_node_id"]], "conclusion")

    def test_discharging_node_has_direct_edge_from_assumption(self):
        g = template()["encodings"][0]["graph"]
        edges = {(e["from"], e["to"]) for e in g["edges"]}
        for a in g["assumptions"]:
            self.assertIn((a["assumption_node_id"], a["discharged_by_node_id"]), edges)

    def test_definitions_are_premises_in_template(self):
        nodes = template()["encodings"][0]["graph"]["nodes"]
        self.assertTrue(any(n["role"] == "premise" and n.get("premise_subtype") == "definition" for n in nodes))

    def test_exactly_one_scope(self):
        self.assertEqual(len(template()["scopes"]), 1)

    def test_designated_lemma_only_scope_is_valid(self):
        # Codex review of PR #13 (blocking): a lemma-only scope needs no conclusion scope.
        doc = operator_fill(template())
        doc["scopes"] = [{"scope_id": "EXAMPLE-theorem.EXAMPLE-method.enc1.lemma",
                          "encoding_id": "EXAMPLE-theorem.EXAMPLE-method.enc1",
                          "target_node_id": "n6", "target_kind": "designated_lemma",
                          "description": "lemma-only scope"}]
        self.assertEqual(gm.check_bundle(doc), [])
        self.assertEqual(gm.schema_errors(doc), [])
        conclusions = [n for n in doc["encodings"][0]["graph"]["nodes"] if n["role"] == "conclusion"]
        self.assertEqual(len(conclusions), 1)  # still exactly one conclusion node

    def test_id_rule_matches_schema(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(schema["$defs"]["id"]["pattern"], "^[A-Za-z0-9][A-Za-z0-9._-]*$")
        pat = re.compile(schema["$defs"]["id"]["pattern"])
        doc = template()
        ids = [doc["theorems"][0]["theorem_id"], doc["arguments"][0]["argument_id"],
               doc["encodings"][0]["encoding_id"], doc["scopes"][0]["scope_id"]]
        ids += [n["id"] for n in doc["encodings"][0]["graph"]["nodes"]]
        ids += [c["capsule_id"] for c in doc["encodings"][0]["graph"]["capsules"]]
        for i in ids:
            self.assertRegex(i, pat)
            self.assertTrue(i.isascii(), i)
        # The schema's pattern is ASCII-only: a non-ASCII letter is rejected.
        self.assertIsNone(pat.match("é1"))
        self.assertIsNone(pat.match("n_é"))

    def test_every_schema_role_is_explained_and_used(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        roles = schema["$defs"]["role"]["enum"]
        text = packet_text()
        for r in roles:
            self.assertIn(f"`{r}`", text, f"role {r} not explained in the packet")
        used = {n["role"] for n in template()["encodings"][0]["graph"]["nodes"]}
        self.assertEqual(used, set(roles), "template should show one node of each role")

    def test_template_uses_only_listed_fields(self):
        fields = field_block(PACKET)
        doc = template()
        checks = [("theorems", doc["theorems"]), ("arguments", doc["arguments"]),
                  ("source", [a["source"] for a in doc["arguments"]]),
                  ("encodings", doc["encodings"]), ("encoder", [e["encoder"] for e in doc["encodings"]]),
                  ("scopes", doc["scopes"])]
        g = doc["encodings"][0]["graph"]
        checks += [("nodes", g["nodes"]), ("edges", g["edges"]), ("capsules", g["capsules"]),
                   ("assumptions", g["assumptions"])]
        for rec, items in checks:
            for item in items:
                extra = set(item) - set(fields[rec])
                self.assertEqual(extra, set(), f"template {rec} uses unlisted fields {extra}")

    def test_closing_declaration_present(self):
        text = packet_text()
        self.assertIn("Did you see any material from this project beyond this packet and the source text?", text)
        self.assertIn("List every lookup you made", text)


class ProtocolPacketParity(unittest.TestCase):
    """A rule change in one document without the other must fail (Gary, 2026-12-02)."""

    def test_role_names_and_order_identical(self):
        proto = role_list(PROTOCOL, column_is_json=False)
        packet = role_list(PACKET, column_is_json=True)
        self.assertEqual(proto[0], "source", "protocol role table should start with Source")
        self.assertEqual(proto[1:], packet, "role list (names and order) differs between protocol and packet")
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(packet, schema["$defs"]["role"]["enum"], "role list differs from the schema enum")

    def test_output_field_names_identical(self):
        self.assertEqual(field_block(PROTOCOL), field_block(PACKET),
                         "output field names differ between ENCODING_PROTOCOL.md §10 and ENCODER_PACKET.md §7")

    def test_listed_fields_exist_in_schema(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))["$defs"]
        for rec, fields in field_block(PROTOCOL).items():
            props = set(schema[SCHEMA_DEF[rec]]["properties"])
            missing = [f for f in fields if f not in props]
            self.assertEqual(missing, [], f"{rec}: fields not in schema def {SCHEMA_DEF[rec]!r}: {missing}")

    def test_mirrored_rules_present_in_both(self):
        packet, proto = normalized(packet_text()), normalized(PROTOCOL.read_text(encoding="utf-8"))
        for rule in MIRRORED_RULES:
            r = normalized(rule)
            self.assertIn(r, packet, f"rule missing from ENCODER_PACKET.md: {rule}")
            self.assertIn(r, proto, f"rule missing from ENCODING_PROTOCOL.md: {rule}")

    def test_parity_check_detects_a_change(self):
        # The comparison must notice a one-field difference.
        a = field_block(PROTOCOL)
        b = {k: list(v) for k, v in a.items()}
        b["nodes"] = b["nodes"][:-1]
        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main()
