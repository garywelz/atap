#!/usr/bin/env python3
"""Structural profiles of ATAP atlas proof graphs (pipeline version 0.2.0).

Computes, per encoding and scope, size / geometry / role / assumption measures and three waist
measures, after a deterministic, traceable reduction. Definitions follow the Methods & Tools
brief approved by Gary on 2026-11-30 (see the draft PR for the brief and the 21 settled items).

Usage:
    python scripts/atlas/atlas_profile.py FILE.json [--scope SCOPE_ID] [--out-dir data/atlas/profiles]

Inputs: encodings with provenance "new", and derived records whose source encoding is "new" (so
that transformed copies made by moves.py can be profiled). Legacy records are refused.

Preparation pipeline (fixed order; every removed or merged vertex is recorded in `provenance`):
  1. Validate the document (gen_mermaid.schema_errors + check_bundle); stop on failure.
  1b. (0.2.0) Ignore every edge into an `assumption` node, recording each: an assumption is a
     structural root (Gary, 2026-12-24, ledger L-020).
  2. Select the scope; t = its target node. Restrict the graph to t and its ancestors; the
     dropped nodes are recorded as a measure (count and roles).
  3. Contract each capsule (its member nodes) to one node `capsule:<capsule_id>`.
  4. Condense any remaining strongly connected component (warning: proof level should be
     acyclic); a component with any capsule member counts as a capsule.
  5. Structural roots R = in-degree 0; derived nodes N = the rest. G_N = subgraph induced on N.
  6. Relay suppression, candidates in ascending node-id order.
  7. Series contraction, eligible edges in ascending (u, v) order; never across a capsule
     boundary (no capsule at either end); the merged node keeps id t if it absorbs t, else u.
  8. Repeat 6-7 until nothing changes.

Views: "labeled" and "unlabeled". The unlabeled view omits only the role-dependent descriptive
measures (role distribution, role-transition matrix, premise subtypes, roots by role). The
reduction pipeline, capsule protection and the three waist measures are identical in both views.

Documented limitations (also exercised by tests):
  - Derived auxiliary lemma: a derived node fed only by roots enters G_N at in-degree 0, is joined
    to the super-source, and appears as a bypass that can destroy dominance.
  - AND vs OR: edge dependency_type is not used by any measure; identical topologies read as AND
    or as OR give identical measures. The counts of AND/OR edges are reported under `limitations`.

Exploratory measure (Gary, 2026-11-30): the local waist profile. For each derived node u of the
prepared graph, the W1' analysis is rerun with u as the target, on u and its ancestors. The profile
records which nodes are W1' waists for some target, the targets they serve, and their count, in a
separate "exploratory" section. It never changes the binding waist result for the scope's target.

Settled items (Gary, 2026-11-30):
  OI-1  transform_version is null for an original encoding and set for a derived record.
  OI-2  Module renamed from profile.py to atlas_profile.py (it shadowed the standard-library
        `profile` module).
  OI-3  "Size before reduction" is the prepared graph (after steps 2-5); the restricted input
        graph (before capsule contraction) is reported separately as input_size.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_mermaid import check_bundle, check_graph, schema_errors  # noqa: E402

PIPELINE_VERSION = "0.2.0"
ROLES9 = ("source", "premise", "assumption", "construction", "assertion", "inference",
          "algorithm_capsule", "contradiction", "conclusion")
ROLES8 = ROLES9[1:]  # Source is theorem metadata and never a node, so the matrix is 8x8.
PREMISE_SUBTYPES = ("axiom", "definition", "imported_theorem", "imported_lemma", "background_fact", "theorem_condition")
SUPER = "__super_source__"


# --------------------------------------------------------------------------- preparation


@dataclass
class Prepared:
    graph: dict                      # original graph record (not modified)
    target: str                      # original target node id
    t: str                           # target id in the working graph
    restricted: list                 # original node ids kept by step 2 (sorted)
    dropped: list                    # original node ids dropped by step 2 (sorted)
    G0: nx.DiGraph                   # after steps 2-5 (before reduction)
    G: nx.DiGraph                    # after steps 6-8 (reduced)
    roots: list                      # structural roots (sorted)
    initial_members: set             # original ids of derived nodes with in-degree 0 in G_N (step 5)
    provenance: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    tr_edges_removed: int | None = None
    tr_edges_before: int | None = None


def _add_node(G, nid, role, members, roles, capsule):
    G.add_node(nid, role=role, members=sorted(members), roles=sorted(roles), capsule=capsule)


def _merge_into(G, keep, other, provenance, step, rule):
    """Merge node `other` into `keep` (edges re-pointed, attributes combined)."""
    a, b = G.nodes[keep], G.nodes[other]
    preds = (set(G.predecessors(keep)) | set(G.predecessors(other))) - {keep, other}
    succs = (set(G.successors(keep)) | set(G.successors(other))) - {keep, other}
    members = a["members"] + b["members"]
    roles = a["roles"] + b["roles"]
    provenance.append({"step": step, "rule": rule, "into": keep, "absorbed": other,
                       "absorbed_members": list(b["members"]), "absorbed_roles": list(b["roles"])})
    G.remove_node(other)
    for p in sorted(preds):
        G.add_edge(p, keep)
    for s in sorted(succs):
        G.add_edge(keep, s)
    a["members"], a["roles"] = sorted(members), sorted(roles)
    a["capsule"] = a["capsule"] or b["capsule"]


def used_edges(graph: dict) -> list:
    """The edges every measure reads: all edges except those into an `assumption` node, which step 1b
    ignores (pipeline 0.2.0). Raw edge counts are reported separately as `ignored_edges_into_assumptions`."""
    roles = {n["id"]: n["role"] for n in graph["nodes"]}
    return [e for e in graph["edges"] if roles[e["to"]] != "assumption"]


def prepare(graph: dict, target: str, *, transitive_reduction: bool = False,
            reduce: bool = True, validate: bool = True) -> Prepared:
    """Steps 2-8 for one graph and one target node. Step 1 (document validation) is done by the
    caller; `validate` re-checks the single graph. `validate=False` exists only so tests can
    exercise the step-4 warning branch, which valid input never reaches."""
    if validate:
        errs = check_graph(graph)
        if errs:
            raise ValueError("graph checks failed:\n  " + "\n  ".join(errs))
    nodes = {n["id"]: n for n in graph["nodes"]}
    if target not in nodes:
        raise ValueError(f"scope target {target!r} is not a node of the graph")
    provenance: list = []
    warnings: list = []

    # Step 1b (pipeline 0.2.0): an assumption is a structural root. Any edge into an `assumption`
    # node is ignored, and each one is recorded, so that a supposition is never read as a derived
    # step (ledger L-014, L-020).
    full = nx.DiGraph()
    full.add_nodes_from(sorted(nodes))
    for a, b in sorted((e["from"], e["to"]) for e in graph["edges"]):
        if nodes[b]["role"] == "assumption":
            provenance.append({"step": "1b", "rule": "edge-into-assumption-ignored", "removed_edge": [a, b]})
            continue
        full.add_edge(a, b)

    # Step 2: restrict to t and its ancestors.
    keep = sorted(nx.ancestors(full, target) | {target})
    dropped = sorted(set(nodes) - set(keep))
    for d in dropped:
        provenance.append({"step": 2, "rule": "not-an-ancestor-of-t", "removed": d, "role": nodes[d]["role"]})
    keep_set = set(keep)

    # Step 3: contract capsules.
    owner = {}
    for c in sorted(graph.get("capsules", []), key=lambda c: c["capsule_id"]):
        present = [m for m in c.get("member_node_ids", []) if m in keep_set]
        if present:
            for m in present:
                owner[m] = f"capsule:{c['capsule_id']}"
    G = nx.DiGraph()
    groups = defaultdict(list)
    for nid in keep:
        groups[owner.get(nid, nid)].append(nid)
    for gid in sorted(groups):
        mem = groups[gid]
        if gid.startswith("capsule:"):  # node ids cannot contain ':', so no clash with real ids
            _add_node(G, gid, "algorithm_capsule", mem, [nodes[m]["role"] for m in mem], True)
            provenance.append({"step": 3, "rule": "capsule-contraction", "into": gid,
                               "absorbed_members": sorted(mem), "absorbed_roles": sorted(nodes[m]["role"] for m in mem)})
        else:
            _add_node(G, gid, nodes[gid]["role"], mem, [nodes[gid]["role"]], False)
    for a, b in sorted(full.subgraph(keep).edges()):
        ga, gb = owner.get(a, a), owner.get(b, b)
        if ga != gb:
            G.add_edge(ga, gb)
    t = owner.get(target, target)

    # Step 4: condense remaining strongly connected components.
    for comp in sorted((sorted(c) for c in nx.strongly_connected_components(G) if len(c) > 1)):
        head = comp[0]
        warnings.append(f"step 4: cycle at proof level condensed into {head!r}: {comp} "
                        "(proof level should be acyclic)")
        for other in comp[1:]:
            _merge_into(G, head, other, provenance, 4, "scc-condensation")
        if t in comp:
            t = head
        G.nodes[head]["role"] = "algorithm_capsule" if G.nodes[head]["capsule"] else G.nodes[head]["role"]

    tr_removed = tr_before = None
    if transitive_reduction:
        tr = nx.transitive_reduction(G)
        tr_before = G.number_of_edges()
        gone = sorted(set(G.edges()) - set(tr.edges()))
        tr_removed = len(gone)
        for e in gone:
            G.remove_edge(*e)
            provenance.append({"step": "4b", "rule": "transitive-reduction", "removed_edge": list(e)})

    # Step 5: roots and derived nodes.
    roots = sorted(n for n in G if G.in_degree(n) == 0)
    root_set = set(roots)
    initial_members = _initial_members(G, root_set)
    G0 = G.copy()

    if reduce and t not in root_set:
        _reduce(G, t, root_set, provenance)

    return Prepared(graph=graph, target=target, t=t, restricted=keep, dropped=dropped, G0=G0, G=G,
                    roots=roots, initial_members=initial_members, provenance=provenance,
                    warnings=warnings, tr_edges_removed=tr_removed, tr_edges_before=tr_before)


def _initial_members(G, roots):
    """Original ids of derived nodes with in-degree 0 in G_N (used to classify initial waists)."""
    out = set()
    for n in G:
        if n not in roots and not any(p not in roots for p in G.predecessors(n)):
            out.update(G.nodes[n]["members"])
    return out


def _derived_preds(G, x, roots):
    return sorted(p for p in G.predecessors(x) if p not in roots)


def _reduce(G, t, roots, provenance):
    """Steps 6-8. Roots never change: removals and merges only touch derived nodes."""
    rnd = 0
    while True:
        rnd += 1
        changed = False
        # Step 6: relay suppression.
        for x in sorted(G.nodes):
            if x not in G or x in roots or x == t or G.nodes[x]["capsule"]:
                continue
            dp = _derived_preds(G, x, roots)
            root_in = [p for p in G.predecessors(x) if p in roots]
            succ = sorted(G.successors(x))  # successors of a node are never roots
            if len(dp) == 1 and len(succ) == 1 and not root_in:
                u, v = dp[0], succ[0]
                if not G.has_edge(u, v):
                    provenance.append({"step": 6, "round": rnd, "rule": "relay-suppression", "removed": x,
                                       "removed_members": list(G.nodes[x]["members"]),
                                       "removed_roles": list(G.nodes[x]["roles"]), "added_edge": [u, v]})
                    G.remove_node(x)
                    G.add_edge(u, v)
                    changed = True
        # Step 7: series contraction, smallest eligible edge first, re-evaluated after each merge.
        while True:
            eligible = None
            for u, v in sorted(G.edges()):
                if u in roots or v in roots:
                    continue
                if G.nodes[u]["capsule"] or G.nodes[v]["capsule"]:
                    continue  # never contract across a capsule boundary
                if G.out_degree(u) == 1 and len(_derived_preds(G, v, roots)) == 1:
                    eligible = (u, v)
                    break
            if eligible is None:
                break
            u, v = eligible
            keep, other = (t, u) if v == t else (u, v)
            _merge_into(G, keep, other, provenance, 7, "series-contraction")
            provenance[-1]["round"] = rnd
            provenance[-1]["edge"] = [u, v]
            changed = True
        if not changed:
            break


# --------------------------------------------------------------------------- measures


def _levels(G):
    lvl = {}
    for n in nx.topological_sort(G):
        preds = list(G.predecessors(n))
        lvl[n] = 0 if not preds else 1 + max(lvl[p] for p in preds)
    return lvl


def _hist(values):
    c = Counter(values)
    return {str(k): c[k] for k in sorted(c)}


def size_geometry(G, roots):
    n, e = G.number_of_nodes(), G.number_of_edges()
    r = [x for x in G if x in roots]
    lvl = _levels(G) if n else {}
    depth = max(lvl.values()) if lvl else 0
    widths = [0] * (depth + 1) if n else []
    for v in lvl.values():
        widths[v] += 1
    branching = sum(1 for x in G if G.out_degree(x) >= 2)
    merging = sum(1 for x in G if G.in_degree(x) >= 2)
    caps = [x for x in G if G.nodes[x]["capsule"]]
    derived = n - len(r)
    maxw = max(widths) if widths else 0
    return {
        "raw": {
            "nodes": n, "edges": e, "roots": len(r), "derived": derived, "depth": depth,
            "width_by_level": widths, "max_width": maxw,
            "in_degree": _hist(G.in_degree(x) for x in G), "out_degree": _hist(G.out_degree(x) for x in G),
            "branching_nodes": branching, "merging_nodes": merging,
            "capsules": len(caps), "capsule_sizes": sorted(len(G.nodes[c]["members"]) for c in caps),
        },
        "normalized": {
            "depth": 0.0 if n <= 1 else depth / (n - 1),
            "max_width": maxw / n if n else 0.0,
            "width_by_level": [w / n for w in widths] if n else [],
            "branching_nodes": branching / n if n else 0.0,
            "merging_nodes": merging / n if n else 0.0,
            "capsules_per_derived": len(caps) / derived if derived else 0.0,
        },
    }


def role_measures(graph, restricted, roots_G0, G0):
    nodes = {n["id"]: n for n in graph["nodes"]}
    keep = set(restricted)
    dist = Counter(nodes[x]["role"] for x in keep)
    matrix = {a: {b: 0 for b in ROLES8} for a in ROLES8}
    for e in used_edges(graph):
        if e["from"] in keep and e["to"] in keep:
            matrix[nodes[e["from"]]["role"]][nodes[e["to"]]["role"]] += 1
    subtypes = Counter(nodes[x].get("premise_subtype", "unspecified") for x in keep if nodes[x]["role"] == "premise")
    by_role = defaultdict(list)
    for r in roots_G0:
        by_role[G0.nodes[r]["role"]].append(r)
    return {
        "role_distribution": {r: dist.get(r, 0) for r in ROLES9},
        "role_distribution_note": "source is always 0: Source is theorem metadata, never a node",
        "role_transition_matrix": matrix,
        "role_transition_matrix_note": "8x8 over the roles that occur as nodes (Source is never a node); "
                                       "computed on the graph before capsule contraction and reduction; "
                                       "rows = from-role, columns = to-role; recorded only, not interpreted",
        "premise_subtypes": {s: subtypes.get(s, 0) for s in PREMISE_SUBTYPES + ("unspecified",)},
        "roots_by_role": {r: sorted(by_role[r]) for r in sorted(by_role)},
    }


def assumption_measures(graph, restricted):
    keep = set(restricted)
    recs = [a for a in graph.get("assumptions", []) if a["assumption_node_id"] in keep]
    depth = Counter()
    for a in recs:
        for s in a["scope_node_ids"]:
            if s in keep:
                depth[s] += 1
    return {"introduced": len(recs),
            "discharged": sum(1 for a in recs if a["discharged_by_node_id"] in keep),
            "max_nesting_depth": max(depth.values()) if depth else 0}


def disjoint_path_set(G, s, t):
    """A maximum set of internally vertex-disjoint s->t paths, each as a list of vertices from s to
    t (networkx max-flow on a split graph, then flow decomposition). A direct edge s->t counts as
    one path. The count is unique; the particular paths are one valid choice, made
    deterministically by following successors in sorted order."""
    if s == t:
        raise ValueError("s == t")
    aux = nx.DiGraph()
    def out(v):
        return v if v in (s, t) else (v, "out")
    def inn(v):
        return v if v in (s, t) else (v, "in")
    for v in G:
        if v not in (s, t):
            aux.add_edge(inn(v), out(v), capacity=1)
    for a, b in G.edges():
        aux.add_edge(out(a), inn(b), capacity=1)
    if s not in aux or t not in aux:
        return []
    value, flow = nx.maximum_flow(aux, s, t)
    paths = []
    for _ in range(int(value)):
        node, path = s, [s]
        while node != t:
            nxt = next(w for w in sorted(flow[node], key=str) if flow[node][w] > 0)
            flow[node][nxt] -= 1
            node = nxt
            v = node if node in (s, t) else node[0]
            if node in (s, t) or node[1] == "in":
                path.append(v)
        paths.append(path)
    return sorted(paths, key=lambda p: [str(x) for x in p])


def disjoint_paths(G, s, t):
    """Number of internally vertex-disjoint s->t paths. A direct edge s->t counts as one path."""
    return len(disjoint_path_set(G, s, t))


def _dominators(H, start, target):
    """Strict dominators of target from start (excluding start and target), nearest first,
    plus the immediate-dominator map."""
    idom = nx.immediate_dominators(H, start)
    idom = {k: v for k, v in idom.items() if k != start}
    if target not in idom:
        return [], idom
    chain, x = [], idom[target]
    while x != start:
        chain.append(x)
        x = idom[x]
    return chain, idom


def waist_measures(p: Prepared):
    G, t, roots = p.G, p.t, set(p.roots)
    if t in roots:
        return {"status": "t is a structural root: it has no inputs, so there are no derived nodes "
                          "upstream and no waist", "target": t, "dominators_of_t": [], "candidates": [],
                "capsule_bottleneck": [], "capsule_w1prime": [], "noncapsule_w1prime": [],
                "dominator_tree": {}}
    N = [x for x in G if x not in roots]
    GN = G.subgraph(N).copy()
    H = GN.copy()
    H.add_node(SUPER)
    for x in sorted(GN):
        if GN.in_degree(x) == 0:
            H.add_edge(SUPER, x)
    doms, idom = _dominators(H, SUPER, t)
    full = G.copy()
    full.add_node(SUPER)
    for r in sorted(roots):
        full.add_edge(SUPER, r)
    cands = []
    for w in doms:
        c_paths = [path[1:] for path in disjoint_path_set(full, SUPER, w)]  # drop the super-source
        v_paths = disjoint_path_set(G, w, t)
        C, V = len(c_paths), len(v_paths)
        cap = G.nodes[w]["capsule"]
        cands.append({"node": w, "capsule": cap, "B": True, "C": C, "V": V,
                      "w1prime": C >= 2 and V >= 2,
                      "position": "initial" if set(G.nodes[w]["members"]) & p.initial_members else "interior",
                      "members": G.nodes[w]["members"], "roles": G.nodes[w]["roles"],
                      # What makes it qualify (or not): one maximum set of disjoint paths each way.
                      # C inputs: the root that starts each converging path and the first derived
                      # node it enters (the candidate itself if the root feeds it directly).
                      "C_paths": c_paths,
                      "C_inputs": [{"root": cp[0], "entry": cp[1] if len(cp) > 1 else w,
                                    "root_roles": G.nodes[cp[0]]["roles"]} for cp in c_paths],
                      # V outputs: the first node after the candidate on each diverging path.
                      "V_paths": v_paths,
                      "V_first_nodes": [vp[1] for vp in v_paths]})
    status = "ok" if doms else "no derived dominator of t"
    return {
        "status": status,
        "target": t,
        "dominator_tree": {k: ("super-source" if v == SUPER else v) for k, v in sorted(idom.items())},
        "dominators_of_t": doms,
        "candidates": cands,
        "capsule_bottleneck": [c["node"] for c in cands if c["capsule"]],
        "capsule_w1prime": [c["node"] for c in cands if c["capsule"] and c["w1prime"]],
        "noncapsule_w1prime": [c["node"] for c in cands if not c["capsule"] and c["w1prime"]],
    }


def local_waist_profile(p: Prepared):
    """Exploratory: rerun the W1' analysis with each derived node u of the prepared graph as the
    target, on u and its ancestors (steps 5-8 then the waist analysis). Never changes the binding
    result for the scope's own target."""
    G0, roots = p.G0, set(p.roots)
    serves: dict = {}
    analyzed = 0
    for u in sorted(x for x in G0 if x not in roots):
        sub = G0.subgraph(nx.ancestors(G0, u) | {u}).copy()
        # An ancestor-closed subgraph keeps every in-degree, so its roots are the global roots in it.
        sub_roots = sorted(x for x in sub if sub.in_degree(x) == 0)
        q = Prepared(graph=p.graph, target=u, t=u, restricted=[], dropped=[], G0=sub.copy(), G=sub,
                     roots=sub_roots, initial_members=_initial_members(sub, set(sub_roots)))
        _reduce(sub, u, set(sub_roots), q.provenance)
        analyzed += 1
        for c in waist_measures(q)["candidates"]:
            if c["w1prime"]:
                entry = serves.setdefault(c["node"], {"node": c["node"], "capsule": c["capsule"],
                                                      "members": c["members"], "targets": []})
                entry["targets"].append(u)
    waists = [serves[k] for k in sorted(serves)]
    return {
        "note": "exploratory: W1' analysis repeated with each derived node of the prepared graph as "
                "target (on its ancestors); never changes the binding waist result for the scope's target",
        "targets_analyzed": analyzed,
        "waists": waists,
        "count": len(waists),
    }


