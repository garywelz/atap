"""Controlled transformations of atlas proof graphs.

Each move takes an encoding (provenance "new") or a derived record and returns a NEW record in the
schema's `derived` format. The input is never modified (it is deep-copied), and every result is
re-validated with gen_mermaid.check_graph before it is returned.

Moves (transform name, version 0.1.0):
  subdivide            pure subdivision of a derived edge u->v: u->s->v replaces u->v
  add_transitive_edge  add u->w where a path u->...->w of length >= 2 exists and u->w does not
  expand_lemma         lemma expansion stub: splices a hand-written replacement subgraph (manual
                       input); there is no automatic expansion
  remove_premise       remove a (root) premise node and its outgoing edges, for paired sensitivity
                       checks (L-018); add_premise is its exact inverse

OM-1 (accepted by Gary, 2026-11-30): a subdividing node gets role "assertion"; a subdivision
inside an assumption's scope adds the new node to that scope so the graph stays valid.
"""
from __future__ import annotations

import copy
import datetime as _dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_mermaid import check_graph  # noqa: E402

MOVES_VERSION = "0.1.0"


def _source(record: dict) -> tuple[str, dict]:
    if "derived_id" in record:
        return record["source_encoding_id"], record["graph"]
    if record.get("provenance") != "new":
        raise ValueError(f"refused: {record.get('encoding_id')!r} is not an encoding with provenance 'new'")
    return record["encoding_id"], record["graph"]


def _derived(record, graph, name, params, derived_id, created, notes):
    src_id, _ = _source(record)
    errs = check_graph(graph)
    if errs:
        raise ValueError(f"{name}: result fails graph checks:\n  " + "\n  ".join(errs))
    chain = record.get("derived_id")
    return {
        "derived_id": derived_id,
        "source_encoding_id": src_id,
        "transform": {"name": name, "version": MOVES_VERSION,
                      "parameters": {**params, **({"applied_to_derived": chain} if chain else {})}},
        "created": created or _dt.date.today().isoformat(),
        "graph": graph,
        "notes": notes,
    }


def _in_degree(graph, nid):
    return sum(1 for e in graph["edges"] if e["to"] == nid)


def subdivide(record: dict, u: str, v: str, *, new_id: str | None = None, derived_id: str,
              created: str | None = None) -> dict:
    """Pure subdivision of the derived edge u->v."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    ids = {n["id"]: n for n in g["nodes"]}
    edge = next((e for e in g["edges"] if e["from"] == u and e["to"] == v), None)
    if edge is None:
        raise ValueError(f"subdivide: no edge {u}->{v}")
    if _in_degree(g, u) == 0 or _in_degree(g, v) == 0:
        raise ValueError(f"subdivide: {u}->{v} is not a derived edge (both ends must have in-degree > 0)")
    cu, cv = ids[u].get("capsule_id"), ids[v].get("capsule_id")
    if cu is not None and cu == cv:
        raise ValueError(f"subdivide: {u}->{v} lies inside capsule {cu!r}")
    s = new_id or f"{u}.sub.{v}"
    if s in ids:
        raise ValueError(f"subdivide: node id {s!r} already exists")
    g["nodes"].append({"id": s, "role": "assertion", "label": f"subdivision of {u} to {v}",
                       "statement": f"Intermediate step inserted between {u} and {v} (pure subdivision).",
                       "notes": "Inserted by moves.subdivide; carries no mathematical content."})
    g["edges"].remove(edge)
    # dependency_type describes how the edge's target uses its inputs, so it stays on the edge into
    # v; s has a single input, so u->s is plain AND.
    g["edges"] += [{"from": u, "to": s},
                   {"from": s, "to": v, **({"dependency_type": edge["dependency_type"]} if "dependency_type" in edge else {})}]
    # s depends on u: it is derived under an assumption exactly when u is that assumption or lies
    # in its scope (a node downstream of the discharge is outside the scope).
    for a in g.get("assumptions", []):
        if u == a["assumption_node_id"] or u in a["scope_node_ids"]:
            a["scope_node_ids"].append(s)
    return _derived(record, g, "subdivide", {"edge": [u, v], "new_node": s}, derived_id, created,
                    f"Pure subdivision of {u}->{v} by {s}.")


def _reachable(graph, a, b, min_len=2):
    adj = {}
    for e in graph["edges"]:
        adj.setdefault(e["from"], []).append(e["to"])
    frontier, seen = [(a, 0)], set()
    while frontier:
        x, d = frontier.pop()
        for y in adj.get(x, ()):
            if y == b and d + 1 >= min_len:
                return True
            if (y, d + 1 >= min_len) not in seen:
                seen.add((y, d + 1 >= min_len))
                frontier.append((y, d + 1))
    return False


def add_transitive_edge(record: dict, u: str, w: str, *, derived_id: str, created: str | None = None) -> dict:
    """Add u->w where w is already reachable from u by a path of length >= 2."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    if any(e["from"] == u and e["to"] == w for e in g["edges"]):
        raise ValueError(f"add_transitive_edge: edge {u}->{w} already exists")
    if not _reachable(g, u, w):
        raise ValueError(f"add_transitive_edge: no path of length >= 2 from {u} to {w}")
    g["edges"].append({"from": u, "to": w})
    return _derived(record, g, "add_transitive_edge", {"edge": [u, w]}, derived_id, created,
                    f"Transitive edge {u}->{w} added.")


