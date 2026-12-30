# Proof Graphs as Measurements: A Blind, Pre-registered Protocol for Encoding Informal Proofs, with a First Application to Diagonal Arguments

**Gary Welz**
New Media Lab, The Graduate Center, City University of New York
ORCID 0009-0005-7806-0892

*Preprint, version 1, 30 December 2026. Licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Every result cited below is recorded in the
public atap repository; section 11 lists where.*

---

## Abstract

It is natural to hope that if every proof were drawn in one standard way, the features that
mathematicians recognize at a glance, such as the diagonal step in Cantor's argument, would show
up as recognizable shapes. We report what happened when we tried to take that hope seriously.
We treat a proof graph not as a picture of a proof but as a measurement of it, made by an
encoder working under fixed rules. We give a data format for axiomatic theories, algorithms and
proofs as labelled directed graphs; a self-contained encoder packet that lets two blind encoders
from different model families encode the same published proof; a structural measure, the W1′
waist, fixed in code before any test data were seen; and a framework of permitted
transformations against which measures are to be judged. A calibration on three short proofs
showed that encoders agree on a proof's overall shape but can disagree on a single arrow, and
that one arrow can decide whether a waist is present. A pre-registered exploratory case series on
fifteen arguments then asked whether a waist tracks a proof's logical role (refuting a
correspondence) or its method (the diagonal pattern). On the seven cases that separate the two
hypotheses, the pattern favors the method hypothesis, 5 to 2, a count that rests on one
eligibility judgment and is reported with every departure from the pre-registration. On the
eight other cases, none of the four diagonal refutations has an agreed waist, although both
hypotheses predict one. The standard form we hoped for does not come for free. What survives is
a more modest program: name the ways a proof may be redrawn, and trust only the features that
survive them.

---

## 1. Introduction

Ask a mathematician what makes Cantor's argument a diagonal argument, and they will point:
there, where a new number is built by changing the n-th digit of the n-th row. It is natural to
hope that this "there" can be made exact. Draw every proof in one standard way, and the diagonal
step should show up as a shape you can recognize. We started with that hope. It did not survive
intact, and the reasons are more interesting than the hope.

Mathematics has no standard form for proofs in general. Whether two proofs are "the same" is
the question Hilbert set aside as a possible twenty-fourth problem [Thiele 2003], and the partial
answers since then hold only for fragments of logic (section 2). Two careful encoders, drawing
the same proof by the same rules, can disagree about a single arrow, and that one arrow can
decide whether the shape is there (sections 6 to 8). And, as Laurie Kirby pointed out in
correspondence about an earlier version of this work, the diagonal step often fits inside a
single box of the drawing, where no shape can show it (section 10 asks why something so easy
to describe is so hard to draw). What survives is a humbler goal: say
which ways of redrawing a proof we allow, and trust only the features that survive them.

This paper sets out that program and its first test. An earlier manuscript [Welz 2026] drew
fourteen proofs as graphs and read structure off the drawings. Kirby's objection to it was that
the person drawing a proof graph has wide latitude: almost any proof can be cast with or without
a contradiction node, steps can be split or merged, and counts of nodes and edges then mean
little. We take that objection as our subject. A proof graph is a measurement; the encoder is
the instrument; and the questions become the ones any measurement faces: how reliable is it,
what does the instrument see and miss, and were the rules fixed before the data were read?

**Contributions.**

1. **A representation and data format** (section 3): axiomatic theories as dependency graphs,
   algorithms as directed graphs that may contain cycles, and proofs as acyclic justification
   graphs that embed algorithms as capsules, stored in a JSON schema with a fixed role
   vocabulary.
2. **A blind encoding protocol** (section 4) for proofs as they are published: a cited source, a
   self-contained packet that names no research question, two encoders from different model
   families, an exposure declaration, and graphs scored as delivered.
3. **Measures and an invariance framework** (section 5): the W1′ waist, defined in code, reported
   with and without definition premises, beside sensitivity variants; and three classes of
   permitted transformation against which any measure should be judged.
4. **A calibration** (section 6) showing where encoders diverge, and a **pre-registered
   exploratory case series** (sections 7 and 8) on fifteen arguments, reported with every
   departure, including the ones that cut against our expectations.

All schema, packet, code, encodings, profiles and session logs are public (section 11).

---

## 2. Related work

