"""Controlled transformations of atlas proof graphs.

Each move takes an encoding (provenance "new") or a derived record and returns a NEW record in the
schema's `derived` format. The input is never modified (it is deep-copied), and every result is
re-validated with gen_mermaid.check_graph before it is returned.

Moves (transform name, version 0.1.0):
  subdivide            pure subdivision of a derived edge u->v: u->s->v replaces u->v
  add_transitive_edge  add u->w where a path u->...->w of length >= 2 exists and u->w does not
  expand_lemma         lemma expansion stub: splices a hand-written replacement subgraph (manual
                       input); there is no automatic expansion
  remove_premise       remove a premise node with all its edges, scope memberships and capsule
                       references, recording each with its position, for paired sensitivity checks
                       (L-018); restore_premise (add_premise with the recorded parameters) is its
                       exact inverse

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


CAPSULE_REF_FIELDS = ("member_node_ids", "inputs", "outputs")


def remove_premise(record: dict, node_id: str, *, derived_id: str, created: str | None = None) -> dict:
    """Remove a premise node, for paired sensitivity checks (L-018): the same graph with and
    without, for example, a definition premise.

    Everything the node takes part in is removed AND recorded, with its exact position, in
    transform.parameters, so that restore_premise (or add_premise with those parameters)
    rebuilds the original graph exactly, list order included:
      - the node itself (all fields) and its index in graph.nodes;
      - every incident edge (incoming and outgoing, all fields) and its index in graph.edges;
      - every assumption-scope membership (assumption id and position in scope_node_ids);
      - every capsule reference (capsule id, field member_node_ids/inputs/outputs, position).
    Refused when the premise is an assumption's own node or discharging node, or the only
    member of a capsule (removal would leave an invalid graph)."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    idx = next((i for i, n in enumerate(g["nodes"]) if n["id"] == node_id), None)
    if idx is None:
        raise ValueError(f"remove_premise: no node {node_id!r}")
    node = g["nodes"][idx]
    if node["role"] != "premise":
        raise ValueError(f"remove_premise: {node_id!r} is a {node['role']}, not a premise")
    for a in g.get("assumptions", []):
        if node_id in (a["assumption_node_id"], a["discharged_by_node_id"]):
            raise ValueError(f"remove_premise: {node_id!r} is an assumption's own or discharging node")
    for c in g.get("capsules", []):
        if c.get("member_node_ids") == [node_id]:
            raise ValueError(f"remove_premise: {node_id!r} is the only member of capsule {c['capsule_id']!r}")

    removed_edges = [{"index": i, "edge": e} for i, e in enumerate(g["edges"]) if node_id in (e["from"], e["to"])]
    scope_memberships = [{"assumption_node_id": a["assumption_node_id"], "position": pos}
                         for a in g.get("assumptions", [])
                         for pos, x in enumerate(a["scope_node_ids"]) if x == node_id]
    capsule_refs = [{"capsule_id": c["capsule_id"], "field": f, "position": pos}
                    for c in g.get("capsules", []) for f in CAPSULE_REF_FIELDS
                    for pos, x in enumerate(c.get(f, [])) if x == node_id]

    g["nodes"].pop(idx)
    g["edges"] = [e for e in g["edges"] if node_id not in (e["from"], e["to"])]
    for a in g.get("assumptions", []):
        a["scope_node_ids"] = [x for x in a["scope_node_ids"] if x != node_id]
    for c in g.get("capsules", []):
        for f in CAPSULE_REF_FIELDS:
            if f in c:
                c[f] = [x for x in c[f] if x != node_id]
    params = {"node": node_id, "removed_node": node, "node_index": idx, "removed_edges": removed_edges,
              "scope_memberships": scope_memberships, "capsule_refs": capsule_refs}
    return _derived(record, g, "remove_premise", params, derived_id, created,
                    f"Premise {node_id} removed with {len(removed_edges)} edge(s), "
                    f"{len(scope_memberships)} scope membership(s) and {len(capsule_refs)} capsule reference(s).")


