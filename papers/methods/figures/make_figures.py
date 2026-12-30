"""Draw the methods paper's three proof-graph figures from the saved W1' test-set records.

Usage, from the atap repository root (Graphviz `dot` on PATH):
    python3 -I papers/methods/figures/make_figures.py
Writes fig1-p9.svg, fig2-g2.svg and fig3-p1.svg (and .png) beside this script. Each graph is
drawn as the encoder delivered it; the waist marks come from the saved profiles in
data/atlas/test-set/w1prime/profiles/, which were computed after the pipeline's reduction."""
import json, subprocess, sys, textwrap
from pathlib import Path

ROOT = Path.cwd()
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts/atlas"))
import moves  # noqa: E402
from gen_mermaid import ROLE_STYLE, check_graph, render as mermaid_render, _mermaid_ids  # noqa: E402

# The atlas palette, from gen_mermaid.py (fill, stroke), so the figures match the repo's Mermaid
# views. Shapes follow gen_mermaid's four shaped roles as closely as Graphviz allows.
FILL = {r: fs[0] for r, fs in ROLE_STYLE.items()}
STROKE = {r: fs[1] for r, fs in ROLE_STYLE.items()}
SHAPE = {"premise": ("polygon, sides=4, skew=0.18, width=0, height=0, margin=\"0.02,0.01\"", "filled"), "assumption": ("box", "rounded,filled"),
         "construction": ("box", "filled"), "assertion": ("box", "rounded,filled"),
         "inference": ("box", "filled"), "algorithm_capsule": ("box", "filled"),
         "contradiction": ("hexagon, width=0, height=0, margin=\"0.02,0.01\"", "filled"), "conclusion": ("box", "filled")}
MARK = "#1f2a8a"   # the waist outline and the highlighted edge: a colour no role uses
ROLE_NAME = {"premise": "premise", "assumption": "assumption", "construction": "construction",
             "assertion": "assertion", "inference": "inference", "contradiction": "contradiction",
             "conclusion": "conclusion", "algorithm_capsule": "algorithm capsule"}

def rec(name):
    return json.load(open(ROOT / f"data/atlas/test-set/w1prime/records/{name}.json", encoding="utf-8"))

def prof(name):
    return json.load(open(ROOT / f"data/atlas/test-set/w1prime/profiles/{name}.w1prime.json", encoding="utf-8"))

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def cluster(graph, name, title, candidates, highlight_edges=(), prefix=""):
    lines = [f'subgraph cluster_{name} {{', f'label=<<b>{esc(title)}</b>>; labelloc=t; fontsize=13; color="#bbbbbb"; style=rounded;']
    cand = {c["node"]: c for c in candidates}
    for n in graph["nodes"]:
        nid = prefix + n["id"]
        lab = "<br/>".join(esc(x) for x in textwrap.wrap(n.get("label", n["id"]), 20))
        sub = n.get("premise_subtype", "")
        role = ROLE_NAME.get(n["role"], n["role"]) + (f": {sub.replace('_', ' ')}" if sub else "")
        shape, style = SHAPE.get(n["role"], ("box", "filled"))
        attrs = [f'shape={shape}', f'fillcolor="{FILL.get(n["role"], "#ffffff")}"',
                 f'color="{STROKE.get(n["role"], "#444444")}"']
        extra = ""
        if n["id"] in cand:
            c = cand[n["id"]]
            if c["w1prime"]:
                attrs += [f'style="{style}"', 'penwidth=4', f'color="{MARK}"']
                extra = f'<br/><font point-size="9" color="{MARK}"><b>W1′ waist, C = {c["C"]}, V = {c["V"]}</b></font>'
            else:
                attrs += [f'style="{style},dashed"', 'penwidth=2.2', 'color="#333333"']
                extra = f'<br/><font point-size="9" color="#333333">candidate, not a waist: C = {c["C"]}, V = {c["V"]}</font>'
        else:
            attrs.append(f'style="{style}"')
        lines.append(f'"{nid}" [label=<<font point-size="8" color="#444444">{n["id"]} · {esc(role)}</font><br/>{lab}{extra}> {" ".join(attrs)}];')
    roles = {n["id"]: n["role"] for n in graph["nodes"]}
    for e in graph["edges"]:
        a, b = e["from"], e["to"]
        style = []
        if roles.get(b) == "assumption":
            style += ['style=dashed', 'color="#aaaaaa"']
        if (a, b) in highlight_edges:
            style += ['penwidth=3', f'color="{MARK}"']
        lines.append(f'"{prefix}{a}" -> "{prefix}{b}" [{" ".join(style)}];')
    lines.append("}")
    return lines

