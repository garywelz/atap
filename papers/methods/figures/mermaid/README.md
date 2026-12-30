# Methods paper figures in Mermaid

The same graphs as the paper's Figures 1 to 3, rendered by `scripts/atlas/gen_mermaid.py` with the atlas colours and shapes. The W1′ waist has a thick dark-blue outline; a candidate that is not a waist has a dashed outline. The paper's own figures are the Graphviz drawings beside this folder, which also give C and V. Made by `make_figures.py`; do not edit by hand.

## Figure 1. P9, the diagonal lemma (Claude's encoding)

```mermaid
---
title: P9 diagonal lemma, Claude
---
flowchart TD
  n_n1[/"Premise (theorem condition): T is nice"/]
  n_n2[/"Premise (theorem condition): φ is a one-variable wff"/]
  n_n3[/"Premise (background fact): Nice theories capture diag_T"/]
  n_n4[/"Premise (definition): Definition of diagonalization"/]
  n_n5[/"Premise (definition): Definition of capturing"/]
  n_n6[/"Premise (definition): Definition of diag_T"/]
  n_n7["Construction: Choose Diag_T"]
  n_n8["Construction: Define ψ"]
  n_n9["Construction: Construct γ"]
  n_n10("Assertion: (i) γ unpacked in T")
  n_n11("Assertion: Value of diag_T at ⌜ψ⌝")
  n_n12("Assertion: (ii) Diag_T pins down ⌜γ⌝")
  n_n13("Assertion: Replace Diag_T by identity")
  n_n14["Conclusion: (iii) Diagonal sentence for φ"]
  n_n1 --> n_n7
  n_n3 --> n_n7
  n_n2 --> n_n8
  n_n7 --> n_n8
  n_n8 --> n_n9
  n_n4 --> n_n10
  n_n8 --> n_n10
  n_n9 --> n_n10
  n_n6 --> n_n11
  n_n9 --> n_n11
  n_n5 --> n_n12
  n_n7 --> n_n12
  n_n11 --> n_n12
  n_n10 --> n_n13
  n_n12 --> n_n13
  n_n13 --> n_n14
  n_n9 --> n_n14
  classDef premise fill:#dee2e6,stroke:#868e96,color:#1e1e1e
  classDef assumption fill:#ffd43b,stroke:#f59f00,color:#1e1e1e
  classDef construction fill:#ffc078,stroke:#e8590c,color:#1e1e1e
  classDef assertion fill:#8ce99a,stroke:#40c057,color:#1e1e1e
  classDef inference fill:#74c0fc,stroke:#4dabf7,color:#1e1e1e
  classDef algorithm_capsule fill:#63e6be,stroke:#0ca678,color:#1e1e1e
  classDef contradiction fill:#ff8787,stroke:#e03131,color:#1e1e1e
  classDef conclusion fill:#b197fc,stroke:#7950f2,color:#1e1e1e
  class n_n1,n_n2,n_n3,n_n4,n_n5,n_n6 premise
  class n_n7,n_n8,n_n9 construction
  class n_n10,n_n11,n_n12,n_n13 assertion
  class n_n14 conclusion
  class n_n7 waist
  classDef waist stroke:#1f2a8a,stroke-width:5px
  classDef candidate stroke:#333333,stroke-width:3px,stroke-dasharray:6 4
```

## Figure 2a. G2, e is irrational, as encoded (Claude)

