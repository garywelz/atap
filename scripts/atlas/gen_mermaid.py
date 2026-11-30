#!/usr/bin/env python3
"""Render an ATAP atlas JSON encoding to a Mermaid flowchart.

JSON is the master format; Mermaid is generated from it and never edited by hand.
Before rendering, the structural constraints of docs/atlas/schema/SCHEMA.md that
JSON Schema cannot express are checked (check_bundle / check_graph), and a graph
that fails them is not rendered.

Usage:
    python scripts/atlas/gen_mermaid.py FILE.json [--encoding ENCODING_ID] [-o OUT.mmd]

FILE.json is a bundle or a single encoding / derived record. With a bundle and no
--encoding, every new encoding and derived record in it is rendered, separated by
a comment line. Legacy encodings are never rendered: they are archived records,
not atlas data.

If the `jsonschema` package is installed, the file is also validated against
docs/atlas/schema/atlas.schema.json. Standard library only otherwise.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[2] / "docs" / "atlas" / "schema" / "atlas.schema.json"

ROLES = (
    "premise",
    "assumption",
    "construction",
    "assertion",
    "inference",
    "algorithm_capsule",
    "contradiction",
    "conclusion",
)

ROLE_NAMES = {
    "premise": "Premise",
    "assumption": "Assumption",
    "construction": "Construction",
    "assertion": "Assertion",
    "inference": "Inference",
    "algorithm_capsule": "Algorithm capsule",
    "contradiction": "Contradiction",
    "conclusion": "Conclusion",
}

# fill, stroke. Roles are shown by fill and, for four roles, by shape too.
ROLE_STYLE = {
    "premise": ("#dee2e6", "#868e96"),
    "assumption": ("#ffd43b", "#f59f00"),
    "construction": ("#ffc078", "#e8590c"),
    "assertion": ("#8ce99a", "#40c057"),
    "inference": ("#74c0fc", "#4dabf7"),
    "algorithm_capsule": ("#63e6be", "#0ca678"),
    "contradiction": ("#ff8787", "#e03131"),
    "conclusion": ("#b197fc", "#7950f2"),
}

# Mermaid shape delimiters per role.
ROLE_SHAPE = {
    "premise": ('[/"', '"/]'),
    "assumption": ('(["', '"])'),
    "construction": ('["', '"]'),
    "assertion": ('("', '")'),
    "inference": ('["', '"]'),
    "algorithm_capsule": ('[["', '"]]'),
    "contradiction": ('{{"', '"}}'),
    "conclusion": ('["', '"]'),
}


# --------------------------------------------------------------------------- checks


def _find_cycle(adj: dict[str, set[str]], vertices: list[str]) -> list[str] | None:
    """Return one cycle as a vertex list, or None if the graph is acyclic."""
    WHITE, GREY, BLACK = 0, 1, 2
    color = {v: WHITE for v in vertices}
    parent: dict[str, str] = {}
    for root in vertices:
        if color[root] != WHITE:
            continue
        stack = [(root, iter(sorted(adj.get(root, ()))))]
        color[root] = GREY
        while stack:
            v, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                color[v] = BLACK
                stack.pop()
                continue
            if color.get(nxt, WHITE) == GREY:
                cycle = [nxt]
                cur = v
                while cur != nxt:
                    cycle.append(cur)
                    cur = parent[cur]
                cycle.append(nxt)
                return list(reversed(cycle))
            if color.get(nxt, WHITE) == WHITE:
                color[nxt] = GREY
                parent[nxt] = v
                stack.append((nxt, iter(sorted(adj.get(nxt, ())))))
    return None


def check_graph(graph: dict) -> list[str]:
    """Check the proof-level constraints of one graph. Returns a list of errors."""
    errors: list[str] = []
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    capsules = graph.get("capsules", [])
    assumptions = graph.get("assumptions", [])

    by_id: dict[str, dict] = {}
    for n in nodes:
        nid = n.get("id")
        if nid in by_id:
            errors.append(f"duplicate node id {nid!r}")
        by_id[nid] = n
        role = n.get("role")
        if role == "source":
            errors.append(f"node {nid!r}: Source is theorem metadata, not a graph node")
        elif role not in ROLES:
            errors.append(f"node {nid!r}: unknown role {role!r}")
        if "premise_subtype" in n and role != "premise":
            errors.append(f"node {nid!r}: premise_subtype on a non-premise node")

    for e in edges:
        for end in ("from", "to"):
            if e.get(end) not in by_id:
                errors.append(f"edge {e.get('from')!r}->{e.get('to')!r}: unknown {end} node")
        if e.get("dependency_type", "AND") not in ("AND", "OR"):
            errors.append(f"edge {e.get('from')!r}->{e.get('to')!r}: bad dependency_type")

    # Capsules: which proof-level vertex each node collapses to.
    collapse = {nid: nid for nid in by_id}
    cap_ids: set[str] = set()
    for c in capsules:
        cid = c.get("capsule_id")
        if cid in cap_ids:
            errors.append(f"duplicate capsule id {cid!r}")
        cap_ids.add(cid)
        has_members = "member_node_ids" in c
        has_internal = "internal_graph" in c
        if has_members == has_internal:
            errors.append(f"capsule {cid!r}: give exactly one of member_node_ids or internal_graph")
            continue
        if has_members:
            for m in c["member_node_ids"]:
                if m not in by_id:
                    errors.append(f"capsule {cid!r}: unknown member {m!r}")
                    continue
                if by_id[m].get("capsule_id") != cid:
                    errors.append(f"capsule {cid!r}: member {m!r} does not carry capsule_id {cid!r}")
                collapse[m] = f"capsule::{cid}"
        else:
            holders = [n["id"] for n in nodes if n.get("capsule_id") == cid]
            if len(holders) != 1 or by_id[holders[0]].get("role") != "algorithm_capsule":
                errors.append(
                    f"capsule {cid!r}: a collapsed capsule needs exactly one proof-level "
                    f"algorithm_capsule node with capsule_id {cid!r}"
                )
            ig = c["internal_graph"]
            inner = {n.get("id") for n in ig.get("nodes", [])}
            for e in ig.get("edges", []):
                if e.get("from") not in inner or e.get("to") not in inner:
                    errors.append(f"capsule {cid!r}: internal edge {e.get('from')!r}->{e.get('to')!r} leaves the capsule")
    member_sets = {c.get("capsule_id"): set(c.get("member_node_ids", [])) for c in capsules if "member_node_ids" in c}
    for n in nodes:
        cid = n.get("capsule_id")
        if cid is None:
            continue
        if cid not in cap_ids:
            errors.append(f"node {n['id']!r}: capsule_id {cid!r} has no capsule record")
        elif cid in member_sets and n["id"] not in member_sets[cid]:
            errors.append(f"node {n['id']!r}: carries capsule_id {cid!r} but is not listed as a member")

    # Proof-level acyclicity: collapse each capsule to one vertex; cycles may only
    # live inside a capsule.
    adj: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        a, b = e.get("from"), e.get("to")
        if a not in by_id or b not in by_id:
            continue
        ca, cb = collapse[a], collapse[b]
        if ca == cb and ca.startswith("capsule::"):
            continue  # inside a capsule
        adj[ca].add(cb)
    vertices = sorted(set(collapse.values()))
    cyc = _find_cycle(adj, vertices)
    if cyc:
        errors.append("proof-level cycle: " + " -> ".join(cyc))

    # Assumptions: every Assumption node is recorded once, with its scope and its discharge.
    plain: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        plain[e.get("from")].add(e.get("to"))
    recorded: dict[str, int] = defaultdict(int)
    for a in assumptions:
        aid = a.get("assumption_node_id")
        recorded[aid] += 1
        if aid not in by_id:
            errors.append(f"assumption record: unknown node {aid!r}")
            continue
        if by_id[aid].get("role") != "assumption":
            errors.append(f"assumption record {aid!r}: node role is {by_id[aid].get('role')!r}, not assumption")
        scope = set(a.get("scope_node_ids", []))
        for s in scope:
            if s not in by_id:
                errors.append(f"assumption {aid!r}: unknown scope node {s!r}")
        dis = a.get("discharged_by_node_id")
        if dis not in by_id:
            errors.append(f"assumption {aid!r}: unknown discharging node {dis!r}")
            continue
        if dis in scope:
            errors.append(f"assumption {aid!r}: discharging node {dis!r} is inside its own scope")
        # Walk forward from the assumption without passing the discharge step:
        # everything reached is still under the assumption and must be in scope.
        seen, frontier, reached_discharge = {aid}, [aid], False
        while frontier:
            v = frontier.pop()
            for w in plain.get(v, ()):
                if w == dis:
                    reached_discharge = True
                    continue
                if w not in seen:
                    seen.add(w)
                    frontier.append(w)
        if not reached_discharge:
            errors.append(f"assumption {aid!r}: discharging node {dis!r} does not depend on it")
        leaked = sorted(seen - scope - {aid})
        if leaked:
            errors.append(f"assumption {aid!r}: nodes depend on it outside its recorded scope: {leaked}")
    for n in nodes:
        if n.get("role") == "assumption" and recorded[n["id"]] != 1:
            errors.append(f"assumption node {n['id']!r} needs exactly one assumption record (has {recorded[n['id']]})")

    return errors


def check_bundle(doc: dict) -> list[str]:
    """Check a bundle (or single record) for graph constraints and cross-references."""
    errors: list[str] = []
    rtype = doc.get("record_type")
    if rtype == "bundle":
        theorems = doc.get("theorems", [])
        arguments = doc.get("arguments", [])
        encodings = doc.get("encodings", [])
        scopes = doc.get("scopes", [])
        derived = doc.get("derived", [])
    else:
        theorems = [doc] if rtype == "theorem" else []
        arguments = [doc] if rtype == "argument" else []
        encodings = [doc] if rtype == "encoding" else []
        scopes = [doc] if rtype == "scope" else []
        derived = [doc] if rtype == "derived" else []

    thm_ids = {t["theorem_id"] for t in theorems}
    arg_ids = {a["argument_id"] for a in arguments}
    enc_by_id = {e["encoding_id"]: e for e in encodings}

    if rtype == "bundle":
        for a in arguments:
            if "theorems" in doc and a["theorem_id"] not in thm_ids:
                errors.append(f"argument {a['argument_id']!r}: theorem {a['theorem_id']!r} not in bundle")
        for e in encodings:
            for ref in [e.get("argument_id")] + list(e.get("argument_ids", [])):
                if ref and "arguments" in doc and ref not in arg_ids:
                    errors.append(f"encoding {e['encoding_id']!r}: argument {ref!r} not in bundle")
        for d in derived:
            if "encodings" in doc and d["source_encoding_id"] not in enc_by_id:
                errors.append(f"derived {d['derived_id']!r}: source encoding not in bundle")

    for e in encodings:
        if e.get("provenance") == "new" and "graph" in e:
            errors += [f"encoding {e['encoding_id']!r}: {m}" for m in check_graph(e["graph"])]
    for d in derived:
        errors += [f"derived {d['derived_id']!r}: {m}" for m in check_graph(d["graph"])]

    for s in scopes:
        enc = enc_by_id.get(s["encoding_id"])
        if enc is None:
            if rtype == "bundle":
                errors.append(f"scope {s['scope_id']!r}: encoding {s['encoding_id']!r} not in bundle")
            continue
        if "graph" not in enc:
            errors.append(f"scope {s['scope_id']!r}: encoding {s['encoding_id']!r} has no graph")
            continue
        target = next((n for n in enc["graph"]["nodes"] if n["id"] == s["target_node_id"]), None)
        if target is None:
            errors.append(f"scope {s['scope_id']!r}: target node {s['target_node_id']!r} does not exist")
        elif s["target_kind"] == "conclusion" and target["role"] != "conclusion":
            errors.append(f"scope {s['scope_id']!r}: target_kind conclusion but node role is {target['role']!r}")
    return errors


def schema_errors(doc: dict) -> list[str]:
    """Validate against the JSON Schema when `jsonschema` is installed; else no-op."""
    try:
        import jsonschema
    except ImportError:
        return []
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    return [f"schema: {'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}" for e in validator.iter_errors(doc)]


# --------------------------------------------------------------------------- render


def _esc(text: str) -> str:
    return text.replace("&", "#amp;").replace('"', "#quot;").replace("\n", " ")


def _mermaid_ids(nodes: list[dict]) -> dict[str, str]:
    out: dict[str, str] = {}
    used: set[str] = set()
    for i, n in enumerate(nodes):
        base = "n_" + re.sub(r"\W", "_", n["id"])
        mid = base if base not in used else f"{base}_{i}"
        used.add(mid)
        out[n["id"]] = mid
    return out


def render(graph: dict, title: str | None = None) -> str:
    """Render one checked graph to Mermaid flowchart text."""
    nodes = graph["nodes"]
    mid = _mermaid_ids(nodes)
    lines: list[str] = []
    if title:
        lines += ["---", f"title: {_esc(title)}", "---"]
    lines.append("flowchart TD")

    def node_line(n: dict, indent: str = "  ") -> str:
        role = n["role"]
        name = ROLE_NAMES[role]
        if role == "premise" and n.get("premise_subtype"):
            name += f" ({n['premise_subtype'].replace('_', ' ')})"
        open_, close = ROLE_SHAPE[role]
        return f"{indent}{mid[n['id']]}{open_}{_esc(name + ': ' + n['label'])}{close}"

    members: dict[str, list[dict]] = defaultdict(list)
    member_caps = {c["capsule_id"]: c for c in graph.get("capsules", []) if "member_node_ids" in c}
    for n in nodes:
        if n.get("capsule_id") in member_caps:
            members[n["capsule_id"]].append(n)
        else:
            lines.append(node_line(n))
    for cid, cap in member_caps.items():
        label = "Algorithm capsule: " + cap.get("description", cid)
        sub_id = "cap_" + re.sub(r"\W", "_", cid)
        lines.append(f'  subgraph {sub_id}["{_esc(label)}"]')
        lines += [node_line(n, "    ") for n in members[cid]]
        lines.append("  end")

    for e in graph["edges"]:
        if e.get("dependency_type", "AND") == "OR":
            lines.append(f"  {mid[e['from']]} -. OR .-> {mid[e['to']]}")
        else:
            lines.append(f"  {mid[e['from']]} --> {mid[e['to']]}")

    for role in ROLES:
        fill, stroke = ROLE_STYLE[role]
        lines.append(f"  classDef {role} fill:{fill},stroke:{stroke},color:#1e1e1e")
    by_role: dict[str, list[str]] = defaultdict(list)
    for n in nodes:
        by_role[n["role"]].append(mid[n["id"]])
    for role in ROLES:
        if by_role[role]:
            lines.append(f"  class {','.join(by_role[role])} {role}")
    return "\n".join(lines) + "\n"


def render_document(doc: dict, encoding_id: str | None = None) -> str:
    """Check and render every renderable record in a document (or just one)."""
    errors = schema_errors(doc) + check_bundle(doc)
    if errors:
        raise ValueError("atlas checks failed:\n  " + "\n  ".join(errors))
    if doc["record_type"] == "bundle":
        items = [(e["encoding_id"], e) for e in doc.get("encodings", [])]
        items += [(d["derived_id"], d) for d in doc.get("derived", [])]
    elif doc["record_type"] in ("encoding", "derived"):
        items = [(doc.get("encoding_id") or doc.get("derived_id"), doc)]
    else:
        raise ValueError(f"nothing to render in a {doc['record_type']!r} record")
    if encoding_id:
        items = [(i, r) for i, r in items if i == encoding_id]
        if not items:
            raise ValueError(f"no encoding or derived record {encoding_id!r}")
    out = []
    for rid, rec in items:
        if rec.get("provenance") == "legacy":
            if encoding_id:
                raise ValueError(f"{rid!r} is a legacy encoding: archived, not rendered")
            continue
        out.append(render(rec["graph"], title=rid))
    if not out:
        raise ValueError("no new encodings or derived records to render")
    return "\n%% ----\n".join(out)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("file", type=Path)
    p.add_argument("--encoding", help="render only this encoding_id / derived_id")
    p.add_argument("-o", "--out", type=Path, help="write here instead of stdout")
    args = p.parse_args(argv)
    doc = json.loads(args.file.read_text(encoding="utf-8"))
    try:
        text = render_document(doc, args.encoding)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