def original_w1(p_unreduced: Prepared):
    """Original W1: plain dominance of t in the full graph (capsules contracted; no relay
    suppression or series contraction), from a super-source joined to all roots."""
    G, t = p_unreduced.G0, p_unreduced.t
    if t in set(p_unreduced.roots):
        return {"status": "t is a structural root", "dominators_of_t": []}
    H = G.copy()
    H.add_node(SUPER)
    for r in p_unreduced.roots:
        H.add_edge(SUPER, r)
    doms, _ = _dominators(H, SUPER, t)
    return {"status": "ok" if doms else "no dominator of t",
            "dominators_of_t": [{"node": d, "capsule": G.nodes[d]["capsule"], "root": d in set(p_unreduced.roots)}
                                for d in doms]}


def _graph_listing(G):
    nodes = [{"id": x, "capsule": G.nodes[x]["capsule"], "members": G.nodes[x]["members"],
              "roles": G.nodes[x]["roles"]} for x in sorted(G)]
    return {"nodes": nodes, "edges": [list(e) for e in sorted(G.edges())]}


def _structure(p: Prepared):
    """View-independent: the pipeline, capsule protection and waists are the same in both views."""
    before, after = size_geometry(p.G0, set(p.roots)), size_geometry(p.G, set(p.roots))
    n0, n1 = before["raw"]["nodes"], after["raw"]["nodes"]
    absorbed_t = [e for e in p.provenance if e.get("rule") == "series-contraction" and e["into"] == p.t]
    out = {
        "before_reduction": before,
        "after_reduction": after,
        "fraction_nodes_removed_by_reduction": (n0 - n1) / n0 if n0 else 0.0,
        "absorbed_into_t": {
            "count": sum(len(e["absorbed_members"]) for e in absorbed_t),
            "members": sorted(m for e in absorbed_t for m in e["absorbed_members"]),
            "roles": sorted(r for e in absorbed_t for r in e["absorbed_roles"]),
        },
        "waist": waist_measures(p),
        "reduced_graph": _graph_listing(p.G),
    }
    return out