```mermaid
---
title: G2 as encoded, Claude
---
flowchart TD
  n_p1[/"Premise (definition): Definition of rational number"/]
  n_p2[/"Premise (definition): Definition of irrational number"/]
  n_p3[/"Premise (definition): Definition of factorial"/]
  n_p4[/"Premise (background fact): Maclaurin series of the exponential"/]
  n_p5[/"Premise (imported lemma): Geometric series formula"/]
  n_a1(["Assumption: Suppose e is rational"])
  n_s1["Construction: Write e as a/b"]
  n_s2("Assertion: Series expression for a/b")
  n_s3("Assertion: Multiply by b!")
  n_s4("Assertion: Left-hand side is an integer")
  n_s5["Construction: Split the series into A and B"]
  n_s6("Assertion: Factorial ratio for n at most b")
  n_s7("Assertion: A is a finite sum of integers")
  n_s8("Assertion: A is an integer")
  n_s9("Assertion: B is positive")
  n_s10("Assertion: Upper bound for each term of B")
  n_s11("Assertion: When the bound is strict")
  n_s12("Assertion: B is below a geometric series")
  n_s13("Assertion: Geometric series equals 1/b")
  n_s14("Assertion: B lies strictly between 0 and 1")
  n_s15("Assertion: B is not an integer")
  n_x1{{"Contradiction: Integer equals integer plus non-integer"}}
  n_c1["Conclusion: e is irrational"]
  n_a1 --> n_s1
  n_p1 --> n_s1
  n_s1 --> n_s2
  n_p4 --> n_s2
  n_s2 --> n_s3
  n_s1 --> n_s3
  n_s1 --> n_s4
  n_s3 --> n_s4
  n_p3 --> n_s4
  n_s3 --> n_s5
  n_s1 --> n_s6
  n_p3 --> n_s6
  n_s5 --> n_s7
  n_s6 --> n_s7
  n_s7 --> n_s8
  n_s5 --> n_s9
  n_s1 --> n_s10
  n_p3 --> n_s10
  n_s10 --> n_s11
  n_s5 --> n_s12
  n_s10 --> n_s12
  n_s11 --> n_s12
  n_s12 --> n_s13
  n_p5 --> n_s13
  n_s1 --> n_s13
  n_s9 --> n_s14
  n_s12 --> n_s14
  n_s13 --> n_s14
  n_s1 --> n_s14
  n_s14 --> n_s15
  n_s3 --> n_x1
  n_s4 --> n_x1
  n_s5 --> n_x1
  n_s8 --> n_x1
  n_s15 --> n_x1
  n_x1 --> n_c1
  n_a1 --> n_c1
  n_p2 --> n_c1
  classDef premise fill:#dee2e6,stroke:#868e96,color:#1e1e1e
  classDef assumption fill:#ffd43b,stroke:#f59f00,color:#1e1e1e
  classDef construction fill:#ffc078,stroke:#e8590c,color:#1e1e1e
  classDef assertion fill:#8ce99a,stroke:#40c057,color:#1e1e1e
  classDef inference fill:#74c0fc,stroke:#4dabf7,color:#1e1e1e
  classDef algorithm_capsule fill:#63e6be,stroke:#0ca678,color:#1e1e1e
  classDef contradiction fill:#ff8787,stroke:#e03131,color:#1e1e1e
  classDef conclusion fill:#b197fc,stroke:#7950f2,color:#1e1e1e
  class n_p1,n_p2,n_p3,n_p4,n_p5 premise
  class n_a1 assumption
  class n_s1,n_s5 construction
  class n_s2,n_s3,n_s4,n_s6,n_s7,n_s8,n_s9,n_s10,n_s11,n_s12,n_s13,n_s14,n_s15 assertion
  class n_x1 contradiction
  class n_c1 conclusion
  class n_s1 waist
  classDef waist stroke:#1f2a8a,stroke-width:5px
  classDef candidate stroke:#333333,stroke-width:3px,stroke-dasharray:6 4
```

## Figure 2b. G2 with the definition of rational removed

```mermaid
---
title: G2 without the definition of rational
---
flowchart TD
  n_p2[/"Premise (definition): Definition of irrational number"/]
  n_p3[/"Premise (definition): Definition of factorial"/]
  n_p4[/"Premise (background fact): Maclaurin series of the exponential"/]
  n_p5[/"Premise (imported lemma): Geometric series formula"/]
  n_a1(["Assumption: Suppose e is rational"])
  n_s1["Construction: Write e as a/b"]
  n_s2("Assertion: Series expression for a/b")
  n_s3("Assertion: Multiply by b!")
  n_s4("Assertion: Left-hand side is an integer")
  n_s5["Construction: Split the series into A and B"]
  n_s6("Assertion: Factorial ratio for n at most b")
  n_s7("Assertion: A is a finite sum of integers")
  n_s8("Assertion: A is an integer")
  n_s9("Assertion: B is positive")
  n_s10("Assertion: Upper bound for each term of B")
  n_s11("Assertion: When the bound is strict")
  n_s12("Assertion: B is below a geometric series")
  n_s13("Assertion: Geometric series equals 1/b")
  n_s14("Assertion: B lies strictly between 0 and 1")
  n_s15("Assertion: B is not an integer")
  n_x1{{"Contradiction: Integer equals integer plus non-integer"}}
  n_c1["Conclusion: e is irrational"]
  n_a1 --> n_s1
  n_s1 --> n_s2
  n_p4 --> n_s2
  n_s2 --> n_s3
  n_s1 --> n_s3
  n_s1 --> n_s4
  n_s3 --> n_s4
  n_p3 --> n_s4
  n_s3 --> n_s5
  n_s1 --> n_s6
  n_p3 --> n_s6
  n_s5 --> n_s7
  n_s6 --> n_s7
  n_s7 --> n_s8
  n_s5 --> n_s9
  n_s1 --> n_s10
  n_p3 --> n_s10
  n_s10 --> n_s11
  n_s5 --> n_s12
  n_s10 --> n_s12
  n_s11 --> n_s12
  n_s12 --> n_s13
  n_p5 --> n_s13
  n_s1 --> n_s13
  n_s9 --> n_s14
  n_s12 --> n_s14
  n_s13 --> n_s14
  n_s1 --> n_s14
  n_s14 --> n_s15
  n_s3 --> n_x1
  n_s4 --> n_x1
  n_s5 --> n_x1
  n_s8 --> n_x1
  n_s15 --> n_x1
  n_x1 --> n_c1
  n_a1 --> n_c1
  n_p2 --> n_c1
  classDef premise fill:#dee2e6,stroke:#868e96,color:#1e1e1e
  classDef assumption fill:#ffd43b,stroke:#f59f00,color:#1e1e1e
  classDef construction fill:#ffc078,stroke:#e8590c,color:#1e1e1e
  classDef assertion fill:#8ce99a,stroke:#40c057,color:#1e1e1e
  classDef inference fill:#74c0fc,stroke:#4dabf7,color:#1e1e1e
  classDef algorithm_capsule fill:#63e6be,stroke:#0ca678,color:#1e1e1e
  classDef contradiction fill:#ff8787,stroke:#e03131,color:#1e1e1e
  classDef conclusion fill:#b197fc,stroke:#7950f2,color:#1e1e1e
  class n_p2,n_p3,n_p4,n_p5 premise
  class n_a1 assumption
  class n_s1,n_s5 construction
  class n_s2,n_s3,n_s4,n_s6,n_s7,n_s8,n_s9,n_s10,n_s11,n_s12,n_s13,n_s14,n_s15 assertion
  class n_x1 contradiction
  class n_c1 conclusion
  class n_s1 candidate
  classDef waist stroke:#1f2a8a,stroke-width:5px
  classDef candidate stroke:#333333,stroke-width:3px,stroke-dasharray:6 4
```

