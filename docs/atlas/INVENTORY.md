# Atlas inventory (Phase 1)

Thirty-seven arguments or variants: the original 33 plus 4 pilot-growth rows (G1–G4). Every one
is a **new encoding** under [`ENCODING_PROTOCOL.md`](ENCODING_PROTOCOL.md). Where a legacy
Mermaid graph exists, it is archived unchanged as a legacy record. It is never migrated and never
analyzed as atlas data.

**Categories:**

- **A**: waist test, a pre-registered *exploratory* case series (see below)
- **B**: comparison family
- **C**: calibration
- **D**: diversity
- **E**: existing corpus, re-encoded

**Columns:**

- **Legacy**: whether a legacy graph exists. Where it does, the value is its
  `legacy_archive_path` under `data/atlas/legacy/`, plus the sub-graph id where the legacy entry
  holds several arguments. Per-file sources, SHA-256 and designations are in
  [`data/atlas/legacy/MANIFEST.md`](../../data/atlas/legacy/MANIFEST.md).
- **Double**: double-encoded by two blind encoders from different model families.
- **Source**: the source Gary approved (2026-11-30), then **Verified (2026-11-30)**, which records
  what the source was checked against by opening it: edition, location, theorem number, and
  whether the proof is present and complete. A ⚠ marks a check that failed or needs Gary. Page
  numbers are the printed pages unless marked "PDF p.".

**Placeholders:**

- **TBD** marks an item not yet filled.
- **pending Gary** marks a decision Gary has not yet made.
- **IDs**: the `theorem_id`, `argument_id` and `variant_id` values are proposals and become
  stable once the first record is written.

**Text policy.** Every source below except Cantor's papers is in copyright, even where it is
openly licensed (CC BY, CC BY-NC, CC BY-NC-SA, CC BY-NC-ND or GFDL). So every source except
Cantor's is **citation-only**.

## A — waist test (11; all double-encoded)

**Framing (Gary, 2026-11-30).** The waist test is a **pre-registered exploratory case series,
not a confirmatory test**. Of its original 11 arguments:

- **5 have legacy graphs:** P1, P5, P7b, P10 and P11. The hypothesis developers have seen them.
- **6 are independent.** Of these, only **3 discriminate between the hypotheses: P2, P8 and P9**.

The pilot-growth rows G1–G4 (below) add 4 independent discriminating cases. A confirmatory
replication on unseen proofs is planned for Phase 2, starting with Cantor–Schröder–Bernstein. See
ledger L-013.

The P-numbers were defined in Gary's planning conversation (2026-11-29). The theorem record
holds the statement; the argument record holds the source.