def profile_graph(graph: dict, target: str) -> dict:
    """All measures for one graph and target, both views, plus sensitivity variants."""
    p = prepare(graph, target)
    p_tr = prepare(graph, target, transitive_reduction=True)
    p_w1 = prepare(graph, target, reduce=False)
    nodes = {n["id"]: n for n in graph["nodes"]}
    kept = set(p.restricted)
    edges = used_edges(graph)
    input_size = {"nodes": len(p.restricted),
                  "edges": sum(1 for e in edges if e["from"] in kept and e["to"] in kept)}
    dep = Counter(e.get("dependency_type", "AND") for e in edges if e["from"] in kept and e["to"] in kept)
    ignored = [pr["removed_edge"] for pr in p.provenance if pr.get("rule") == "edge-into-assumption-ignored"]
    common = {
        "input_size": input_size,
        "ignored_edges_into_assumptions": {"count": len(ignored), "edges": ignored,
                                           "note": "step 1b (pipeline 0.2.0): read as absent by every measure, "
                                                   "including input_size, the role-transition matrix and AND/OR counts"},
        "dropped_not_ancestor_of_t": {"count": len(p.dropped),
                                      "roles": dict(sorted(Counter(nodes[d]["role"] for d in p.dropped).items()))},
        "assumptions": assumption_measures(graph, p.restricted),
        "provenance": p.provenance,
        "warnings": p.warnings,
        "limitations": {"dependency_types": {"AND": dep.get("AND", 0), "OR": dep.get("OR", 0)},
                        "note": "dependency_type is not used by any measure (AND/OR limitation)"},
    }
    tr_block = _structure(p_tr)
    tr_block["fraction_edges_removed_by_transitive_reduction"] = (
        p_tr.tr_edges_removed / p_tr.tr_edges_before if p_tr.tr_edges_before else 0.0)
    tr_block["edges_removed_by_transitive_reduction"] = p_tr.tr_edges_removed
    common["structure"] = _structure(p)
    common["sensitivity"] = {"transitive_reduction": tr_block, "original_w1": original_w1(p_w1)}
    common["exploratory"] = {"local_waist_profile": local_waist_profile(p)}
    # The unlabeled view omits only the role-dependent descriptive measures (role distribution,
    # role-transition matrix, premise subtypes, roots by role); everything else is identical.
    labeled = copy.deepcopy(common)
    labeled["roles"] = role_measures(graph, p.restricted, p.roots, p.G0)
    return {"labeled": labeled, "unlabeled": copy.deepcopy(common)}


