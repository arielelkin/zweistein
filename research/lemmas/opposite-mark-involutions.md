# Opposite marks with arbitrary intervening angles

18 December 2026. **Internal proof with exact finite computation**. [Independent review](../reviews/opposite-mark-involutions.md) passed. Depends on the [row theorem](opposite-cut-rows.md), [general hexagon reduction](two-hexagon-global-sft-encoding.md) and [triangle search](opposite-cut-axis-swap.md).

On each of two convex hexagons mark two opposite corners. Require all four marked corners to have a common exterior angle α and no admissible trivalent vertex to contain two marked corners. For instance α may be at least π/2. Call a side incident to a mark axial and either of the remaining sides a bridge. Assume there is a trivalent whole-edge plane model with exactly one mark per vertex, with bridges matched only to bridges. Then there is a doubly periodic model with at most eight tiles per cell. In particular if axial and bridge lengths are disjoint pools, **any unrestricted tiling implies this periodic alternative** by the defect and mark cleaning arguments in the row theorem.

No relation between the two exterior angles on a bridge is assumed. The hypothesis on the model does not resolve an input that requires mixed rows.

## Coding

Take edge e from corner e to e+1 in cyclic order modulo six, with marked corners 1 and 4. In a regularized model use the stripe proof of the row theorem. Different neighboring row types would exchange axial sides and bridges, so after a global dihedral indexing all marks are at 1 and 4. Use pose bits 4 for species, 1 for a half-turn (edge e becomes e+3), and 2 for the reflection taking edge e to 4−e. The reflection exchanges edges 0,4 and fixes 2,5 individually. Denote the two involutions on poses by * and f respectively.

Define X[k] to be the length at edge 0 of pose k. Edge 4 thus has length X[fk], and the opposite sides use k*. At edge 5 record the signature

    Z[k]=(length, exterior angle at 5, exterior angle at 0).

Reflection f exchanges the angular entries, so the equality partition of Z is invariant under f. Write β=π−α. Along a matched bridge the two remaining corners at its two ends must be marked, since the incident bridge endpoints are unmarked. Thus its partner signature must be

    T(L,p,q)=(L,β−q,β−p).

T commutes with the exchange of angular entries and is an involution. If both species appear, all signatures have their partners among these eight entries, since both bridges of either species occur and reflection supplies the exchanged order. In the omission case one can replace the unused species by a second copy of the occurring species in the enumeration. This preserves the hypotheses and any output then uses only the original occurring polygon.

Two constraints reduce the abstract set of commuting involutions.

* T fixes a signature exactly when its angular entries sum to β. The two bridges' four angles sum to 2β by the hexagon turn sum, so k and k* have the same fixed status.
* If T maps a signature to its own angular exchange, both angles are β/2. Thus it fixes that signature.

On the triangle of cells a,b,c reached in succession by steps −D0 and D1, with total D2, the conditions are

    X[a*]=X[b],     X[f b*]=X[f c],     T Z[a*]=Z[c].

The other triangle orientation uses half-turned poses as in the axes proof. These constraints suffice on the plane because every marked vertex has its two unmarked corners meeting across a bridge, and the general flat development applies.

## Exact enumeration

[Replay](../searches/opposite-mark-involutions.py) in the locked Python environment, no timeout or randomness.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-mark-involutions.py

As in the axes proof there are 268 representatives of X under independent choices of the two pose bits on each species and species exchange. All these operations commute with f and *. For each of the 164 f-invariant partitions of eight slots, enumerate every commuting involution on classes. For an unassigned class choose any still unassigned image with f-orbit of the same size, simultaneously prescribing both inverses and both f-images. This is exhaustive also when the two orbits coincide (identity or exchange). Keep the two constraints above, leaving 296 mating tables. Encode each by the eight sets of partners.

For each of 268 × 296 cases prune triples by support across all three sides until stable. No plane triple can disappear by induction. For nonempty sets the imported torus search tries all shears and rectangular sizes of area through eight, testing both orientations at every cell directly. All outcomes were

| Empty or first witness area | Count |
| --- | ---: |
| Empty | 20,274 |
| 1 | 4,599 |
| 2 | 48,341 |
| 3 | 1 |
| 4 | 5,858 |
| 6 | 34 |
| 8 | 221 |

Thus no period conjecture or unbounded inference from failure of a torus test is required. The overestimated tables introduce no concrete new metric tiling. An earlier discarded exploratory version left out the two fixed-signature constraints and included spurious tables.