| # | theorem_id | argument_id | variant_id | Argument | Legacy | Double | Source | text_policy |
|---|---|---|---|---|---|---|---|---|
| 1 | `cantor-theorem` | `cantor-theorem.cantor1891` | P1 | Cantor's theorem \|X\| < \|P(X)\|, general form | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `cantor-power-set-theorem` | yes | Cantor 1891, "Ueber eine elementare Frage der Mannigfaltigkeitslehre", *Jahresbericht DMV* 1, **pp. 75–78**. **Verified (2026-11-30) against the scan** (GDZ, PPN37721857X_0001, images 80–86): the article begins partway down printed p. 75. Pp. 72–74 belong to the preceding paper (E. Wiltheiss). EuDML's "72–78" is a metadata error. | public-domain-text |
| 2 | `reals-uncountable` | `reals-uncountable.nested-intervals` | P2 | Uncountability of the reals by nested intervals | no | yes | Cantor 1874, "Ueber eine Eigenschaft des Inbegriffes aller reellen algebraischen Zahlen", *J. reine angew. Math.* 77, pp. 258–262 (verified against EuDML) | public-domain-text |
| 3 | `cohen-generic-not-in-ground-model` | `cohen-generic-not-in-ground-model.karagila` | P4 | **Scope only**: the lemma that the Cohen generic real is not in the ground model. The scope target is that lemma node (`target_kind: designated_lemma`). The full P4 is deferred to Phase 2. | no | yes | Karagila, *Forcing & Symmetric Extensions* lecture notes, **Theorem 3.2** (Ch. 3), <https://karagila.org/files/Forcing-2023.pdf>. **Verified:** notes dated "Last Update: August 24, 2026"; Theorem 3.2 is at PDF p. 18. It states that c = ⋃G is a new real and that G ∈ V[c]. The proof is complete. Its key step (for each f ∈ V, D_f = {p : p ⊈ f} is dense) cites a density fact from earlier in the notes. | citation-only |
| 4 | `rationals-countable` | `rationals-countable.zigzag-textbook` | P5 | Countability of the rationals: **textbook form, not Cantor's own** (the zigzag/pairing enumeration) | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `rationals-are-countable` | yes | Hammack, *Book of Proof*, 3rd ed., Edition 3.4 (released February 5, 2025, per the author's site; book copyright 2018), **Theorem 14.4** (Ch. 14), <https://richardhammack.github.io/BookOfProof/> (PDF: <https://richardhammack.github.io/BookOfProof/Main.pdf>). **Verified:** p. 276 (PDF p. 288). ℚ is arranged in an infinite array and listed along a path through it; the proof is complete. Cantor's own proofs: see L-009 and L-012. | citation-only (CC BY-NC-ND) |
| 5 | `algebraic-reals-countable` | `algebraic-reals-countable.height` | P6 | Countability of the real algebraic numbers by height | no | yes | Cantor 1874, same paper as P2, *J. reine angew. Math.* 77, pp. 258–262 (verified against EuDML) | public-domain-text |
| 6 | `two-symbol-sequences-uncountable` | `two-symbol-sequences-uncountable.cantor1891` | P7a | Diagonalization over infinite two-symbol sequences | no | yes | Cantor 1891, same paper as P1, **pp. 75–78** (verified against the scan; see row 1) | public-domain-text |
| 7 | `reals-uncountable` | `reals-uncountable.decimal-diagonal` | P7b | Decimal-digit diagonal form, including the handling of dual expansions (0.4999… = 0.5) | **yes**: `data/atlas/legacy/cantor-diagonal-proofs/`, sub-graph `reals-are-uncountable-diagonal` | yes | Demirbaş and Rechnitzer, *PLP: An Introduction to Mathematical Proof* (UBC; free online; PDF version dated January 26, 2026; © 2018–2026; **CC BY-NC-SA 4.0**), **§12.3 "Uncountable sets", Theorem 12.3.1 ("Cantor 1891": (0, 1) is uncountable)**, pp. 304–308 (PDF pp. 314–318), extended to ℝ by Corollary 12.3.3, <https://personal.math.ubc.ca/~PLP/>. **Verified (2026-11-30):** the proof is complete, and it **handles dual expansions explicitly**. Numbers with two expansions are listed by the expansion ending in zeros. The new digits are 1 or 2, chosen to avoid 0 and 9 (footnote 163), so 1/9 < z < 2/9. **Notes for the argument record:** the proof's first sentence says the interval is finite where it means infinite (a typo). **Rejected candidate:** Hammack, *Book of Proof*, Theorem 14.2. It builds the diagonal from the digits 0 and 1 and does not address dual expansions, so it does not meet this row's definition (Gary, 2026-11-30). | citation-only (CC BY-NC-SA: in copyright, so no text storage) |
| 8 | `reals-uncountable` | `reals-uncountable.measure` | P8 | Uncountability of the reals by measure: countable sets have outer measure 0, while a nontrivial interval does not | no | yes | Axler, *Measure, Integration & Real Analysis* (open access, CC BY-NC 4.0; © 2020, PDF dated 12 June 2026), **Ch. 2, §2A**, <https://measure.axler.net/MIRA.pdf>. **Verified:** **2.4** (countable sets have outer measure 0); **2.14** (outer measure of [a, b] is b − a, via Heine–Borel 2.12); **2.17** (nontrivial intervals are uncountable), proved from 2.4 and 2.14. All proofs are present and complete. The argument uses *outer* measure, not Lebesgue measure. | citation-only (CC BY-NC) |
| 9 | `diagonal-lemma` | `diagonal-lemma.smith-igt` | P9 | The diagonal (fixed-point) lemma, general form | no | yes | Smith, *An Introduction to Gödel's Theorems*, 2nd ed. (CUP 2013; reprinted with corrections, Logic Matters, August 2020; free PDF), **Ch. 24 "The Diagonalization Lemma", Theorem 24.4** (§24.4), <https://logicmatters.net/igt/pdfs/GodelBookLM.pdf>. **Verified:** the statement and its proof are present. **Notes for the argument record:** the stable address is the author's own site, logicmatters.net, as above. The copy first verified, at <https://logicmatters.github.io/logic-matters-sandbox/igt/pdfs/GodelBookLM.pdf> (a "sandbox" address that may not be permanent), is **byte-identical** (same SHA-256, 2,273,281 bytes), so it serves as a mirror. | citation-only |
| 10 | `lawvere-fixed-point` | `lawvere-fixed-point.lawvere1969` | P10 | Lawvere's fixed-point theorem | **yes**: `data/atlas/legacy/lawvere-fixed-point/` (manuscript Figure 13 only) | yes | Lawvere 1969, "Diagonal arguments and cartesian closed categories", *Lecture Notes in Mathematics* 92, 134–145. **Open copy:** *Reprints in Theory and Applications of Categories* No. 15 (2006), pp. 1–13, with added author commentary, journal-hosted at <http://www.tac.mta.ca/tac/reprints/articles/15/tr15.pdf> (checked 2026-11-30; the https address did not respond). Mirror: <https://emis.univie.ac.at/journals/TAC/reprints/articles/15/tr15abs.html>. Encode the 1969 text, not the commentary. | citation-only (Gary, 2026-11-29) |
| 11 | `kleene-recursion` | `kleene-recursion.tourlakis` | P11 | Kleene's recursion theorem | **yes**: `data/atlas/legacy/kleene-recursion/` (manuscript Figure 12 only) | yes | Tourlakis, "The Kleene Recursion Theorem", lecture note (CSE4111/COSC5111, Winter 2018), **Theorem 1.1.1**, <https://www.eecs.yorku.ca/~tgeorge/papers/recursion-thm.pdf>. **Verified:** the statement is present and the proof is complete; it is short and uses the S-m-n theorem. Kleene 1938 (*JSL* 3, 150–155, doi:10.2307/2267778) stays as the historical citation. | citation-only |