# --------------------------------------------------------------------------- documents


def _records(doc):
    if doc.get("record_type") == "bundle":
        return doc.get("encodings", []), doc.get("derived", []), doc.get("scopes", [])
    rt = doc.get("record_type")
    return ([doc] if rt == "encoding" else []), ([doc] if rt == "derived" else []), ([doc] if rt == "scope" else [])


def profile_document(doc: dict, scope_id: str | None = None) -> list[dict]:
    """Step 1 (validation) and step 2 (scope selection) for a whole atlas document."""
    encs, ders, scopes = _records(doc)
    legacy = [e["encoding_id"] for e in encs if e.get("provenance") == "legacy"]
    if legacy and not any(e.get("provenance") == "new" for e in encs) and not ders:
        raise ValueError(f"refused: legacy encoding(s) {legacy} are archived records, not atlas data; "
                         "only encodings with provenance 'new' are profiled")
    errors = schema_errors(doc) + check_bundle(doc)
    if errors:
        raise ValueError("step 1 validation failed:\n  " + "\n  ".join(errors))
    enc_by_id = {e["encoding_id"]: e for e in encs}
    jobs = []
    for e in encs:
        if e.get("provenance") == "new":
            jobs.append((e["encoding_id"], e["graph"], e["encoding_id"], None))
    for d in ders:
        src = enc_by_id.get(d["source_encoding_id"])
        if src is None or src.get("provenance") != "new":
            raise ValueError(f"refused: derived record {d['derived_id']!r} needs its source encoding "
                             f"{d['source_encoding_id']!r} (provenance 'new') in the same bundle")
        jobs.append((d["derived_id"], d["graph"], d["source_encoding_id"], d["transform"]))
    out = []
    for rec_id, graph, src_enc, transform in jobs:
        ids = {n["id"] for n in graph["nodes"]}
        for s in sorted((s for s in scopes if s["encoding_id"] == src_enc), key=lambda s: s["scope_id"]):
            if scope_id and s["scope_id"] != scope_id:
                continue
            if s["target_node_id"] not in ids:
                print(f"warning: scope {s['scope_id']!r} skipped for {rec_id!r}: target node "
                      f"{s['target_node_id']!r} is not in its graph", file=sys.stderr)
                continue
            out.append({
                "pipeline_version": PIPELINE_VERSION,
                "record_id": rec_id,
                "source_encoding_id": src_enc,
                "transform": transform,
                "transform_version": transform["version"] if transform else None,
                "scope_id": s["scope_id"],
                "target_node_id": s["target_node_id"],
                "target_kind": s["target_kind"],
                "views": profile_graph(graph, s["target_node_id"]),
            })
    for leg in legacy:
        print(f"note: legacy encoding {leg!r} skipped (archived record, not atlas data)", file=sys.stderr)
    return out