def legend(roles, mark_edge=False):
    """A key: one small node per role drawn in the figure, in its fill and shape, then the
    waist marks and a note on C and V."""
    order = ["premise", "assumption", "construction", "assertion", "inference",
             "algorithm_capsule", "contradiction", "conclusion"]
    lines = ['subgraph cluster_key { label=<<b>Key</b>>; labeljust=l; fontsize=11; color="#cccccc"; style=rounded;']
    prev = None
    row1 = []
    for r in order:
        if r in roles:
            shape, style = SHAPE[r]
            k = f"key_{r}"
            row1.append(k)
            lines.append(f'"{k}" [label="{ROLE_NAME[r]}", shape={shape}, style="{style}", fillcolor="{FILL[r]}", color="{STROKE[r]}", fontsize=9];')
    lines.append(f'"key_waist" [label="W1′ waist", shape=box, style="filled", fillcolor="#ffffff", penwidth=4, color="{MARK}", fontsize=9];')
    lines.append('"key_cand" [label="candidate, not a waist", shape=box, style="filled,dashed", fillcolor="#ffffff", penwidth=2.2, color="#333333", fontsize=9];')
    note = ('C: separate routes into the step<br align="left"/>from the starting points<br align="left"/>'
            'V: separate routes out of it<br align="left"/>to the conclusion<br align="left"/>')
    if mark_edge:
        note = ('dark blue arrow: from the premise<br align="left"/>whose removal, in (b),<br align="left"/>'
                'takes away the waist<br align="left"/>') + note
    lines.append(f'"key_note" [label=<{note}>, shape=plain, style=solid, fillcolor="#ffffff", fontsize=9];')
    lines.append("{rank=same; " + " ".join(f'"{k}"' for k in row1) + "}")
    lines.append('{rank=same; "key_waist" "key_cand" "key_note"}')
    for a, b in zip(row1, row1[1:]):
        lines.append(f'"{a}" -> "{b}" [style=invis];')
    lines.append(f'"{row1[0]}" -> "key_waist" [style=invis];')
    lines.append('"key_waist" -> "key_cand" -> "key_note" [style=invis];')
    lines.append("}")
    return lines

def draw(fname, clusters, key=None):
    src = ["digraph G {", 'graph [rankdir=TB, fontname="Helvetica", nodesep=0.25, ranksep=0.35, newrank=true];',
           'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, margin="0.08,0.04"];',
           'edge [arrowsize=0.6, color="#444444"];']
    for c in clusters:
        src += c
    if key:
        src += key
        sinks = [l.split('"')[1] for c in clusters for l in c if l.startswith('"') and "->" not in l and "· conclusion" in l]
        if sinks:
            src.append(f'"{sinks[0]}" -> "{key[1].split(chr(34))[1]}" [style=invis];')
    src.append("}")
    dot = "\n".join(src)
    (OUT / f"{fname}.dot").write_text(dot, encoding="utf-8")
    for fmt in ("svg", "png"):
        args = ["dot", f"-T{fmt}", "-o", str(OUT / f"{fname}.{fmt}")] + (["-Gdpi=150"] if fmt == "png" else [])
        subprocess.run(args, input=dot.encode("utf-8"), check=True)

# Figure 1: P9, Goedel's diagonal lemma, Claude's encoding: a waist.
r = rec("p9.claude"); p = prof("p9.claude")
g = r["encodings"][0]["graph"]
draw("fig1-p9", [cluster(g, "a", "P9, the diagonal lemma (Claude's encoding)", p["primary"]["candidates"])],
     key=legend({n["role"] for n in g["nodes"]}))

