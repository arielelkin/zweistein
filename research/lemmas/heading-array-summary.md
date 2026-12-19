# What remains of three selected contacts with variable species

18 December 2026. Synthesis of the linked conditional theorems. No new computation, concrete tiling or priority claim.

## Scope of the reduction

Use exactly the two-active-species hypotheses in [the formal-frame theorem](heading-two-species.md). Both species are uniformly present in a plane tiling. Three native sides per species in corresponding cyclic order meet only their own slot across each positive contact, with matching native lengths at every such contact. The common formal directions, frame equations and direction tests there are required. No fixed choice between species partners is assumed. The formal directions can differ from the physical ones.

If there is no tiling of the unmarked pair with a nonzero translation, the [reviewed reduction](../reviews/heading-two-species.md) gives another array of whole matches, with constant hand within every row across slots i,j. Slot k connects rows. The formal triangles index physical polygons. The physical array need not have straight rows. All the exclusions below apply to this resulting array. To exclude a starting pair by tests depending on k, cover every remaining slot that can occur. None of these hypotheses has been deduced for an unrestricted convex pair.

## Physical headings

Lift each model's three directed native headings in counterclockwise order within one turn from the same first slot. Let d be the triple of second-model values minus first-model values. Equalities and progressions are independent of common rotations.

**Unless all three differences coincide, absence of a periodic alternative requires that two coincide, and after aligning these two directed headings all three selected midpoints must coincide between models up to a common translation.** In particular no pair in this scope with three distinct differences can force aperiodicity.

* Three distinct values admit no nonzero coefficient relation with zero coefficient sum and integer coefficients of magnitude at most two, except a progression. This follows by listing the nonzero absolute coefficient sizes 1,1,2. Use [exact real turns](heading-exact-seam-turn.md) and [row transport](heading-species-row-shifts.md) outside progressions. Both [middle base](heading-middle-base.md) and [middle side](heading-middle-side.md) are excluded. Reviews are [turns](../reviews/heading-exact-seam-turn.md), [transport](../reviews/heading-species-row-shifts.md), [base](../reviews/heading-middle-base.md) and [side](../reviews/heading-middle-side.md).
* When d_i=d_k differs from d_j, the [transverse cut](heading-transverse-columns.md) and [its review](../reviews/heading-transverse-columns.md) require midpoint coincidence. There is a horizontal limit in which j always preserves species. Interchange i,j for the symmetric case.
* When d_i=d_j differs from d_k, align i,j. The [linear transport theorem](heading-aligned-transport.md) requires equality of their midpoint separation vectors. Align the two midpoints by translation. The [variable-cap theorem](heading-variable-cap.md) then requires coincidence of the k midpoints. The reviews of [linear transport](../reviews/heading-aligned-transport.md) and [variable caps](../reviews/heading-variable-cap.md) passed. Even with this coincidence the i,j caps away from k must differ, by the [shared-cap theorem](heading-identical-cap.md) and [review](../reviews/heading-identical-cap.md).

For d_i=d_j distinct from d_k the [cap symmetry theorem](heading-cap-symmetry.md) and [review](../reviews/heading-cap-symmetry.md) require the nonzero difference of those cap indicators to have half-turn symmetry or to change sign under reflection in a line parallel to the i,j midpoint chord. This excludes different cap areas with exterior turn below π. If the entire array has one hand, one can always reselect the unequal slot as k by taking strips in the corresponding direction of the same formal triangle plane.

## Equal physical headings

Rotate the models to align all three directed headings and translate to coincide at the two k midpoints. Let u,v be the changes in the i,j midpoints and let p,q be their projections on the common directed k tangent. The following cases have periodic alternatives.

| Test | Reason |
| --- | --- |
| 0,p,q pairwise distinct | [Checkerboard projection](heading-midpoint-projection.md), [review](../reviews/heading-midpoint-projection.md) |
| p=0, q nonzero and u nonzero, or the swapped condition | [Transverse sums](heading-transverse-midpoints.md), [review](../reviews/heading-transverse-midpoints.md) |
| p=q nonzero and u differs from v | [Balanced projection](heading-balanced-projection.md), [revised review](../reviews/heading-balanced-revised.md) and [six-sector realization](heading-array-realization.md), [review](../reviews/heading-array-realization.md) |
| p=q=0, 0,u,v pairwise distinct and u+v nonzero | [Normal shifts](heading-normal-midpoints.md), [review](../reviews/heading-normal-midpoints.md) |
| 0,u,v pairwise distinct and all hands agree | [Vector projection](heading-midpoint-projection.md) |
| u=v and the i,j caps coincide after aligning these midpoints | [Shared cap](heading-identical-cap.md) |

Thus only repeated midpoint changes or the case p=q=0 and u+v=0 escape this table. The other useful tests are the [finite six-bit displacement criterion](heading-species-midpoints.md), [review](../reviews/heading-species-midpoints.md), and the [one fixed slot theorem](heading-one-fixed-slot.md), [review](../reviews/heading-one-fixed-slot.md). In particular preservation on one same-hand slot i requires aligned j,k headings and coincidence of all selected midpoints after aligning those directions. Exchange on i requires all three headings aligned and coincident j,k midpoint separation vectors. Unequal native i lengths force preservation on i. These requirements further narrow the residual cases.

## Restart boundary

The missing information in midpoint coincidences is in the actual unselected boundary arcs. A concrete next test is to classify the allowed six-tile lists at a seam from equality of oriented arc chains, retaining full source realizability when invoking the six-sector gluing theorem. Repeating an abstract heading word alone would be insufficient. No claim is made that any surviving coincidence is realized. Even complete coverage here would still require an independent argument establishing selected contacts and formal consistency, or a mechanism bypassing them, to settle the unrestricted problem.
