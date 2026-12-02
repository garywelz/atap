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
    def test_template_is_a_valid_bundle(self):
        doc = template()
        self.assertEqual(gm.check_bundle(doc), [])
        self.assertEqual(gm.schema_errors(doc), [])  # empty if jsonschema is not installed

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

    def test_parity_check_detects_a_change(self):
        # The comparison must notice a one-field difference.
        a = field_block(PROTOCOL)
        b = {k: list(v) for k, v in a.items()}
        b["nodes"] = b["nodes"][:-1]
        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main()