def remove_premise(record: dict, node_id: str, *, derived_id: str, created: str | None = None) -> dict:
    """Remove a premise node and its edges, for paired sensitivity checks (L-018): the same graph
    with and without, for example, a definition premise. The removed node and its targets are
    recorded in transform.parameters, so add_premise can restore it exactly."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    node = next((n for n in g["nodes"] if n["id"] == node_id), None)
    if node is None:
        raise ValueError(f"remove_premise: no node {node_id!r}")
    if node["role"] != "premise":
        raise ValueError(f"remove_premise: {node_id!r} is a {node['role']}, not a premise")
    if any(e["to"] == node_id for e in g["edges"]):
        raise ValueError(f"remove_premise: {node_id!r} has incoming edges; only root premises can be removed and restored")
    if any(node_id in c.get("member_node_ids", []) for c in g.get("capsules", [])):
        raise ValueError(f"remove_premise: {node_id!r} is a capsule member")
    out_edges = [e for e in g["edges"] if e["from"] == node_id]
    g["nodes"] = [n for n in g["nodes"] if n["id"] != node_id]
    g["edges"] = [e for e in g["edges"] if e["from"] != node_id]
    for a in g.get("assumptions", []):
        a["scope_node_ids"] = [x for x in a["scope_node_ids"] if x != node_id]
    return _derived(record, g, "remove_premise",
                    {"node": node_id, "removed_node": node, "removed_edges": out_edges},
                    derived_id, created, f"Premise {node_id} and its {len(out_edges)} outgoing edge(s) removed.")


def add_premise(record: dict, node: dict, edges: list, *, derived_id: str, created: str | None = None) -> dict:
    """Inverse of remove_premise: add a premise node with outgoing edges (each {"from": node id,
    "to": ...}, optionally with dependency_type and notes)."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    if node.get("role") != "premise":
        raise ValueError("add_premise: the node must have role 'premise'")
    ids = {n["id"] for n in g["nodes"]}
    if node["id"] in ids:
        raise ValueError(f"add_premise: node id {node['id']!r} already exists")
    for e in edges:
        if e.get("from") != node["id"] or e.get("to") not in ids:
            raise ValueError(f"add_premise: bad edge {e}")
    g["nodes"].append(copy.deepcopy(node))
    g["edges"] += copy.deepcopy(edges)
    return _derived(record, g, "add_premise", {"node": node["id"], "edges": [[e["from"], e["to"]] for e in edges]},
                    derived_id, created, f"Premise {node['id']} added with {len(edges)} outgoing edge(s).")


def expand_lemma(record: dict, node_id: str, spec: dict, *, derived_id: str, created: str | None = None) -> dict:
    """Lemma expansion STUB (manual input). Replaces `node_id` by a hand-written subgraph.

    spec = {"nodes": [...new atlas nodes...],
            "edges": [...edges among new nodes and/or existing nodes...],
            "output": "<new node that takes over node_id's outgoing edges>",
            "assumptions": [...optional new assumption records...],
            "note": "why this expansion"}
    Incoming edges of node_id are dropped; the spec must supply the edges that feed the new nodes.
    If node_id is a scope target, let spec["output"] reuse node_id so the target survives;
    otherwise the profiler reports that scope as skipped for the derived record.
    """
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    ids = {n["id"] for n in g["nodes"]}
    if node_id not in ids:
        raise ValueError(f"expand_lemma: no node {node_id!r}")
    new_ids = {n["id"] for n in spec.get("nodes", [])}
    if new_ids & (ids - {node_id}):
        raise ValueError(f"expand_lemma: new node ids clash with existing ones: {sorted(new_ids & (ids - {node_id}))}")
    if spec.get("output") not in new_ids:
        raise ValueError("expand_lemma: spec['output'] must be one of the new nodes")
    for c in g.get("capsules", []):
        if node_id in c["member_node_ids"]:
            raise ValueError("expand_lemma: expanding a capsule member is not supported by the stub")
    for a in g.get("assumptions", []):
        if node_id in (a["assumption_node_id"], a["discharged_by_node_id"]):
            raise ValueError("expand_lemma: expanding an assumption or discharging node is not supported by the stub")
    out_edges = [e for e in g["edges"] if e["from"] == node_id]
    g["edges"] = [e for e in g["edges"] if node_id not in (e["from"], e["to"])]
    g["nodes"] = [n for n in g["nodes"] if n["id"] != node_id] + copy.deepcopy(spec["nodes"])
    g["edges"] += copy.deepcopy(spec.get("edges", []))
    g["edges"] += [{**e, "from": spec["output"]} for e in out_edges]
    seen, deduped = set(), []
    for e in g["edges"]:  # the spec may repeat a re-pointed edge; keep the first copy
        if (e["from"], e["to"]) not in seen:
            seen.add((e["from"], e["to"]))
            deduped.append(e)
    g["edges"] = deduped
    # The new nodes replace node_id, so they inherit its place in any assumption scope.
    for a in g.get("assumptions", []):
        if node_id in a["scope_node_ids"]:
            a["scope_node_ids"] = [x for x in a["scope_node_ids"] if x != node_id] + sorted(new_ids)
    g.setdefault("assumptions", []).extend(copy.deepcopy(spec.get("assumptions", [])))
    return _derived(record, g, "expand_lemma", {"node": node_id, "spec_note": spec.get("note", "")},
                    derived_id, created, f"Manual lemma expansion of {node_id}.")
