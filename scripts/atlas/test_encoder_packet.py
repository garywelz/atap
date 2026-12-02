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
SCHEMA = ROOT / "docs" / "atlas" / "schema" / "atlas.schema.json"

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

    def test_closing_declaration_present(self):
        text = packet_text()
        self.assertIn("Did you see any material from this project beyond this packet and the source text?", text)
        self.assertIn("List every lookup you made", text)


if __name__ == "__main__":
    unittest.main()
