# Audit of seven-row extreme supports

18 December 2026. **Verdict valid.** The claim in
[unit-seven](../lemmas/unit-seven.md) is a periodic alternative of four or
eight faces for common-length strictly obtuse pentagon and heptagon pairs,
provided a limiting positive star inventory has rank seven and has an
extreme point supported by seven rows. This review covers the argument as
written, including the exclusion of sixteen-face records by shape closure.
It makes no assertion about smaller extreme supports or literature priority.

## Enumeration under attack

Boundary strips cost O(R) tiles by the diameter and area bounds. The two
corner and degree equations force asymptotically equal tile counts. I
checked possible omission of one species, partial contacts and vertices
of higher valence against the strict inequalities. None can occur. The
positive subsequential counts permit further refinements by any finite
neighborhood, since those refinements are bounded and finite in number.
A positive type can never lose all neighbors to zero-density defects
because a bounded neighborhood receives boundedly many requests. No
ergodic hypothesis enters. Summing rows with positive coefficients gives
the vector of ones. A label with one occurrence fixes that row's weight
to one, so even repeated corners in such a row are impossible. The
remaining rows have at least two incidences per occupied label. The
enumerator allows all (r,k) with k=3r−9, k positive, 2k≤3r. Full
independence is necessary for an extreme support, as any dependence can
be added and subtracted at small scale. The full rank-seven assumption
is essential for using its span to bound all positive stars.

I tested a possible loss of repeated columns or row isomorphisms by
counting labelled systems independently of the producer's stabilizers.
For each transposed list with distinct rows, take the orbit of the sorted
column multiset under all r! row permutations. Each element yields
k! divided by the product of the column multiplicity factorials different
column orderings. Divide the resulting count by r! to forget row order.
The sets counted at different orbits are disjoint. The sum equals the
[direct inclusion-exclusion count](../searches/unit_star_cost.py) before
testing independence and positivity. In that count the b distinguished
labels used exactly once are placed in h different rows by grouping the
least one with up to two others, filling vacancies from unrestricted
labels, then choosing the other rows from unrestricted triples. Alternating
over the set of labels used at most once leaves exactly the desired
systems. The audit recalculates the positive forms by augmented matrix
rank and exact solution, checks the group indices, and explicitly checks
that no two selected residual placements give the same row set. The
[previous placement check](rank-regular-independent.md) tested all four
sets of placements of residual labels and isolated triples by expanding
the dihedral action. The two reindexings are independently allowed since
reflections are available for both shapes.

| Labels | Raw labelled systems | Positive labelled | Placed | Unsigned | Oriented | Saved | Impossible |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | 171 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 174,168 | 13,740 | 1,786,200 | 1,056 | 978 | 0 | 978 |
| 9 | 1,010,520 | 963,900 | 10,602,900 | 4,603 | 1,378 | 954 | 424 |

I bypassed the angle prefilter entirely and tested all placed systems
using the right kernel directly. The oriented check uses the separate
[oriented token routine](obtuse_four_oriented.py). For three cyclic
sectors the two encountered native corners across the ray are the
successor of one and predecessor of the other in the respective oriented
words. Reversing the entire configuration supplies both cyclic orders,
including repeated labels. Pruning refers to the same two sides with
their starting endpoint interchanged. Every saved system survived, with
exact multiplicities. For each extra survivor the nonnegative polytope
of normalized angle excesses satisfying the seven rows and pentagon
equation was empty or had at least one coordinate identically zero at
all vertices. This test is conclusive since each coordinate occurs and
hence is bounded. An initial audit using only echelon rows was too weak
to reject some extras. The full polytope removes this omission in the
audit. There was no defect in the original exclusions.

## Endpoint survivors and geometry

I inspected and reran the producer and terminal checker. For a side p
with mates j,k,l on its previous, current and next sides, the adjacent
face crosses in reverse, meeting the successor of l first and the
predecessor of j last. Applying this reciprocal operation twice recovers
the same record. The pentagon crown test reads the host, the previous
mate and the successor of the current mate, which are exactly the three
native corners at the chosen endpoint. All 28 crown exclusions lose a
required pentagon star. Zero-frequency remote defects cannot rescue
one by the same bounded-neighborhood argument. The checker tests side
involution and connectivity, then verifies each cycle of the
predecessor-and-mate permutation has length exactly three. These are
precisely the vertex links. The four- and eight-face certificates cover
816 and 94 placements respectively. Any star in the span annihilates
the angle deviations, so all these links have angle 360 degrees for
the actual shapes. Gluing gives a complete flat oriented surface. Its
simply connected complete cover develops onto the plane by lifting
geodesics. Its free orientation-preserving deck group consists of
translations, cocompact by the finite gluing.

The other sixteen placements have four systems up to reindexing. I
checked the rational polynomial estimates against the proof. In
particular, the sine polynomial through degree 23 also has the correct
degree-24 Taylor remainder because the order-24 coefficient vanishes.
The Machin terms end at degree 19 with a negative term, giving lower
bounds. The next term gives an upper bound and the subtracted arctangent
uses reversed endpoints. Removing the mean of prefix sums rotates all
side directions equally, preserving zero sum. In either component the
first-order exponential remainder has modulus at most half the squared
increment. Approximating the central sine and cosine adds at most the
listed Taylor error times one plus the absolute increment. The total
error bound is convex, hence strict separation at every vertex by one
fixed signed component proves separation on the whole polytope. The
slab cuts include all old vertices on each side and intersections with
crossing edges. A new vertex cannot lie in the relative interior of a
face of dimension at least two because one cut leaves a nonzero tangent
direction there. Both children include the cut. Replay closed all 192
nodes with 98 exclusions and no use of a depth stop. No numerical
decision or failure of a quotient search is used.

## Reproduction and limits

Run in the locked Python and Sage environment with assertions enabled,
no seed, solver cutoff or timeout. All three commands completed.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/unit_seven_audit.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_seven.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_seven_shape.py

The mass check shares the candidate column generator and reuses the
inclusion-exclusion routine as its independent target. The terminal
shape exclusions rely on the inspected original Sage rational checker.
I found no remaining logical or enumeration defect within this scope.