- **The Cantor Diagonal Proofs legacy graph covers several arguments.** One legacy encoding
  record points to `data/atlas/legacy/cantor-diagonal-proofs/` with `argument_ids` = P1, P5,
  P7b. Its three sub-graphs are `cantor-power-set-theorem`, `rationals-are-countable` and
  `reals-are-uncountable-diagonal`.
- **P7a (decided by Gary, 2026-11-30).** The theorem record `two-symbol-sequences-uncountable`
  has the statement "The set of infinite sequences over two symbols is uncountable" (Cantor
  1891). The shared theorem `reals-uncountable` covers **P2, P7b and P8 only**. Its exact
  statement still has to be written.
- **P9 (decided by Gary, 2026-11-30).** P9 encodes the *general* diagonal lemma, now from
  Smith's *An Introduction to Gödel's Theorems* (2nd ed.), Theorem 24.4. Gödel 1931's specific
  construction (*Monatshefte für Mathematik und Physik* 38) is recorded as a possible later
  variant and is not in Phase 1.
- **P5 (decided by Gary, 2026-11-30).** P5 encodes the textbook zigzag enumeration, labelled
  "textbook form, not Cantor's own". Cantor's own treatment is in L-009 and L-012.
- **Copyright (decided by Gary, 2026-11-29).** P9, P10 and P11 are `citation-only`. Cantor
  (died 1918) is public domain, so P1, P2, P6 and P7a are `public-domain-text`. Lawvere 1969
  has a freely readable official reprint (TAC Reprints No. 15).
