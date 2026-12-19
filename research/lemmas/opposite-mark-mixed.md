# Arbitrary hexagons with common opposite marks

18 December 2026. The [independent review](../reviews/opposite-mark-mixed.md) confirmed the proof, code logic and reported table. The reviewer did not repeat the full search.

On each of two convex hexagons mark a pair of opposite corners. Suppose the four marks have a common exterior angle α and no admissible trivalent star contains two marks. In particular these conditions hold for two right angles in opposite positions on each hexagon. Then if the pair admits any unrestricted plane tiling it admits a doubly periodic one with at most twelve tiles per cell. All other angles, lengths and contact types are unrestricted. This is a sufficient condition for a periodic alternative and introduces no concrete metric example.

## Reduction to pairwise tests

Use [the general hexagon limit and development](two-hexagon-global-sft-encoding.md) and [the one-mark cleaning and row argument](opposite-cut-rows.md). These give a trivalent whole-edge honeycomb model with exactly one mark per vertex, whose rows each have marks at either 1 and 4 (type a), or 0 and 3 (type b). Use the eight poses k and definitions of *, f, X, β and bridge from [the same-role theorem](opposite-mark-involutions.md). Add bit 8 for type b, obtained from a by reindexing edges e to 3−e and corners e to 4−e. If no pair of consecutive rows differs in type, the same-role theorem already supplies a periodic alternative.

In type a, let L[k] denote bridge length at side 5. Let p[k] denote the exterior angle at 5. Its companion at 0 is p[fk]. The row length rules in the earlier computation apply verbatim, with no parallelogram assumption. Indeed in type a the six lengths are

    X[k], X[f k*], L[k*], X[k*], X[f k], L[k].

Along D0 require the same row type. On D1,D2 between lower k and upper l require the following additional tests according to which sides are bridges.

* If the upper side is a bridge, require p[k*]+p[f l]=β.
* If the lower side is a bridge, require p[f k*]+p[l]=β.

To see this, on D1 the incident corners are (1,5),(2,4) and on D2 they are (2,0),(3,5) in lower and upper order. Substitution of the reflection indices gives exactly the two tests for the endpoint pairs having no mark. For instance on D1 an upper bridge occurs in type b and the (2,4) comparison uses lower p[k*] and upper p[f l]. Both D0 endpoints have a mark among their two incident cells. Thus each grid vertex has exactly one mark and the two other corners are complementary in the required sense. Any periodic solution gives the asserted plane model by flat development.

## All angular equality patterns

Put a[k]=2p[k]−β. For each species the four entries sum to zero because they enumerate all four unmarked corners, of total exterior angle 2β. Every comparison above tests a[i]+a[j]=0 for one of 36 unordered pairs with repetition on eight indices. We enumerate possible zero sets on the six-dimensional space with the two species sums imposed. Including unrealizable angular patterns is harmless.

The replay starts with three independent coordinates per species and the fourth equal to their negative sum. At a node store the coefficient vectors of the 36 forms on the current subspace. Record which vanish identically. For each nonzero form t impose t=0 by eliminating a coordinate j with t[j] nonzero, replacing every form u by

    t[j] u − u[j] t.

The common nonzero scale does not affect zeros. This computes the restriction with one redundant coordinate. Each visited subspace equals the common kernel of the forms recorded there, since all its defining equations are among them. Thus repeated zero sets can be skipped. Every actual input's zero set is reached by imposing all its vanishing equations in succession. This gives 9,298 sets.

## Replay

[Exact Python script](../searches/opposite-mark-mixed.py), importing the length relations, pruning and assignment search of [the row script](../searches/opposite-cut-rows.py). Locked environment, no timeout, randomness or numerical decisions.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-mark-mixed.py

Use the same 268 axial representatives, this time **without** the preliminary distinct-leg test. Extend each partition by all four bridge lengths with L[f k]=L[k]. The native relabelings simply permute the angular slots within or between species, preserving their sum constraints. Skip disjoint length pools and prune by both triangles per edge using lengths alone. Keep each distinct six-direction relation table with mixed contacts once, giving 6,344 tables. No discarded table can be needed to realize a plane model with mixed contacts.

For each retained table store a 9,298-bit set per allowed directed edge. Initially retain the patterns passing both angular conditions. As in the row proof, neighbor j* is recorded as j. Repeatedly intersect each bit set with the union of the intersections for each pair of possible supporting edges on one side, then likewise the other side. The three opposite directions use both indices toggled. Updates may be in place, since no actual plane edge can lose its pattern by this operation. Iterate to stability. Only patterns retaining some mixed edge need further processing.

Select a surviving pattern and use its pruned edges on index tori of area up to twelve, in increasing area. On success remove all remaining patterns simultaneously supporting every directed edge of that witness. If no torus appears, exhaust the open 5 by 5 grid. On failure of that open test also exclude any patterns whose pruned edges are a subset of the tested ones. A surviving open assignment would instead be reported as a residue. The complete run returned

| Outcome | Table and pattern pairs |
| --- | ---: |
| Torus area 1 | 473,448 |
| 2 | 7,115,750 |
| 3 | 16 |
| 4 | 83,416 |
| 6 | 421 |
| 8 | 823 |
| 10 | 16 |
| 12 | 2 |
| Empty open grid | 10 |
| Residue | 0 |

These are witness areas, potentially nonminimal for patterns removed in bulk. The 7,673,902 cases exhaust the mixed survivors. In particular the bounded torus search is used only for positive witnesses, and the open failures exclude infinite labelings. No conclusion is claimed for arbitrary unequal marked angles or nonopposite positions.