def add_premise(record: dict, node: dict, edges: list, *, node_index: int | None = None,
                edge_indices: list | None = None, scope_memberships: list = (), capsule_refs: list = (),
                derived_id: str, created: str | None = None) -> dict:
    """Add a premise node with its edges (each edge must touch the node; all fields kept). The inverse
    of remove_premise: with node_index, edge_indices, scope_memberships and capsule_refs from a
    removal, everything goes back at its original position. Without them the node and edges are
    appended and no memberships are added."""
    _, g0 = _source(record)
    g = copy.deepcopy(g0)
    if node.get("role") != "premise":
        raise ValueError("add_premise: the node must have role 'premise'")
    ids = {n["id"] for n in g["nodes"]}
    nid = node["id"]
    if nid in ids:
        raise ValueError(f"add_premise: node id {nid!r} already exists")
    if edge_indices is not None and len(edge_indices) != len(edges):
        raise ValueError("add_premise: edge_indices must match edges")

    # Order matters (Codex final check of PR #14): reinsert the node FIRST, so an edge whose
    # other endpoint is the premise itself (a self-loop) resolves; then edges, then scope
    # memberships and capsule references. The whole graph is validated only at the end, by
    # check_graph in _derived (which enforces, among others, the capsule cycle rule).
    g["nodes"].insert(len(g["nodes"]) if node_index is None else node_index, copy.deepcopy(node))
    ids.add(nid)
    for e in edges:
        if nid not in (e.get("from"), e.get("to")):
            raise ValueError(f"add_premise: edge {e} does not touch {nid!r}")
        other = e["to"] if e["from"] == nid else e["from"]
        if other not in ids:
            raise ValueError(f"add_premise: edge {e} refers to unknown node {other!r}")
    if edge_indices is None:
        g["edges"] += copy.deepcopy(edges)
    else:
        for i, e in sorted(zip(edge_indices, edges), key=lambda p: p[0]):
            g["edges"].insert(i, copy.deepcopy(e))
    by_assumption = {a["assumption_node_id"]: a for a in g.get("assumptions", [])}
    for m in sorted(scope_memberships, key=lambda m: m["position"]):
        a = by_assumption.get(m["assumption_node_id"])
        if a is None:
            raise ValueError(f"add_premise: no assumption {m['assumption_node_id']!r}")
        a["scope_node_ids"].insert(m["position"], nid)
    by_capsule = {c["capsule_id"]: c for c in g.get("capsules", [])}
    for r in sorted(capsule_refs, key=lambda r: r["position"]):
        c = by_capsule.get(r["capsule_id"])
        if c is None:
            raise ValueError(f"add_premise: no capsule {r['capsule_id']!r}")
        c.setdefault(r["field"], []).insert(r["position"], nid)
    params = {"node": nid, "edges": [[e["from"], e["to"]] for e in edges],
              "scope_memberships": list(scope_memberships), "capsule_refs": list(capsule_refs)}
    return _derived(record, g, "add_premise", params, derived_id, created,
                    f"Premise {nid} added with {len(edges)} edge(s).")


def restore_premise(removal: dict, *, derived_id: str, created: str | None = None) -> dict:
    """Exact inverse of remove_premise: rebuild the original graph from a removal record."""
    t = removal.get("transform", {})
    if t.get("name") != "remove_premise":
        raise ValueError("restore_premise: the record was not produced by remove_premise")
    p = t["parameters"]
    return add_premise(removal, p["removed_node"], [r["edge"] for r in p["removed_edges"]],
                       node_index=p["node_index"], edge_indices=[r["index"] for r in p["removed_edges"]],
                       scope_memberships=p["scope_memberships"], capsule_refs=p["capsule_refs"],
                       derived_id=derived_id, created=created)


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