# Figure 3: P1, Cantor 1891, Claude's encoding: the diagonal step is one node; no waist.
r = rec("p1.claude"); p = prof("p1.claude")
g = r["encodings"][0]["graph"]
draw("fig3-p1", [cluster(g, "a", "P1, Cantor 1891 (Claude's encoding)", p["primary"]["candidates"])],
     key=legend({n["role"] for n in g["nodes"]}))

# Figure 2: G2, e is irrational, Claude's encoding, as delivered and without the definition of rational.
r = rec("g2.claude"); p = prof("g2.claude")
enc = r["encodings"][0]
g_full = enc["graph"]
g_minus = moves.remove_premise(enc, "p1", derived_id=f"{enc['encoding_id']}.minus-p1", created="2026-12-30")["graph"]
c_minus = p["single_removals"]["p1"]["candidates"]
draw("fig2-g2", [cluster(g_full, "a", "(a) As encoded", p["primary"]["candidates"], highlight_edges={("p1", "s1")}, prefix="a_"),
                 cluster(g_minus, "b", "(b) Definition of rational (p1) removed", c_minus, prefix="b_")],
     key=legend({n["role"] for n in g_full["nodes"]}, mark_edge=True))

# Mermaid versions of the same graphs, made with the repository's own gen_mermaid.render, for
# viewing on GitHub; the waist marks are added as one extra class.
MD = OUT / "mermaid"
MD.mkdir(exist_ok=True)
def mermaid(name, graph, title, candidates):
    errs = check_graph(graph)
    assert not errs, errs
    mid = _mermaid_ids(graph["nodes"])
    text = mermaid_render(graph, title=title)
    for c in candidates:
        cls = "waist" if c["w1prime"] else "candidate"
        text += f"  class {mid[c['node']]} {cls}\n"
    text += f"  classDef waist stroke:{MARK},stroke-width:5px\n  classDef candidate stroke:#333333,stroke-width:3px,stroke-dasharray:6 4\n"
    (MD / f"{name}.mmd").write_text(text, encoding="utf-8")
    return text
blocks = []
r = rec("p9.claude"); p = prof("p9.claude")
blocks.append(("Figure 1. P9, the diagonal lemma (Claude's encoding)", mermaid("fig1-p9", r["encodings"][0]["graph"], "P9 diagonal lemma, Claude", p["primary"]["candidates"])))
r = rec("g2.claude"); p = prof("g2.claude")
blocks.append(("Figure 2a. G2, e is irrational, as encoded (Claude)", mermaid("fig2a-g2", g_full, "G2 as encoded, Claude", p["primary"]["candidates"])))
blocks.append(("Figure 2b. G2 with the definition of rational removed", mermaid("fig2b-g2", g_minus, "G2 without the definition of rational", c_minus)))
r = rec("p1.claude"); p = prof("p1.claude")
blocks.append(("Figure 3. P1, Cantor 1891 (Claude's encoding)", mermaid("fig3-p1", r["encodings"][0]["graph"], "P1 Cantor 1891, Claude", p["primary"]["candidates"])))
md = ["# Methods paper figures in Mermaid", "",
      "The same graphs as the paper's Figures 1 to 3, rendered by `scripts/atlas/gen_mermaid.py` with the atlas colours and shapes. The W1′ waist has a thick dark-blue outline; a candidate that is not a waist has a dashed outline. The paper's own figures are the Graphviz drawings beside this folder, which also give C and V. Made by `make_figures.py`; do not edit by hand.", ""]
for title, text in blocks:
    md += [f"## {title}", "", "```mermaid", text.rstrip(), "```", ""]
(MD / "README.md").write_text("\n".join(md), encoding="utf-8")
print("wrote", sorted(x.name for x in OUT.iterdir() if x.suffix in (".svg", ".png")), sorted(x.name for x in MD.iterdir()))