DRY_RUN_PARTS = ("data", "atlas", "raw", "dry-runs")


def is_dry_run_path(path: Path) -> bool:
    """True if the path lies under data/atlas/raw/dry-runs/ (rehearsals, never atlas data)."""
    parts = [p.lower() for p in Path(path).resolve().parts]
    n = len(DRY_RUN_PARTS)
    return any(tuple(parts[i:i + n]) == DRY_RUN_PARTS for i in range(len(parts) - n + 1))


def dumps(profile: dict) -> str:
    return json.dumps(profile, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Structural profiles of atlas proof graphs.")
    ap.add_argument("file", type=Path)
    ap.add_argument("--scope")
    ap.add_argument("--out-dir", type=Path, default=Path("data/atlas/profiles"))
    args = ap.parse_args(argv)
    if is_dry_run_path(args.file):
        print(f"refused: {args.file} is under data/atlas/raw/dry-runs/. Dry runs are rehearsals, not "
              "atlas data, and are never profiled as atlas data (OPERATOR_GUIDE.md §3).", file=sys.stderr)
        return 1
    doc = json.loads(args.file.read_text(encoding="utf-8"))
    try:
        profiles = profile_document(doc, args.scope)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    if not profiles:
        what = f"scope {args.scope!r}" if args.scope else "any scope"
        print(f"nothing profiled: no new encoding or derived record matched {what} in {args.file}", file=sys.stderr)
        return 1
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for pr in profiles:
        path = args.out_dir / f"{pr['record_id']}__{pr['scope_id']}.json"
        path.write_text(dumps(pr), encoding="utf-8", newline="\n")
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
