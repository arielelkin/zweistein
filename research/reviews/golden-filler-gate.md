# Independent review of the golden filler deformation and shared-length gate

18 December 2026.

## Fixed-registration deformation

**Verdict: valid for both periodic realizations and the stated registration count.** The count concerns registrations within the fixed six-face seam system. Atlas inequivalence against the previous catalog was screened numerically in the source.

I replayed the exact Sage calculation and byte-compared its output with the retained drawing JSON. Both systems have rank 38, congruent nullities 3, 4 and 5, and 64 out of 1000 registrations supporting an unequal pentagon. The 1000 are the full Cartesian product of the ten cyclic and reverse-cyclic identifications on each of the three other pentagons once the first is fixed. Exact side-length matching determines congruence with these turns. The positive embedding fixes the signs of lengths and period orientation. Every registration contains the regular base point.

The 45-parameter decomposition is 27 lengths, 12 start coordinates, four period coordinates and two splits. The two Q length words use the same seven variables and their directions differ by a half-turn. The seam equations use exact original placements and check uniqueness of the opposite segment at integer lattice offset. This also ensures zero distributional derivative of the periodized sum of tile indicators when the inequalities stay strict. The constant multiplicity remains one by testing a point initially away from the boundaries. For the two saved parameters the stronger direct check is available. Closure and positive edges with the original strict turns give convex polygons. Projection onto the dual period axes bounds every possibly intersecting translate by the enumerated lattice box. The separating-axis test excludes interior overlap, and exact area equality on the torus excludes an open gap. The displayed coordinates and lattice basis regenerate byte-for-byte, and the atlas builder links both stable records to the construction.

## Shared-length bound

**Verdict: valid.** The parity slack per star and per P is a nonnegative integer and total slack has boundary order. The cost identity follows because each 334 with a Q corner of size 3 charges its sole P, each alternating 2233 charges its two P copies, and F23 charges one P regardless of the host. A clean P has exactly three PQ contacts. Each non-whole PQ contact has a proper endpoint in a flat host, which can witness only one such contact. Thus at least 3p−f−g = 2p+q+2z contacts are whole up to boundary error. There are quadratically many Q since nonzero star charge requires Q and total tile count is quadratic. Either inventory of at most two slots contradicts the whole-contact count.

## Three shared slots on each shape

**Verdict: valid.** The upper bound of 3q on whole PQ contacts forces boundary-order counts of 2233 and flat events. Excluding them gives arbitrarily large full-contact disks. The limit uses finite nearest-neighbor poses along whole sides and preserves separation and coverage. At each Q the transition at 3 pairs with the transition of another Q at 4 in the same 334. The even transition count and three-slot bound remove the exceptional tiles at boundary order. The resulting limit has exactly three PQ sides per Q in one arc.

A P has two nonadjacent PP sides because its cost has QQ neighbors and its other corners change neighbor species. Its two banks offer a single and a double. Reading from the middle of any double, the next whole PQ arc uses the second edge of that double, a single, then the first edge of the next double. No Q can face P across a corner because their intersection is convex. This forces the alternating double bank in both directions. Equal lengths of the two private sides give a reflection of P by projecting the closure equation perpendicular to the fifth-root direction fixed by the reflection permutation that swaps those sides. Either equality pattern permits the same private-slot registration across a seam. The side reflection fails the required bank alternation and the half-turn gives it. The midpoint chords continue straight indefinitely and lie in disjoint parallel lines. Finitely many translation classes of the chains follow from a fixed oriented chord and the forced half-turns. There are infinitely many chains since every Q meets P and tile diameters are bounded. Two matching chains give a strip whose translation repeats matching half-pentagons along the cuts.

## Whole-edge gate with at most five shared Q slots

**Verdict: valid.** Start with a whole-edge realization and take the same clean limits, retaining 2233. Each Q arc starts at 3 and ends at 4, and the end QQ side pairs with a start QQ side. With at most five PQ slots these two QQ sides are distinct because Q has seven sides. When both sides at 3 are shared, subtract those two from the slot inventory and apply the average 3+6z/q. With exactly one private side at 3 the arc is the fixed maximal shared run. If that run contains 2 in its interior, all Q have their 2 in 2233 and the average demands six sides, a contradiction. Otherwise the required run length is three. For P with exactly three shared slots the two PP sides are its private slots and the chord proof applies.

Replay:

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/golden-filler-deformation.py > /tmp/zweistein-sol-golden.json
    mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/zweistein-sol-golden.json research/certificates/golden-filler-deformed.json