**Identity of proofs.** Hilbert's notes for his 1900 address contain a twenty-fourth problem, on
criteria for the simplicity of proofs and for when two proofs are the same [Thiele 2003]. The
best-developed answers identify proofs up to normalization. In intuitionistic natural deduction
every derivation reduces to a unique normal form [Prawitz 1965], and proof nets give canonical
representatives for proofs in multiplicative linear logic [Girard 1987]. For classical logic the
obvious categorical semantics collapse: a cartesian closed category with a dualizing object is a
preorder (Joyal's lemma; see [Lambek and Scott 1986, Part I]), so every two proofs of
a formula would be identified. Došen surveys the options [Došen 2003]. These results concern formal derivations in
a fixed calculus. Our objects are informal proofs as published, which no calculus fixes, so we
do not seek a normal form; we borrow the question of which transformations should leave a proof
"the same" (section 5).

**Diagonal arguments.** Lawvere showed that Cantor's theorem, Gödel's incompleteness theorem,
Tarski's undefinability theorem and related results are instances of one fixed-point theorem in
cartesian closed categories [Lawvere 1969]; Yanofsky gives an accessible account [Yanofsky
2003]. That account places the common structure in a point-surjective map and an endomorphism
without fixed points, not in the shape of the written proof. Whether the written proofs share a
shape is the empirical question of section 7.

**Proof assistants.** Lean 4 [de Moura and Ullrich 2021] and its library Mathlib [mathlib
Community 2020] record every dependency of a formal proof. Tools such as Lean blueprints,
Paperproof and LeanDojo [Yang et al. 2023] draw or extract dependency structure from formal
proofs. Formal proofs are often different arguments from the published ones; we treat a Lean
proof as a further encoding to compare with, not as the ground truth (section 9).

**Reliability and pre-registration.** Agreement between independent coders is the standard test
of a coding scheme in the social sciences [Cohen 1960; Krippendorff 2018]. Pre-registration
separates hypotheses fixed in advance from those suggested by the data [Nosek et al. 2018]. We
apply both to the encoding of proofs, with large language models as the coders.

---

## 3. The representation

**Three graph types.** An *axiomatic theory* is a directed acyclic graph of axioms, definitions
and theorems, with an edge from each item to those that use it. An *algorithm* is a directed
graph that may contain cycles. A *proof* is an acyclic justification graph: an edge from A to B
means that B depends on, follows from, or uses A. Where a proof contains a self-contained
procedure with its own inputs and outputs, that procedure is an *algorithm capsule*: its steps are
ordinary nodes carrying one capsule identifier, and cycles may appear only among them.

**Roles.** The vocabulary has nine roles. One, *source*, is metadata about the theorem and not a
graph node; the other eight are graph roles: premise, assumption, construction, assertion,
inference, algorithm capsule, contradiction and conclusion. The premise role was added to the
manuscript's original vocabulary when its figures were found to have no role for established
facts used but not proved (ledger L-001). A premise is never discharged; an assumption is, and
carries a recorded scope. A premise has a subtype: axiom, definition, imported theorem, imported
lemma, background fact, or theorem condition.

**Acyclicity.** Induction is drawn without a back-edge: the inductive hypothesis is an assumption
scoped to the inductive step and discharged there, and the induction principle is a premise
(L-002). The checker rejects any cycle outside a capsule.

**Edge semantics.** Edges carry a dependency type, AND by default or OR where a step needs only
one of several alternatives. The measures below ignore it, so AND and OR read the same; this is a
documented limit of the pipeline. We record the edge semantics explicitly because a structural
comparison is meaningful only between graphs whose edges mean the same thing (L-007).

**Format.** Every record is JSON valid against a published schema (schema 0.1.0); Mermaid
diagrams are generated from it, never edited by hand.

---

## 4. Data model and encoding protocol

**Records.** A *theorem* records what is proved. An *argument* is one proof, or one variant of a
proof, from one cited source, with its edition and pages. An *encoding* is one encoder's graph of
one argument; once accepted it is never modified. A *scope* names the node an encoding is
measured up to: the conclusion, or a designated lemma. Every transformation produces a separate
*derived* record that names its source encoding, the transformation and its version.

**The encoder packet.** An encoder receives exactly two things: a self-contained packet
(version 0.4.0) and the source text of one proof. The packet gives the roles, the edge rule, the
capsule rule, how to encode assumptions, contradiction, induction and cases, the level of detail
(one node per inference, as the source divides them), the output format with a template, a
checklist, and three closing questions: did you see any material from this project, what did
you look up, and which instructions were unclear? It names no hypothesis, grid or measure; a
test in the repository checks that it contains none of the forbidden terms.

**Definitions.** Every definition a step relies on gets a premise node, even when the source does
not state it. A step relies on a definition when it moves between a claim and its defining
conditions, in either direction; mere use of a defined term does not count. This rule was fixed
after two rehearsal encodings of the same proof differed in exactly this respect (L-018).

**The assumption rule.** An assumption node has no incoming edges: it is supposed, not derived.
Edges for the objects or definitions it mentions go into the first step that uses it. This rule
was added after the calibration (section 6), because edges into assumptions explained several
disagreements between encoders and broke the profiler's treatment of assumptions as roots. It
was chosen after seeing that it produces agreement, and we say so wherever it matters (L-020).

**Blinding.** The repository is public, so blindness is a question of retrieval, not of access
(L-015). An encoder runs in a fresh session with memory, personalization and web search off where
the tool allows, sees only the packet and the source, and declares any exposure. One rehearsal
encoder, in a chat that was meant to be temporary, reported that earlier conversation about the
project was available to it (L-019); after that, the operator checks and records the session type
for every run. An encoder never sets its own blindness flag: the operator sets it from the
declaration and the session log. Actual exposure, or exposure that cannot be ruled out, makes an
encoding not blind; it is kept, does not count, and is replaced.

**Scoring as delivered.** Graphs are scored as the encoder delivered them. The operator fills in
only the record's operator fields and the obvious syntax fixes the guide allows, each noted. A
repair request is allowed only for a validation failure, at most twice in one session; a rule
broken inside a valid graph is not repaired but listed with the results.

---

## 5. Measures and invariance

### 5.1 From a picture to a definition

The waist began as something seen, not something defined. In the earlier manuscript's drawings
of Cantor's and Gödel's proofs [Welz 2026], the graph narrows: several inputs converge on the
diagonal construction, everything passes through it, and the argument then opens out into cases
that meet again at a contradiction. The manuscript called the narrow place the waist and
identified it with the algorithm capsule. That is a fair description of a picture, but it is not
yet a measurement, for two reasons. Whether a drawing narrows was judged by eye, by the people
who had the idea. And a waist that is the capsule by definition appears wherever an encoder draws
a capsule, so it cannot tell us whether diagonal proofs have one.

The first repair is the one a graph theorist would reach for: a waist is a small set of nodes
whose removal cuts the premises off from the conclusion. Our first written version, in November
2026, said exactly that: a minimum vertex cut of at most k nodes, with k fixed in advance. It left
two choices open, the size k and which nodes count as premises, and a choice left open until the
graphs are in can be tuned to fit them. So the next version fixed both. With k = 1, and with the
premises taken to be every node that nothing points into, the hourglass becomes three standard
conditions. This was W1. Add a source with an arrow to every premise. A step w is a waist when
every path from the source to the conclusion passes through it (w *dominates* the conclusion, in
the sense used for flow graphs [Lengauer and Tarjan 1979]), at least two paths that share nothing
but their ends arrive at w, and at least two such paths leave it for the conclusion (path counts
that Menger's theorem makes computable [Menger 1927]). Capsule waists were to be reported but
never counted.

What was wrong with that? Nothing in the intuition; the trouble was in how W1 read the arrows. A
ChatGPT review of the plan, before any proof had been encoded, showed that W1 fails on the very
case it was built for, in two ways. First, a proof that ends "this is a contradiction, so the
theorem holds" has a single last step. Every path out of any earlier step passes through it, so
no step has two separate paths to the conclusion, and such a proof can never have a W1 waist.
Second, in Cantor's proof the hypothesis that f is onto enters late, at the step "D = f(x₀) for
some x₀". W1 counts that hypothesis's arrow as a second route to the conclusion that avoids the
diagonal set D, so D no longer dominates. But a premise that enters late is a further
requirement, not another way to reach the theorem. W1 read an *and* as an *or*.

W1′ (W1 prime) answers each defect. Dominance is computed among the derived steps alone, so a
premise that enters late is a side input and not a bypass. Straight chains of derived steps are
merged before the paths out are counted, so a lone final step no longer hides the fan-out above
it. The paths in are still counted in the full graph, so converging premises still make a proof
wide above its waist. The same review settled the rest. W1′, like W1, allows at most one waist for
a given conclusion, because only the nearest derived dominator can fan out. No merge crosses a
capsule boundary. Whether the waist is the first derived step is recorded. And the blinded
encoding of Cantor's theorem is not required to show a waist: a motivating example that fails
under the frozen definition is an admissible result. When the definition was written into code,
one more step was added: a relay, a step that only passes one claim on to the next, is removed,
so that writing one step as two should not by itself create or destroy a waist (section 5.4 says
how much of that is proved).

Two later changes came from data rather than argument, during calibration and before the
definition was frozen (section 6): arrows into an assumption are ignored, so that an assumption is
a starting point, and every result is reported with and without definition premises. The
original W1 is still computed beside W1′ as a sensitivity check. The path from the picture has a
cost that should be stated plainly. W1′ is an operational measure of a drawing, not a
formalization of logical necessity, and the further a definition moves from the picture that
motivated it, the more its verdicts need the separate checks of sections 6 to 8.

### 5.2 The W1′ waist

In its frozen form, W1′ is computed by the published profiler (pipeline 0.2.0), and the code is
the definition; in words, for one encoding with target node t:

1. Validate the record and ignore every edge into an assumption node.
2. Restrict to t and its ancestors; contract each capsule to one node; condense any remaining
   cycle.
3. Call every vertex with no incoming edge a *root*, whatever its role; the others are *derived*.
4. Reduce, until nothing changes: remove a derived relay (one derived input, no root input, one
   output) and join its neighbours; contract a series edge between two derived vertices when the
   first has one successor and the second one derived predecessor.
5. Among derived vertices, take the strict dominators of t from a super-source joined to every
   derived vertex with no derived predecessor.
6. For each candidate w, let C be the largest number of internally vertex-disjoint paths into w
   from the roots, and V the largest number of internally vertex-disjoint paths from w to t.
7. w is a W1′ waist when C ≥ 2 and V ≥ 2. At most one candidate can qualify.

The binding result for an encoding is whether t has a W1′ waist, and if so, which node, with C
and V. Figure 1 shows a proof that has one.

![Figure 1](figures/fig1-p9.svg)

*Figure 1. Gödel's diagonal lemma (P9), as Claude encoded it in the test set. Node colors and
shapes show roles, as in the repository's own Mermaid views; the key is below the graph. The construction "choose Diag_T" (n7) is a W1′ waist: two separate routes reach it from
the premises (C = 2, through n1 and n3), and two leave it for the conclusion (V = 2). ChatGPT's
encoding of the same proof has a waist at the matching step, and in both the waist remains with
every definition premise removed. The graph is drawn as delivered; the waist is computed after
the reduction of step 4.*

**Reported beside it, never changing it.** The *capsule bottleneck*, which is the earlier
manuscript's notion of a waist as the algorithm through which everything passes (L-003); a
*transitive-reduction variant* and the *original W1*, as sensitivity checks; and a *local waist
profile*, which repeats the analysis with each derived node as the target, on its ancestors.

**With and without definitions.** Every waist result is reported twice: with definition premises,
the encoding as delivered (the primary result), and with every definition premise removed, by a
recorded sequence of derived records (a second column that never votes). Each single definition
removal that flips the result is named beside the primary result. Figure 2 shows why the second
column matters.

![Figure 2](figures/fig2-g2.svg)

*Figure 2. Fourier's proof that e is irrational (G2), as Claude encoded it. (a) As encoded, "write
e as a/b" (s1) is a W1′ waist: it is reached from the assumption that e is rational and from the
definition of rational (C = 2; the dark blue arrow), and four separate routes leave it (V = 4). (b) With
the definition of rational removed, s1 is reached by one route only (C = 1), and there is no
waist. ChatGPT's encoding behaves the same way. G2 refutes a claim without any diagonal step, and
its waist rests on a definition being drawn as a node of its own.*

### 5.3 Known limits, stated before the data

If t's derived ancestors split into branches that meet only at t, t has no strict derived
dominator and so no waist. Inductions and proofs by cases often have that shape (L-014); an
absent waist in such a proof says only that W1′ cannot see its structure, and the local profile
is reported beside it. Because dominance is defined on the drawing, a diagonal step that an
encoder places inside one node cannot, by itself, produce a waist: that is Kirby's point, built
into the measure.

### 5.4 Invariance

A measure on drawings is worth trusting only if it does not change under the redrawings that
everyone agrees leave the proof the same. We distinguish three classes of transformation, as
progressively broader equivalences (L-006):

1. **Representation:** relabelling nodes, changing edge-direction conventions, changing the form
   in which a capsule is stored.
2. **Granularity:** subdividing a step, suppressing a relay, merging steps.
3. **Logical presentation:** reordering independent steps; proving a contrapositive instead of
   arguing by contradiction.

Each class is to be implemented as a versioned transformation producing a derived record, and a
measure earns trust by surviving the narrower classes first. This is a working framework, framed
against the identity-of-proofs question, not an answer to it.

Two results bear on the second class.

**Proposition 1 (subdivision).** *Let G be a simple directed graph (no parallel edges), with
vertex set V, let (u, v) be an edge of G, and let G′ be G with (u, v) replaced by u → x → v for a
new vertex x, so that no edge from u to v remains. Then for all original vertices a, b: b is reachable from a in G
iff in G′; a dominates b in G iff in G′; and the largest number of internally vertex-disjoint
a–b paths is the same in G and G′.*

*Proof.* Paths are sequences of distinct vertices; a path may have length zero (when its ends
coincide), a direct edge is a path, and a family of paths consists of distinct paths. For a path P in G
between vertices of V, let φ(P) be P with the step u, v (if P uses the edge (u, v)) replaced by
u, x, v; since P visits each vertex once it uses (u, v) at most once, and φ(P) is a path in G′.
Conversely, let Q be a path in G′ between vertices a, b of V. If Q contains x, then x is internal
to Q, and since the only edge into x is (u, x) and the only edge out is (x, v), Q contains u, x, v
consecutively; let ψ(Q) replace them by u, v, a path in G. If Q avoids x, every edge of Q lies in
E ∖ {(u, v)} and ψ(Q) = Q. Then φ and ψ are inverse bijections between the a–b paths of G and of
G′, and V(φ(P)) ∩ V = V(P). So reachability between vertices of V is the same in G and G′. A
dominates b, from a source in V, when b is reachable from the source and every path from the
source to b passes through a; the first condition is the reachability just shown, and the second
depends only on which vertices of V the paths visit, so dominance agrees too. For disjoint paths: the internal vertices of φ(P)
are those of P, plus x if P uses (u, v). In a family of internally vertex-disjoint a–b paths in G,
at most one path uses (u, v): if u or v is internal to such a path, two of them would share it,
and if u = a and v = b, the only a–b path through (u, v) is the edge itself. So φ maps the family
to one in G′ in which at most one path contains x, and the images stay internally disjoint;
conversely ψ removes x from a path's internal vertices and so preserves disjointness. The maxima
are equal. ∎

The hypothesis that no edge from u to v remains matters: if G is the single edge u → v and the
edge is kept beside the new path u → x → v, the largest number of disjoint u–v paths rises from
one to two. Acyclicity is not needed.

*The proof was checked on 2026-12-29 by a reviewer other than its author (Dot, a ChatGPT
session), as ledger L-004 asks; the check found it correct, and the clarifications above come
from it. The empirical transformation test that L-004 also asks for is separate. A test in the
repository checks the claim on fixtures.*

**Remark (subdivision and relay suppression).** The reduction of section 5.2 removes relays, so
one would like subdivision to leave W1′ unchanged. On the prepared graph this holds under
conditions: if u is structurally derived (it has an incoming edge there), x is not a root, the
target or a capsule, and no edge from u to v exists, then suppressing x restores G exactly, and if
the reduction suppresses x first, the binding W1′ result is unchanged. But the profiler
suppresses relays in the order of their node ids, so x need not go first. Take a derived u with
paths u → v → t and u → t, where v is a pure relay; v cannot be suppressed while the edge u → t
exists. Subdivide u → t as u → x → t. If v is processed before x, v is suppressed and x is kept:
the reduced graph is attributed differently, although here W1′ is the same. So we do not claim
that W1′, as the fixed algorithm computes it, is invariant under subdivision. On a raw record,
scope restriction, ignored edges into assumptions, capsule contraction or the removal of
definition premises can change whether the conditions hold; and where the binding result does
agree, other parts of the profile (local targets, size, provenance) can still change.


**Observation 2 (order of reduction).** Relay reduction is not confluent: on a graph with two
parallel relays, different reduction orders give different reduced graphs (L-005). On that
example both outcomes give the same W1′ result. Whether W1′ is invariant under reduction order in
general is open; one route is Newman's lemma, restricted to what W1′ observes.

What the calibration and the test set add (sections 6 to 8) is evidence about a class we did not
list at first: the latitude that the encoding rules themselves leave to a careful encoder.

---

## 6. Calibration

Before the test set, three short proofs outside it were encoded to check the rules: the
irrationality of √2 [Hammack, *Book of Proof*, ed. 3.4, §6.1], Euclid's proof that there are
infinitely many primes (*Elements* IX.20, Joyce's online edition), and the Banach fixed-point
theorem [Lebl, *Basic Analysis I*, Thm 7.6.2], which served as a control. There were eleven valid encodings, made under
packet 0.3.1 and then under a first draft of 0.4.0 without the assumption rule (L-020), each in a
new Claude incognito chat or a signed-out ChatGPT window with the default model; the model names
were not recorded.

**What we found.**

- **Encoders agreed on each proof's overall shape but not always on the waist,** and each
  disagreement came down to one edge. In √2, one encoder drew the definition of irrational into
  the assumption node, which made the assumption a derived step with one input; the other did not.
  In Euclid, one encoder drew the definition of measurement into the construction of the number DE,
  giving it C = 2; the other did not (C = 1).
- **Edges into assumptions** appeared in five of the eleven graphs, from both encoders. The
  packet had said nothing about them, and they broke the profiler's treatment of assumptions as
  roots. The assumption rule of section 4 and a matching profiler step that ignores such edges
  followed.
- **Banach showed no waist** in either encoding, under every variant.
- **Every calibration waist depended on definition premises:** with all definition premises
  removed, no graph had a waist. W1′ marked the step where an assumption meets the definitions
  that unpack it.

**What the calibration does not show.** The profiler *deletes* an edge into an assumption; the
final packet tells encoders to *redirect* it into the first step that uses the assumption. These
can differ. On one √2 graph, deletion gives a waist with C = 2 that disappears without the
definition of rational, while redirection gives C = 3, which survives that removal. So the
calibration shows how the profiler reads those graphs, not how encoders following the final
packet behave. No encoder had been run on the final packet before the test set.

---

## 7. A pre-registered application: does the waist track role or method?

### 7.1 Design

The question was set before the measure was fixed: if proof graphs have waists, does a waist
track a proof's *logical role*, refuting a correspondence (hypothesis H-R), or its *method*, the
diagonal pattern (H-D)? Crossing *refutes / constructs* with *diagonal / not diagonal* gives four
cells. H-R predicts a waist in both "refutes" cells; H-D predicts one in both "diagonal" cells.
They disagree in two cells, *refutes, not diagonal* and *constructs, diagonal*.

Fifteen arguments were placed in the grid in advance. Five had graphs in the earlier manuscript,
which the hypothesis developers had seen, so their new encodings are exploratory however blindly
they are made. Of the other ten, seven sit in a cell where the hypotheses disagree; these are the
*counting cases*:

| Case | Argument | Cell |
|---|---|---|
| P2 | Cantor 1874, nested intervals: the reals are uncountable | refutes, not diagonal |
| P8 | outer measure of an interval: the reals are uncountable | refutes, not diagonal |
| G1 | Baire's theorem: the reals are uncountable | refutes, not diagonal |
| G2 | Fourier: e is irrational | refutes, not diagonal |
| P9 | the diagonal lemma | constructs, diagonal |
| G3 | Löb's theorem | constructs, diagonal |
| G4 | fixed-point combinators in the λ-calculus | constructs, diagonal |

The design, measure, instruments (each pinned by its git blob), reporting rules and verdict rule
were frozen in a pre-registration before any test encoding was made. The series is framed as a
**pre-registered exploratory case series, not a confirmatory test**; a confirmatory replication
on unseen proofs is planned (section 10). The verdict rule: agreement is on the presence of a
waist alone; a case where one counting encoding has a waist and the other does not is a split; if
four or more of the seven are splits the verdict is undecided; otherwise the pattern is described
as favoring the hypothesis with more matches over the agreed cases. With n = 7 no significance
test is run or claimed.

Each argument was encoded once by a Claude-family encoder and once by a ChatGPT-family encoder,
from the same message. The seven counting cases were run in the two chat apps on 24 and 27
December 2026 (US Eastern time): Claude Opus 5.6 at medium effort in a claude.ai incognito chat,
and ChatGPT 6.3 Astra Light on chatgpt.com, except the counting G4 run, which was made signed out
and did not show its model. The eight others were run on 28 December with the command-line
tools, under a dated amendment written before those runs (section 8): Claude Code 2.1.358 with
`claude-opus-5-6` at medium effort and no tools, and Codex CLI 0.180.0 with `gpt-6.3-astra` at
low effort, the closest available match, in a read-only sandbox with web search off. Session
settings and times are in each record and session log.

### 7.2 Results on the counting cases

All fourteen counting encodings were valid without repair.

| Case | Cell | Claude-family | ChatGPT-family | Outcome | Without definitions |
|---|---|---|---|---|---|
| P2 | refutes, not diagonal | waist (C=2, V=4) | waist (C=3, V=3) | agreed waist | agreed waist |
| P8 | refutes, not diagonal | none | none | agreed no waist | agreed no waist |
| G1 | refutes, not diagonal | none | none | agreed no waist | agreed no waist |
| G2 | refutes, not diagonal | waist (C=2, V=4) | waist (C=2, V=5) | agreed waist | agreed no waist |
| P9 | constructs, diagonal | waist (C=2, V=2) | waist (C=2, V=2) | agreed waist | agreed waist |
| G3 | constructs, diagonal | waist (C=3, V=2) | waist (C=4, V=2) | agreed waist | agreed waist |
| G4 | constructs, diagonal | waist (C=2, V=2) | waist (C=2, V=2) | agreed waist | agreed waist |

There were no splits. H-D's predictions match five cases (P8, G1, P9, G3, G4) and H-R's match two
(P2, G2), so under the frozen rule **the pattern favors H-D, 5 to 2.** With definition premises
removed, G2 loses its waist in both encodings and the count would be 6 to 1; that column is
reported and does not vote.

Four qualifications belong beside that count, and none of them is optional.

- **It rests on one eligibility judgment.** The ChatGPT-family encoding of P9 was made in an
  ordinary saved chat rather than the temporary chat the guide names, a fact found only after its
  result had been read. The author judged that the evidence recorded at the time (memory and
  personalization reported off; a screenshot showing no personalization notice) rules out
  exposure, and counted it. A reader who judges that evidence insufficient would treat P9 as
  missing and withhold the verdict, as the pre-registration says for an incomplete series; P9
  would not count against H-D.
- **The series as conducted differs.** During the runs, the first ChatGPT-family run of G4, made
  signed out, was excluded on a ground the frozen rules do not list, and a rerun counted. After
  all results had been read, the author applied the frozen rule (the first eligible encoding
  counts), which restores the first run. With the rerun instead, G4 is a split and the count is 4
  to 2. Both selections favor H-D, and both are reported; the as-conducted count is never put in
  place of the verdict.
- **The cases are not independent.** P2, P8 and G1 are three proofs of the same theorem.
- **The whole series is exploratory,** two model families, one counting encoding each per case.

Every departure from the frozen plan, with when it was decided and which results had been read
by then, is recorded in a dated amendment (Amendment 1).

**A post hoc observation, not a finding.** Within the *refutes, not diagonal* cell the outcome
seems to follow proof shape: a waist where the whole proof runs through one opening construction
(P2's first nested interval; G2's writing e as a/b), and none where the last step joins two
separately proved lines of argument (P8's two lemmas; G1's Baire theorem and the facts about
singletons). In P8 and G1 both encoders found local waists. These data suggested the
observation, so they cannot test it.

### 7.3 The eight other cases

These count for neither hypothesis, either because their cell is one where the hypotheses agree
or because they have legacy graphs.

| Case | Cell | Outcome | Without definitions |
|---|---|---|---|
| P6 algebraic numbers countable | constructs, not diagonal | agreed no waist | split |
| P4 Cohen generic-real lemma | refutes, diagonal | agreed no waist | agreed no waist |
| P7b decimal diagonal (legacy) | refutes, diagonal | agreed no waist | agreed no waist |
| P7a Cantor 1891, two-symbol sequences | refutes, diagonal | split | split |
| P1 Cantor's theorem (legacy) | refutes, diagonal | agreed no waist | agreed no waist |
| P5 rationals countable, zigzag (legacy) | constructs, diagonal | agreed no waist | agreed no waist |
| P10 Lawvere's fixed-point theorem (legacy) | constructs, diagonal | split | agreed waist |
| P11 Kleene's recursion theorem (legacy) | constructs, diagonal | agreed waist | agreed waist |

All sixteen encodings were valid without repair, and none was excluded.

**None of the four diagonal refutations has an agreed waist.** In the *refutes, diagonal* cell
both hypotheses predict a waist. Three cases (P4, P7b, P1) are agreed no waist and one (P7a) is a
split. This is the case nearest the hope we started with, Cantor's own diagonal arguments, and
it is where the shape is least visible. The absence concerns the binding result only: local
waists appear in three of the four, and P7b has one in both encodings, at the step that follows
the countability assumption rather than at the diagonal construction. In P4 and P7b no derived
step lies on every path to the target; in P1 the only such step in each graph is a set-up step
with one input. This too came from the data and cannot be tested on them. In the *constructs,
diagonal* cell, by contrast, the waist sits at the diagonal construction in P9, G3, G4 and P11,
but not in P5, and P10 is a split.

---

## 8. Reliability of the encoding step

**Agreement.** Over the fifteen pairs, the two families agree on whether a waist is present in
thirteen: all seven counting cases under the frozen rule (six of seven as conducted) and six of
the eight others. The splits are P7a and P10, and each has a sufficient structural difference in
the encoded graphs, not necessarily the only one, and not evidence that the proofs differ. In
P10 one encoder gave the diagonal map a definition premise of its own, which bypasses the step
that takes the diagonal function; removing it alone restores the waist, the calibration's
pattern. In P7a one encoder made "take a list that exhausts M" a step of its own, which opens a
second path to the contradiction around the general lemma. The first difference is about
definitions; the second is about granularity.

**Disagreement within one family.** The two ChatGPT-family runs of G4, from the same message,
differ on the waist: in the rerun, a theorem-condition premise feeds the step that introduces an
arbitrary term g, which then lies on every path with only one input, and a direct edge from it
to the conclusion bypasses the auxiliary term where the first run's waist sits. We read this not
as inconsistency but as a side-step within the bounds of the rules: the packet admits more than
one valid encoding of the same proof, and the measure can tell them apart. That is the latitude
Kirby described, now located at a single edge.

**Gaps the encoders found.** Encoders answer "which instructions were unclear?" after every run.
Two gaps were raised independently by both families: how far a lemma-only scope bounds the graph
(P4), and how to encode a proof worked on one example and then declared general (P1). They are
recorded for a later packet version and did not change any run.

**Session types and isolation.** The counting cases were encoded in the chat apps, and the
other eight with command-line tools, so the two sets are not one series. For the command-line
runs the Claude-family tool had no file, shell or web tool, and the ChatGPT-family tool ran in a
sandbox that blocks writes but not reads. In each run's event log **no model-initiated file read
was recorded**; that is not the same as showing none could have happened. Instruction files and
memory folders that the tools load by themselves were checked **after** the runs, and none held
any file (Amendment 3). Blindness for these runs rests on the recorded absence of lookups and the
encoders' declarations, not on an enforced file boundary.

**Records.** Replies from the chat runs were pasted by the operator and transcribed, so those
records are not byte-for-byte raw output; replies from the command-line runs were saved as the
tools wrote them. No saved graph was edited.

---

## 9. A first formal comparison with Lean

A proof assistant fixes what our encoders were free to choose about definitions: every
dependency of a formal proof is explicit. To see what that changes, we wrote a small exporter
(`atap_export` 0.1.1, in the repository's `lean/` folder) that turns the declaration dependency
graph of a Lean theorem into an atlas encoding. The target becomes the conclusion; theorems in a
chosen set of modules become assertions, and their own uses are followed; everything used from
outside that set becomes a premise, typed as an axiom, an imported theorem or a definition.
Logical and notational infrastructure (equality, the connectives, numerals, the arithmetic
operator classes and instances) is dropped and counted. Which constants count as infrastructure
is the exporter's choice, recorded in its code, and is itself an encoding decision. The output is
an ordinary encoding under schema 0.1.0, scored by the same pipeline as the blind encodings. It
is a separately specified formal encoding, not an implementation of our prose packet: it has no
case or assumption nodes, and it draws a premise for every constant that occurs in a
declaration's type or proof term, whether or not the proof unfolds it. A list of every dropped
name, with the rule that dropped it, is published beside each export, and the exports are marked
as not blind, because the exporter's author knew the calibration results when choosing the
filter.

We ran it on Mathlib's proof that √2 is irrational (Mathlib commit `f43517a`, Lean 4.38.0-rc2),
with the cut at the module that holds the theorem. Mathlib does not use the parity argument that
the calibration encoders saw. It derives the result from the lemma that the square root of any
prime is irrational, which rests in turn on two lemmas about when the square root of a natural or
of a non-negative rational number is irrational. The exported graph has 61 nodes and 80 edges: four derived nodes
and 57 premises, 45 of them definitions, many of them type-class structure such as the passage
from a field to its underlying ring. It has **no W1′ waist**, with or without definition
premises, and no local waist: the four lemmas form a chain that the reduction absorbs into the
target. All five informal calibration encodings of √2 had a waist with definition premises, but
none kept it once the definitions were removed (L-020), so in that column the export and the
informal encodings agree.

Two cautions keep this from being a test. The two are different arguments, and the declaration
graph sees lemmas, not steps: whatever converges inside one lemma's own proof is, again, inside
one node; the export says nothing about whether Mathlib's proof has a waist at a finer grain. A
second, smaller example in the repository shows a further effect: when a proof step
is closed by an automatic tactic, the lemmas the tactic used internally appear as premises
beside the ones the author cited. What the comparison does show is the point of section 5.3 from
the other side. A formal proof fixes the definitions, but whether a waist appears depends on the
grain at which a proof is cut, and a formal library's natural grain, the lemma, is coarser than a
textbook's.

## 10. Limitations and next steps

**Limitations.** Fifteen arguments, two model families and one counting encoding per family per
case are a small sample. The cases are not independent: three counting cases prove one theorem,
and two non-counting cases come from one paper. Five arguments had legacy graphs seen by the
hypothesis developers. The assumption rule was chosen after seeing that it produced agreement in
calibration. The two sets of runs used different session types, and several chat runs departed
from the session settings the guide names, each recorded with what had been read by then. The
invariance framework is a framework; only one proposition in it is proved, and the open question
of reduction order bears directly on W1′. The measure ignores AND and OR, cannot see structure
inside a node, and cannot see branches that meet only at the target.

**What the program still asks.** The finding that matters most is negative and local: in these
drawings, a waist is not a fingerprint of a diagonal argument, and the encoders' freedom at a
single edge is enough to move it. That points to where the common structure of diagonal
arguments may live instead: in the semantic structure Lawvere identified, which a drawing at this
granularity can hide inside one node.

**Easy to describe, hard to draw.** Any student of logic can say what a diagonal argument is.
Suppose a whole collection is given: every real number on one list, every subset of X as some
f(x), every set that is not a member of itself gathered into one set. Build from that collection
an object that differs from each member at that member's own place. Conclude that the collection
was not what it claimed to be. If it is that easy to describe, why does it not show up as one
recognizable shape? The description has two parts, and they fail in different ways.

The first part, assume the whole collection and derive a contradiction, is not special to
diagonal arguments. The proofs of uncountability by measure (P8) and by Baire's theorem (G1) also
begin by supposing the reals can be listed, and they also end in a contradiction; neither has a
waist. The irrationality of √2 makes the same kind of assumption about a fraction in lowest terms.
Nor is the contradiction essential to the diagonal: Cantor's theorem can be stated positively, as
"for every f, the set D is not a value of f", and Gödel's diagonal lemma (P9) uses the same device
to build a sentence, with no contradiction at all. So the first part describes the role a proof
plays, which is what H-R tracked, and not its method.

The second part is the diagonal itself. One thing is used twice, once as an index and once as the
item indexed, as in f(x)(x), and the result is passed through a map with no fixed point, such as
"not" or "change the digit". This part can be defined exactly, and has been: it is the single
equation behind Lawvere's fixed-point theorem, of which Cantor's theorem, Russell's paradox and
Gödel's lemma are instances [Lawvere 1969; Yanofsky 2003]. But it is a fact about how one
statement is written, not about which statements justify which. In a proof graph it sits inside
one node, "let D = {x : x ∉ f(x)}", and the measure sees only the arrows around that node
(Figure 3). Those arrows record what the step leads to: several inputs gathered, then a split
into cases. The same traffic appears in proofs with no diagonal (P2's first nested interval, G2's choice of a and b),
and in our drawings of the four refutations by diagonal argument, none has an agreed waist
(section 7.3). What the diagonal arguments share lives in the terms; what a dependency graph sees
is the traffic around them. That is why we can describe the diagonal and still fail to draw it the
same way each time. A natural next instrument would read inside the node, for example by marking
a self-application in a step's statement, or in the proof term of a formal proof, and ask whether
that mark, rather than any shape, separates the cases.

![Figure 3](figures/fig3-p1.svg)

*Figure 3. Cantor's 1891 proof (P1), as Claude encoded it. The diagonal step is the single node
"diagonal function g" (n11). The only candidate the measure finds is "the set M" (n4), which every
later step depends on, but only one route reaches it, from "the set L" (C = 1), so the proof has
no waist. ChatGPT's encoding has none either.*

We tried a crude version of that mark on the Mathlib build of section 9. A short program walks a
proof term and, inside every `fun x => …`, flags an application that uses x twice in the
diagonal way: a family given by hypothesis applied to x and then to x again (f x x), or x tested
against that family at x (x ∈ f x). On Mathlib's proof of Cantor's theorem,
`Function.cantor_surjective`, it flags x ∈ f x, the inside of the set {a | a ∉ f a}. On
`Function.exists_fixed_point_of_surjective`, Mathlib's version of Lawvere's theorem for types, it
flags f a a. It flags nothing in the proofs of the irrationality of √2, the infinitude of the
primes or the irreflexivity of <. Two further results show what a real test would need. Cantor's
theorem for injections and for cardinals (`Function.cantor_injective`, `Cardinal.cantor`) show no
mark in their own terms; the program finds it only by following the lemmas they cite, and in both
cases the lemma is `Function.cantor_surjective`. And in the Lawvere proof it also flags g x = x,
the fixed-point equation, which uses x twice without being a diagonal. So the mark can be read
off a formal proof mechanically, but a version fit for testing must follow cited lemmas, must be
narrower than this one, and must be fixed before it is run. On eight named theorems this is an
illustration, not evidence.

**Next steps.**

- **A confirmatory replication** on proofs the hypothesis developers have not seen, starting
  with the Cantor–Schröder–Bernstein theorem, which was held out of this series; the post hoc
  observations of section 7 are its natural hypotheses.
- **A declared reliability rerun** of the seven counting cases under the command-line set-up,
  fixed in advance as a separate series that cannot change the verdict.
- **Goodstein's theorem as a control.** Its proof looks self-referential, because each step
  rewrites a number in hereditary notation and raises the base, but it is a well-founded descent.
  We thank Laurie Kirby for pressing the question whether it is a diagonal argument at all; the
  next paper encodes its termination proof and Cichon's proof of its independence [Cichon 1983]
  side by side.
- **More formal comparisons.** Lean proofs of the counting cases P2, P8 and G1 do not yet exist
  and would have to be written; the diagonal lemma and Löb's theorem are formalized in the
  Foundation library. Each would be a further encoding beside the blind ones (section 9).

---

## 11. Data and code availability, use of AI, acknowledgements

**Data and code.** Everything is in the public repository `garywelz/atap`, cited here at commit
`4912c92` (merged 29 December 2026); the paper's source and its figure script, in
`papers/methods/`, were added after that commit. At that commit the repository holds the schema (`docs/atlas/schema/`), the encoder packet,
protocol and operator guide (`docs/atlas/`), the profiler and transformation tools
(`scripts/atlas/`, with tests and fixtures), the Lean exporter and its two exported encodings
(`lean/`, `data/atlas/lean-exports/`), the calibration records
(`data/atlas/calibration/2026-12-24/`), the pre-registration with its three amendments
(`docs/preregistration/W1PRIME_PREREGISTRATION.md`), the discovery ledger
(`docs/atlas/DISCOVERY_LEDGER.md`, entries cited as L-nnn), and every test-set record, profile,
closing answer, session log and file hash (`data/atlas/test-set/w1prime/`). Figures 1 to 3 are
drawn from those records and profiles by `papers/methods/figures/make_figures.py`, which also
writes Mermaid versions of the same graphs, with the atlas colors, to
`papers/methods/figures/mermaid/` for viewing on GitHub. Public-domain source
excerpts are stored; for copyrighted ones only their hashes are.

**Use of AI.** Encoders from two model families, Claude and ChatGPT, produced every encoding in
sections 6 to 8, under the protocol of section 4. The versions are given in section 7.1 and in each
record. AI assistants also helped design the tools, review the pre-registration and its
amendments, and draft this paper.

**Acknowledgements.** The author thanks Prof. Laurence Kirby of Baruch College, CUNY, for
encouragement and valuable insights during this work, in particular his objection about how much
latitude an encoder has and his question whether Goodstein's theorem is a diagonal argument at
all. He also thanks Marco Battistella and Dr. Stefano Morello of the New Media Lab at the CUNY
Graduate Center.

**AI assistance and computing resources.** This research made essential use of two AI models
working together. Anthropic's Claude, used through a Claude Pro subscription, assisted with the
experiments, their code, the Lean formalization and drafts of the text. Much of this work was
done in Claude Duet, an Anthropic app in which Claude carries out longer tasks; during this period
Claude Duet came with free weekly promotional credit on eligible plans. OpenAI's ChatGPT, used
through a ChatGPT Plus subscription, supplied the second family of encoders. Dot, the author's
ChatGPT agent, worked with Claude in Claude Duet as a reviewer: the two exchanged reviews and
replies on a GitHub issue in a private repository the author set up for liaison between the
models, and Dot's checks of the subdivision proof of section 5.4 and of the Lean exporter came
that way. The models carried each task through many steps on their own, from encoding a proof to
writing, testing and reviewing code; the author set the questions, ran every encoding session
himself, and approved each post between the models and each merge. The author reports that his
subscriptions to AI and computing services for his research (Claude, ChatGPT, Cursor, Google
Colab, and Google Cloud services including Gemini) cost about US$140 a month in base fees; with
usage charges, December 2026 came to about US$390. He used no other paid AI
services, no institutional or privileged access to AI systems, and no institutional
high-performance computing. The profiler, the transformation tools, Mathlib and the Lean exporter
ran in the cloud workspace provided with the Claude service, and the eight command-line encodings
of section 7 ran on the author's own laptop. The author directed the research, checked the
arguments and the results, and takes responsibility for the content.

---

## References

*Checked at the publisher's or a library record on 2026-12-29, except Welz (2026), checked against
its Zenodo record on 2026-12-30.*

- Cichon, E. A. (1983). A short proof of two recently discovered independence results using
  recursion theoretic methods. *Proceedings of the American Mathematical Society* 87(4), 704–706.
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological
  Measurement* 20(1), 37–46. https://doi.org/10.1177/001316446002000104
- de Moura, L., Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In
  *Automated Deduction – CADE 28*, LNCS 12699, 625–635.
  https://doi.org/10.1007/978-3-030-79876-5_37
- Došen, K. (2003). Identity of proofs based on normalization and generality. *Bulletin of
  Symbolic Logic* 9(4), 477–503. https://doi.org/10.2178/bsl/1067620091
- Girard, J.-Y. (1987). Linear logic. *Theoretical Computer Science* 50(1), 1–102.
- Krippendorff, K. (2018). *Content Analysis: An Introduction to Its Methodology*, 4th ed. SAGE.
- Lambek, J., Scott, P. J. (1986). *Introduction to Higher Order Categorical Logic*. Cambridge
  University Press.
- Lengauer, T., Tarjan, R. E. (1979). A fast algorithm for finding dominators in a flowgraph.
  *ACM Transactions on Programming Languages and Systems* 1(1), 121–141.
  https://doi.org/10.1145/357062.357071
- Lawvere, F. W. (1969). Diagonal arguments and cartesian closed categories. *Lecture Notes in
  Mathematics* 92, 134–145. Reprinted with author commentary in *Reprints in Theory and
  Applications of Categories* 15 (2006), 1–13.
- Menger, K. (1927). Zur allgemeinen Kurventheorie. *Fundamenta Mathematicae* 10, 96–115.
- The mathlib Community (2020). The Lean mathematical library. In *Proceedings of the 9th ACM
  SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020)*, 367–381.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. (2018). The preregistration
  revolution. *Proceedings of the National Academy of Sciences* 115(11), 2600–2606.
  https://doi.org/10.1073/pnas.1708274114
- Prawitz, D. (1965). *Natural Deduction: A Proof-Theoretical Study*. Stockholm Studies in
  Philosophy 3. Almqvist & Wiksell, Stockholm.
- Thiele, R. (2003). Hilbert's twenty-fourth problem. *American Mathematical Monthly* 110(1),
  1–23.
- Welz, G. (2026). *Proof Graphs and Algorithm Capsules: A Corpus Study of Diagonalization Proofs
  from Cantor to Gödel to Goodstein* (preprint, v2.0, 29 June 2026). Zenodo,
  https://doi.org/10.5281/zenodo.21015812; all versions https://doi.org/10.5281/zenodo.20510602.
- Yang, K., Swope, A., Gu, A., Chalamala, R., Song, P., Yu, S., Godil, S., Prenger, R.,
  Anandkumar, A. (2023). LeanDojo: Theorem proving with retrieval-augmented language models. In
  *Advances in Neural Information Processing Systems 36* (Datasets and Benchmarks).
- Yanofsky, N. S. (2003). A universal approach to self-referential paradoxes, incompleteness and
  fixed points. *Bulletin of Symbolic Logic* 9(3), 362–386. https://doi.org/10.2178/bsl/1058448677

**Sources of the proofs encoded.** Each was checked against the source itself on 30 November
2026; editions, page numbers and stored hashes are in `docs/atlas/INVENTORY.md` and the
test-set records.

- Axler, S. (2020). *Measure, Integration & Real Analysis*. Open access, CC BY-NC 4.0 (PDF dated
  12 June 2026). Ch. 2, §2A, results 2.4, 2.14 and 2.17 (P8); §6E, Theorem 6.76 and the
  derivation after it (G1). https://measure.axler.net/MIRA.pdf
- Cantor, G. (1874). Ueber eine Eigenschaft des Inbegriffes aller reellen algebraischen Zahlen.
  *Journal für die reine und angewandte Mathematik* 77, 258–262 (P2, P6).
- Cantor, G. (1891). Ueber eine elementare Frage der Mannigfaltigkeitslehre. *Jahresbericht der
  Deutschen Mathematiker-Vereinigung* 1, 75–78 (P1, P7a).
- Demirbaş, A. G., Rechnitzer, A. *PLP: An Introduction to Mathematical Proof*. University of
  British Columbia, PDF of 26 January 2026, CC BY-NC-SA 4.0. §12.3, Theorem 12.3.1 and
  Corollary 12.3.3 (P7b). https://personal.math.ubc.ca/~PLP/
- Euclid. *Elements*, Book IX, Proposition 20. D. E. Joyce, online edition (calibration).
  https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html
- Feldman, J., Rechnitzer, A., Yeager, E. *CLP-2 Integral Calculus*. University of British
  Columbia, 2017–2024, CC BY-NC-SA 4.0. §3.7.4.1, "Proof 1" (G2).
  https://personal.math.ubc.ca/~CLP/CLP2/
- Hammack, R. *Book of Proof*, 3rd edition, edition 3.4 (2025). Theorem 14.4 (P5); §6.1, the
  proposition that √2 is irrational (calibration). https://richardhammack.github.io/BookOfProof/
- Karagila, A. *Forcing & Symmetric Extensions*, lecture notes, last updated 24 August 2026.
  Theorem 3.2 (P4). https://karagila.org/files/Forcing-2023.pdf
- Lawvere 1969, as above (P10), read in the *Reprints in Theory and Applications of
  Categories* edition.
- Lebl, J. *Basic Analysis I*, version 6.3 (15 May 2026). Theorem 7.6.2 (calibration).
  https://www.jirka.org/ra/
- Open Logic Project. *The Open Logic Text*, complete build, revision 2e19d09 (24 November
  2026), CC BY 4.0. Part IX, §41.12, "Fixed-Point Combinators" (G4).
  https://builds.openlogicproject.org/open-logic-complete.pdf
- Smith, P. (2013). *An Introduction to Gödel's Theorems*, 2nd edition. Cambridge University
  Press; reprinted with corrections, Logic Matters, 2020. Theorem 24.4 (P9); Theorem 34.4 (G3).
  https://logicmatters.net/igt/pdfs/GodelBookLM.pdf
- Tourlakis, G. The Kleene recursion theorem. Lecture note, York University, 2018. Theorem 1.1.1
  (P11). https://www.eecs.yorku.ca/~tgeorge/papers/recursion-thm.pdf
