# Opposite-cut parallelograms with unequal marks and mixed rows

18 December 2026. The [independent review](../reviews/opposite-cut-unequal-mixed.md) confirmed this result conditional on the cited reductions. The reviewer audited the source and retained final output without a second full replay.

The domain is two convex parallelograms strictly truncated at two opposite corners each, with distinct uncut exterior angles both at least π/2. Whenever such a pair tiles the plane under unrestricted contact rules, it admits a doubly periodic tiling with at most eight tiles per period cell. No concrete metric witness is asserted.

## Reduction

The [unequal-mark constraint](opposite-cut-unequal-marked-angles.md) supplies a trivalent whole-edge honeycomb model with exactly one mark per vertex, whose rows each have marks at either 1 and 4 (type a), or 0 and 3 (type b). The [uniform-row test](opposite-cut-unequal-uniform.md) already handles any model with a single row type. It remains to handle models containing both row types. A model with both types has mixed contacts at each change of type along both transverse directions.

Use the sixteen labels of the row theorem (native pose bits 1, 2 and 4 for half-turn, reflection, and species, and bit 8 for row type). Axial length labels X, their reflected values, and bridge length labels L obey the same native equalities as in the [common-mark mixed proof](opposite-mark-mixed.md). Enumerate these equality partitions under the same native relabelings. The full angular-signature domain is invariant under these relabelings, so there is no loss in reducing the length partitions. Interchanging species reverses δ in the normalized coordinates and negates all normalized entries. The length-only pruning retains 6,344 distinct tables with mixed edges. Tables pruning to a single row type are covered by the uniform-row theorem whenever they admit an actual plane model.

The [normalized angle census](opposite-cut-unequal-angular-grid.md) gives 40,564 signatures. For an up triangle with cells (a,b,c) at (0,D0,D1), swap a,b if the common bottom row type is b, then test

    h[c] − h[b*] − u(b) − u(c) + 2u(a) = 0.

For a down triangle at (0,D3,D4), perform the same test with all three poses half-turned. A signature contains exactly the information needed to evaluate each test, since the four independent h entries determine the eight signed entries and u is binary. The constant forms are treated explicitly. Every actual pair gives a signature and induces both the length and angle constraints.

## Pruning and finite checks

Store each direction-d length-compatible edge (i,j*) as (d,i,j), d in {0,1,2}, and associate the mask of currently allowed angular patterns. Its opposite direction is addressed by toggling both pose bits 1. In the triangle at 0,Dd,D(d+1), the other two directed edges are (d+1,i,k),(d+2,j*,k), with cell at D(d+1) having pose k*. Their angle tests use ordered pose triples

    d=0: (i,j*,k*)
    d=1: (j,k,i*)
    d=2: (k*,i,j*).

For d=0 the order is already the canonical up triangle. For d=1 a half-turn about 0 and a change of anchor to the new position of the second cell gives the canonical up triangle. For d=2 changing anchor to the third cell already gives the canonical up triangle. Switching i and j uses the half-turned triangle on the other side. For each side, retain a pattern only if at least one third pose gives two surviving neighboring edges and passes the relevant angular gate. Recursion of this operation to stability preserves all actual plane models, including any with a mixed edge.

For each pattern surviving on a mixed edge, check all sheared index tori of area up to twelve. The solver enforces both triangle orientations and all three directional edge conditions, including all wrap identifications. A witness can cover several patterns at once by evaluating every edge and every triangle in it for all those patterns. When no such torus is found, the solver checks the open 5 by 5 grid with every fully contained edge and triangle. An empty open grid is a proof of nonexistence of a plane model for that exact table and signature. A nonempty open grid without a small torus is a residue. No finite torus failure provides an emptiness conclusion.

A verified torus for the signature of actual polygons develops in the plane by the [general hexagon reduction](two-hexagon-global-sft-encoding.md). The same development applies in both the uniform and mixed cases. Neither independent length and angle relaxation nor the enumeration claims joint geometric realizability of every table.

## Replay

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-unequal-mixed.py

Deterministic standard Python in the locked environment. No timeout or randomness. [Retained progress and results](../searches/opposite-cut-unequal-mixed.stdout). The run finished all 6,344 length tables. After support pruning, there were 189,407,730 table/signature pairs retaining a mixed edge. All had a torus witness.

| Witness area | Covered pairs |
| --- | ---: |
| 1 | 263 |
| 2 | 189,385,918 |
| 4 | 21,444 |
| 6 | 81 |
| 8 | 24 |

Areas may be nonminimal when a witness covers multiple signatures at once. There were no cases requiring an open-grid test, and no residues. Combined with the uniform-row bound of eight, this proves the claimed bound for unequal marks. The independently reviewed common-mark result gives the analogous bound of twelve when the two marks agree, covering all opposite-cut pairs with both uncut exterior angles at least π/2. The condition on the marked angles enters through mark cleaning. This result leaves the plane-tiling problem outside these hypotheses open.