- **Deferred:** P3 (Gödel's L) and the full P4 stay deferred to Phase 2.

### Pilot growth (4 rows added)

Gary approved this on 2026-11-30, within the cap of about 5. The rows are **unseen proofs with
no legacy graph** that discriminate between the hypotheses, so they are **independent
discriminating cases**. They are double-encoded like the rest of category A.

**Place in the design grid:**

- G1 and G2: *refutes, not diagonal*.
- G3 and G4: *constructs, diagonal*.

| # | theorem_id | argument_id | variant_id | Argument | Design grid | Legacy | Double | Source | text_policy |
|---|---|---|---|---|---|---|---|---|---|
| 34 | `reals-uncountable` | `reals-uncountable.baire` | G1 | Baire-category proof that ℝ is uncountable | refutes, not diagonal | no | yes | Axler, *Measure, Integration & Real Analysis* (same edition and licence as row 8), **§6E, Baire's Theorem 6.76** (complete proof, pp. 185–186), followed on p. 186 by an **explicit unnumbered derivation that ℝ is uncountable**: ℝ is the union of its singletons, each closed with empty interior. **Verified (2026-11-30):** one free source both proves the theorem and derives the uncountability. **Notes for the argument record:** the derivation is a short remark, not a numbered corollary, and Axler presents it as an alternative to Cantor's proof and to 2.17. **Checked and insufficient:** University of Waterloo PMATH 351 notes, Ch. 7 (<https://math.uwaterloo.ca/~snew/PMATH351/Chap7Baire.pdf>). Theorem 7.14 gives only a proof *sketch*, and the notes never derive uncountability explicitly. Countable sets are first category (Note 7.11), but the step to "ℝ is uncountable" is left implicit. | citation-only (CC BY-NC) |
| 35 | `e-irrational` | `e-irrational.fourier` | G2 | Fourier's proof that e is irrational | refutes, not diagonal | no | yes | Feldman, Rechnitzer and Yeager, *CLP-2 Integral Calculus* (UBC; free online; typeset August 16, 2024; © 2017–2024; **CC BY-NC-SA 4.0**), **§3.7.4 "Irrationality of e", §3.7.4.1 "Proof 1" (Fourier)**, printed p. 384 onward (PDF pp. 391–393), <https://personal.math.ubc.ca/~CLP/CLP2/>. **Verified (2026-11-30):** the section numbering was confirmed in the online edition's table of contents, and the proof is complete. It assumes e = a/b, multiplies by b!, splits the series into an integer part and a tail, and bounds the tail strictly between 0 and 1 by a geometric series. (§3.7.4.2 is Pennisi's proof, which is not used.) | citation-only (CC BY-NC-SA) |
| 36 | `loeb-theorem` | `loeb-theorem.smith-igt` | G3 | Löb's theorem | constructs, diagonal | no | yes | Smith, *An Introduction to Gödel's Theorems*, 2nd ed. (Logic Matters 2020 reprint; same PDF and addresses as row 9), **Ch. 34, Theorem 34.4** (§34.4 "Henkin's Problem and Löb's Theorem"). **Verified:** the statement and a complete 12-step proof (PDF p. 270) are present. The proof uses the Diagonalization Lemma (Theorem 24.4) and the derivability conditions C1–C3; the conditions are taken as premises here and proved for PA in Ch. 35. | citation-only |
| 37 | `lambda-fixed-point` | `lambda-fixed-point.openlogic` | G4 | The fixed-point theorem of the λ-calculus (every term g has a fixed point) | constructs, diagonal | no | yes | Open Logic Project, *The Open Logic Text*, complete build, revision 2e19d09 (2026-11-24), CC BY 4.0, **Part IX, §41.12 "Fixed-Point Combinators"** (PDF p. 633), <https://builds.openlogicproject.org/open-logic-complete.pdf>. **Verified.** **Notes for the argument record:** the result is an **unnumbered construction**, not a numbered theorem. It sets l = λx. g(xx) and k = ll, shows k ↠ gk, and gives Curry's and Turing's combinators. The argument is complete but brief. | citation-only (CC BY) |

- **G1 uses the shared theorem `reals-uncountable`.** That makes it a fourth argument for that
  theorem, alongside P2, P7b and P8. This is a proposal, for Gary to confirm.
- **G1 and P8 share a book:** both come from Axler, so the two arguments share a
  source. Their proofs are distinct: Baire category for G1, outer measure for P8.

## B — comparison families (9)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 12 | `infinitude-of-primes` | `infinitude-of-primes.euclid` | — | **yes**: `data/atlas/legacy/infinitely-many-primes/` | no | Euclid, *Elements* **IX.20**, D. E. Joyce online edition, <https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html>. **Verified:** the proposition and its complete proof are present. |
| 13 | `infinitude-of-primes` | `infinitude-of-primes.euler` | — | no | no | **Primary source: K. Conrad, "The infinitude of the primes" (expository note), Theorem 4.1**, <https://kconrad.math.uconn.edu/blurbs/ugradnumthy/infinitudeofprimes.pdf>. **Rejected candidate:** Meštrović, "Euclid's theorem on the infinitude of primes: a historical survey of its proofs (300 B.C.–2022) and another new proof", arXiv:1202.3670**v4** (25 Jul 2023), §2.4. **Verified (Meštrović fails for this row):** Meštrović §2.4 gives only a short summary of Euler's argument, plus Sylvester's variant, and no complete proof. Conrad Theorem 4.1 gives Euler's proof in full (unique factorization and divergence of the harmonic series). **Decision (Gary, 2026-11-30): encode from Conrad, Theorem 4.1.** Meštrović §2.4 is recorded as a rejected candidate for this row (summary only). |
| 14 | `infinitude-of-primes` | `infinitude-of-primes.furstenberg` | — | no | no | Meštrović, arXiv:1202.3670v4 (title as in row 13), **§2.7**, p. 25, which reproduces Furstenberg's 1955 note in full. **Verified:** the quotation is complete. **Decision (Gary, 2026-11-30):** Furstenberg stays with Meštrović, who quotes the note in full. Conrad's note does **not** cover Furstenberg, so it is no backup for this row. |
| 15 | `euler-formula-planar` | `euler-formula-planar.cauchy` | — | no | no | Eppstein, "Twenty-one Proofs of Euler's Formula", **Proof 13: Triangle Removal**, <https://ics.uci.edu/~eppstein/junkyard/euler/triangle.html>. **Verified (scope note):** the proof is present, and Eppstein supplies the existence argument for a removable triangle that Cauchy lacked. But it **starts from a convex polyhedron's planar drawing**, not from a general connected multigraph with loops. **Decision (Gary, 2026-11-30): keep Proof 13.** **Notes for the argument record:** the adaptation from a convex polyhedron's drawing to the plane-graph statement (connected multigraph, loops and multiple edges allowed) is the **encoder's judgment call**. The encoder must describe it in the **encoding's `notes`**. |
| 16 | `euler-formula-planar` | `euler-formula-planar.edge-induction` | — | no | no | Eppstein, **Proof 4: Induction on Edges**, <https://ics.uci.edu/~eppstein/junkyard/euler/iedge.html>. **Verified:** it is stated for connected planar multigraphs and handles loops explicitly, matching Gary's statement exactly. The proof is complete. |
| 17 | `euler-formula-planar` | `euler-formula-planar.tree-cotree` | — | no | no | Eppstein, **Proof 1: Interdigitating Trees**, <https://ics.uci.edu/~eppstein/junkyard/euler/interdig.html>. **Verified:** stated for any connected embedded planar graph. The proof is complete but terse; it relies on the Jordan curve theorem and planar duality. |
| 18 | `pythagorean` | `pythagorean.euclid-I47` | — | **yes**: `data/atlas/legacy/pythagorean-theorem/`, multi-argument | no | Euclid, *Elements* **I.47**, D. E. Joyce online edition, <https://mathcs.clarku.edu/~djoyce/elements/bookI/propI47.html>. **Verified:** the proposition and its complete proof are present. |
| 19 | `pythagorean` | `pythagorean.similar-triangles` | — | **yes**: same multi-argument legacy record | no | Cut-the-Knot, "Pythagorean Theorem and its many proofs", <https://www.cut-the-knot.org/pythagoras/index.shtml>. **Proof #6** (Gary, 2026-11-30): the altitude AD gives three similar triangles, and the two ratios are summed. **Verified:** complete in text. |
| 20 | `pythagorean` | `pythagorean.rearrangement` | — | **yes**: same multi-argument legacy record | no | Cut-the-Knot (same page). **Proof #4** (Gary, 2026-11-30): four triangles in an (a+b)-square, with the area computed two ways. **Verified:** it has a written argument. **Why #9 was not used:** Proof #9, a rearrangement of rigid pieces with no algebra, consists of two pictures and essentially no text; the page itself says the pictures speak for themselves. An encoder working from the cited text would have no stated steps to encode. |

- **Euler's formula (decided by Gary, 2026-11-30).** The theorem statement is: "V − E + F = 2
  for every connected finite multigraph (loops and multiple edges allowed) with a fixed plane
  embedding, F counting the outer face."
- **Cauchy's proof** (row 15) is encoded in its plane-graph form. Its argument record must note
  the adaptation from Cauchy's polyhedral setting to plane graphs as a **judgment call**.
- **Pythagorean legacy.** The "Pythagorean Theorem Proof Comparison" hybrid graph is recorded as
  one legacy encoding with `argument_ids` = rows 18–20. Which legacy proof families correspond
  to which of these three arguments is TBD when the legacy record is written.

## C — calibration (2)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 21 | `sqrt2-irrational` | `sqrt2-irrational.hammack` | — | no | no | Hammack, *Book of Proof*, 3rd ed., Edition 3.4 (released February 5, 2025; © 2018), **§6.1, unnumbered Proposition "The number √2 is irrational"**, p. 139 (PDF p. 151), <https://richardhammack.github.io/BookOfProof/Main.pdf>. **Verified:** the proof by contradiction via a fully reduced fraction is complete. |
| 22 | `banach-fixed-point` | `banach-fixed-point.lebl` | — | no | no | Lebl, *Basic Analysis I*, version 6.3 (May 15, 2026), **Theorem 7.6.2** ("Contraction mapping principle or Banach fixed point theorem", §7.6, metric spaces), <https://www.jirka.org/ra/>. **Verified:** the proof is present and complete. |

Euclid's primes argument (row 12) also serves as calibration. It is not counted twice.

## D — diversity (3)

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 23 | `pigeonhole` | `pigeonhole.hammack` | — | no | no | Hammack, *Book of Proof*, 3rd ed., Edition 3.4 (released February 5, 2025; © 2018), **§3.9, Fact 3.10 (Pigeonhole Principle)**, derived from **Fact 3.9 (Division Principle)**, p. 104 (PDF p. 116), <https://richardhammack.github.io/BookOfProof/Main.pdf>. **Verified.** **Notes for the argument record:** the justification is an **informal averaging argument in prose**: the average is n/k, so not every box can be below it, and rounding gives the result. Hammack presents it as a "Fact", not a formal proof, and §12.3 restates it for functions. Encode the prose argument at the level it is stated. |
| 24 | `intermediate-value` | `intermediate-value.lebl` | — | no | no | Lebl, *Basic Analysis I*, version 6.3, **Theorem 3.3.8** ("Bolzano's intermediate value theorem", §3.3), proved via Lemma 3.3.7 (bisection). **Verified:** the proof is complete. Proposed version for the theorem record, for Gary to confirm: f : [a, b] → ℝ continuous and y strictly between f(a) and f(b) ⇒ ∃ c ∈ (a, b) with f(c) = y. |
| 25 | `lagrange-group-order` | `lagrange-group-order.judson` | — | no | no | Judson, *Abstract Algebra: Theory and Applications*, August 2026 edition (GFDL), **Theorem 6.2.2 (Lagrange)**, <https://judsonbooks.org/aata-files/aata-20260811.pdf>. **Verified:** the proof is present. It is brief and uses the coset bijection proved just before it (the lemma that left cosets have |H| elements). |

## E — existing corpus, fresh re-encoding (8; legacy exists for each)

Open Logic sources are all *The Open Logic Text*, complete build, revision 2e19d09
(2026-11-24), CC BY 4.0, <https://builds.openlogicproject.org/open-logic-complete.pdf>.

| # | theorem_id | argument_id | variant_id | Legacy | Double | Source |
|---|---|---|---|---|---|---|
| 26 | `fundamental-theorem-arithmetic` | `fundamental-theorem-arithmetic.judson` | — | **yes**: `data/atlas/legacy/fundamental-theorem-arithmetic/` | no | Judson, *AATA*, August 2026 edition, **Theorem 2.2.7** (Ch. 2). **Verified:** existence and uniqueness, with the proof present. |
| 27 | `goedel-completeness` | `goedel-completeness.openlogic` | — | **yes**: `data/atlas/legacy/godel-completeness/` | no | Open Logic, **Theorem 23.20 (Completeness Theorem), §23.8** (first-order, Henkin construction). **Verified:** the proof is present. (Theorem 13.6 is the propositional version, which is not the one wanted.) |
| 28 | `goedel-first-incompleteness` | `goedel-first-incompleteness.openlogic` | — | **yes**: `data/atlas/legacy/godel-first-incompleteness/`. The primary record is `godel-first-incompleteness.html` (15/17); the JSON is a divergent copy. | no | Open Logic, **Theorem 37.6, §37.3** (ω-consistent form; Rosser's version is 37.7). **Verified:** the proof is present, via Lemmas 37.3 and 37.5 and the fixed-point lemma (§37.2). |
| 29 | `halting-problem` | `halting-problem.turing` | — | **yes**: `data/atlas/legacy/turing-halting/` (manuscript Figure 10 only) | no | Open Logic, **Theorem 32.8 (Unsolvability of the Halting Problem), §32.4** (Turing machines). **Verified:** the proof is present. (§30.7 has a separate version for partial computable functions.) |
| 30 | `rice` | `rice.reduction-to-halting` | — | **yes**: `data/atlas/legacy/rice/` (manuscript Figure 11 only) | no | Open Logic, **Theorem 30.23 (Rice's Theorem), §30.20**. **Verified: the proof is by reduction to the halting problem.** It shows that a decision procedure for the index set would yield one for the halting problem. |
| 31 | `goodstein` | `goodstein.ordinal-descent` | — | **yes**: `data/atlas/legacy/goodstein-termination/` | no | A. Christenson, "An introduction to Goodstein's theorem", Stockholm University, Självständiga arbeten i matematik **2019:K38**, **Theorem 3 (Goodstein's theorem)**, Ch. 5, PDF p. 32, <https://kurser.math.su.se/pluginfile.php/16103/mod_folder/content/0/2019/2019_K38_report.pdf>. **Verified:** the proof is present; the ordinal assignment D_n strictly decreases. |
| 32 | `dickson` | `dickson.wu` | — | **yes**: `data/atlas/legacy/dickson/` (manuscript Figure 15 only) | no | M. Wu, "A Formally Verified Proof of Kruskal's Tree Theorem in Lean" (CMU, advisor J. Avigad), **§3.1, Theorem 3.1** (Dickson's lemma, via Lemma 3.1 on terminal members), <https://www.andrew.cmu.edu/user/avigad/Students/wu_thesis.pdf>. **Verified.** **Notes for the argument record:** the informal proof is present but **interleaved with Lean code**; encode the informal proof only. The thesis gives **no year** in its text, so cite it without one until a year is found. |
| 33 | `higman` | `higman.minimal-bad-sequence` | — | **yes**: `data/atlas/legacy/higman/` (manuscript Figure 16 only) | no | Wu (same thesis), **§3.2** (Higman's lemma: proof sketch §3.2.1, minimal bad sequence §3.2.2, continued §3.2.3), following Nash-Williams. **Notes for the argument record:** as for row 32, the proof is interleaved with Lean code (encode the informal proof only), and there is no year. |

## Totals

| | count |
|---|---|
| Arguments or variants | 37 (33 + pilot growth G1–G4) |
| Double-encoded (A, including G1–G4) | 15 |
| New encodings planned | 52 (15 × 2 + 22 × 1) |
| Arguments with a legacy graph | 17. A: P1, P5, P7b, P10, P11. B: Euclid primes and the three Pythagorean arguments. E: all eight. |
| Waist test (A, including G1–G4): legacy / independent / discriminating | 15 arguments: 5 with a legacy graph; **10 independent** (P2, P4-lemma, P6, P7a, P8, P9, G1–G4); of these **7 discriminate** (P2, P8, P9, G1, G2, G3, G4) |

## Recorded separately (not counted in the 37)

| Item | Status |
|---|---|
| Euclid Book I bundle | Legacy only: `data/atlas/legacy/euclid-book-i-bundle/`. To be split into separate arguments later. Not counted. |
| P3 (Gödel's L) | Deferred to Phase 2. |
| P4 (whole) | Deferred to Phase 2. Only the generic-real lemma scope (row 3) is in Phase 1. |
| P9 variant: Gödel 1931's specific construction | Possible later variant. Not in Phase 1. |
| Cantor–Schröder–Bernstein | Held out for replication. It is **first in the Phase 2 confirmatory replication** (L-013). Not encoded in Phase 1. |
| "Cantor Power Set proofs" | **Located**: the `cantor-power-set-theorem` sub-graph of Cantor Diagonal Proofs, not a separate entry. It is P1's legacy graph (row 1). |

## Exploratory status

**Every argument with a legacy graph** (the 17 above) has been seen by the hypothesis
developers. Its new encoding is therefore **exploratory, not an independent test**, however
blindly the encoders work. The waist test as a whole is an exploratory case series (L-013).

## Exploratory side studies

These are not independent tests.

- **Transformation-test set.** Transformations are applied to derived copies of the *new*
  encodings only, never to legacy graphs or to the originals. The set:
  - Euclid's primes (row 12);
  - the Cantor digit diagonal P7b (row 7);
  - Dickson's lemma (row 32).
- **Protocol comparison.** For each argument with a legacy graph, compare the legacy graph with
  its new encoding. This is ledger entry L-008 in
  [`DISCOVERY_LEDGER.md`](DISCOVERY_LEDGER.md). The legacy graph is read only for this
  comparison, after the new encoding is complete and reviewed.