## Figure 3. P1, Cantor 1891 (Claude's encoding)

```mermaid
---
title: P1 Cantor 1891, Claude
---
flowchart TD
  n_n1[/"Premise (definition): Equal power"/]
  n_n2[/"Premise (definition): Smaller power"/]
  n_n3["Construction: The set L"]
  n_n4["Construction: The set M"]
  n_n5["Construction: Single-point functions"]
  n_n6("Assertion: Subset matches L in power")
  n_n7("Assertion: M is not smaller than L")
  n_n8(["Assumption: Suppose equal power"])
  n_n9("Assertion: Correspondence of M with z")
  n_n10["Construction: Two-variable function φ"]
  n_n11["Construction: Diagonal function g"]
  n_n12("Assertion: g belongs to M")
  n_n13("Assertion: g is missed by φ")
  n_n14["Inference: M and L differ in power"]
  n_n15("Assertion: M is greater for this L")
  n_n16["Conclusion: Theorem for every set"]
  n_n17{{"Contradiction: g is and is not represented"}}
  n_n18[/"Premise (imported lemma): Cited comparison result"/]
  n_n3 --> n_n4
  n_n3 --> n_n5
  n_n4 --> n_n5
  n_n1 --> n_n6
  n_n3 --> n_n6
  n_n5 --> n_n6
  n_n2 --> n_n7
  n_n5 --> n_n7
  n_n6 --> n_n7
  n_n1 --> n_n9
  n_n3 --> n_n9
  n_n4 --> n_n9
  n_n8 --> n_n9
  n_n4 --> n_n10
  n_n9 --> n_n10
  n_n3 --> n_n11
  n_n10 --> n_n11
  n_n4 --> n_n12
  n_n11 --> n_n12
  n_n10 --> n_n13
  n_n11 --> n_n13
  n_n10 --> n_n17
  n_n12 --> n_n17
  n_n13 --> n_n17
  n_n8 --> n_n14
  n_n17 --> n_n14
  n_n7 --> n_n15
  n_n14 --> n_n15
  n_n18 --> n_n15
  n_n15 --> n_n16
  classDef premise fill:#dee2e6,stroke:#868e96,color:#1e1e1e
  classDef assumption fill:#ffd43b,stroke:#f59f00,color:#1e1e1e
  classDef construction fill:#ffc078,stroke:#e8590c,color:#1e1e1e
  classDef assertion fill:#8ce99a,stroke:#40c057,color:#1e1e1e
  classDef inference fill:#74c0fc,stroke:#4dabf7,color:#1e1e1e
  classDef algorithm_capsule fill:#63e6be,stroke:#0ca678,color:#1e1e1e
  classDef contradiction fill:#ff8787,stroke:#e03131,color:#1e1e1e
  classDef conclusion fill:#b197fc,stroke:#7950f2,color:#1e1e1e
  class n_n1,n_n2,n_n18 premise
  class n_n8 assumption
  class n_n3,n_n4,n_n5,n_n10,n_n11 construction
  class n_n6,n_n7,n_n9,n_n12,n_n13,n_n15 assertion
  class n_n14 inference
  class n_n17 contradiction
  class n_n16 conclusion
  class n_n4 candidate
  classDef waist stroke:#1f2a8a,stroke-width:5px
  classDef candidate stroke:#333333,stroke-width:3px,stroke-dasharray:6 4
```
