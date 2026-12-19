# Unequal uncut angles with uniform row type

18 December 2026. **Internal proof awaiting independent review.** Analytic reduction with exact finite enumeration. No concrete metric witness.

Consider two convex parallelograms strictly truncated at two opposite corners each, and suppose their two uncut exterior angles are distinct and each at least π/2. If a cleaned one-mark honeycomb plane model has uniform row type, the pair has a doubly periodic tiling with at most eight tiles per period cell. This includes the case where the axial and slant length pools are disjoint, since such a model then cannot have a mixed row transition.

By the [unequal-angle constraint](opposite-cut-unequal-marked-angles.md), rotate coordinates to take type a. The species is then constant along D0, or constant along D1. Reflection in the abstract D2 axis interchanges −D0 and D1, while preserving the type-a mark positions 1 and 4 (its edge permutation is e↦4−e). Hence a valid model can always be indexed so species is constant along D0.

Use the pose data and bits of the [row theorem](opposite-cut-rows.md). In each up triangle the two bottom cells a,b have the same species. Its angle equation reduces to A[c]=A[b*]. For the other orientation the two cells in the same row likewise have the same species, and the half-turn gives the identical equality for the slant. Thus there are just the three edge equality conditions and same species along D0. Combine L and A into Z. With successive axial steps −D0,D1 and diagonal step D2, the rule on the resulting ordered triangle (p,q,r) reads

    species(p)=species(q),   X[p*]=X[q],
    X[q* XOR 2]=X[r XOR 2],   Z[p*]=Z[r].

Each up-triangle angle condition follows from this rule, as does each down-triangle condition by half-turn. The second axial direction never tests species directly. An actual model can have either or both species present. The general flat development of the hexagon reduction applies to any successful assignment.

In the exact replay, enumerate all 4,140 equality partitions of the eight X slots, taking the canonical 268 under independent pose-bit choices in each species and interchange of the species. Unlike the common-angle argument, no XOR 2 invariance of the Z partition is imposed. Retain all 4,140 choices of Z up to the stabilizer of X. These operations preserve the species equality test. For each pair use the axes solver's three support checks to delete triangles that cannot occur. Search compatible tori through area eight by testing both orientations on every triangle. A branch is proved empty only when every triangle is deleted by support propagation. The retained replay is

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-unequal-uniform.py

The deterministic Python replay has no timeout or randomness. All 569,867 representative pairs were resolved.

| Outcome | Count |
| --- | ---: |
| Pruned to empty | 86,367 |
| First torus area 1 | 25,510 |
| First torus area 2 | 451,938 |
| First torus area 4 | 5,952 |
| First torus area 6 | 89 |
| First torus area 8 | 11 |

Every plane model belongs to a nonempty case, so a torus witness develops by the general hexagon reduction. No failure to find a bounded torus is used as an emptiness test. Mixed row types remain outside this result.
