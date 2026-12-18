# Audit of rank seven with smaller extreme supports

18 December 2026. **Verdict valid.** The [claim](../lemmas/unit-planes.md)
is a four-, six- or eight-face lattice alternative for a strictly obtuse
equilateral pentagon and heptagon of common side length when some
limiting positive star inventory has rank at most seven. Its consequence
for rational angle dimension at least five follows. This review addresses
the extension beyond the previously reviewed [lower ranks](unit-star-rank-fresh-2026-12-18.md)
and [seven-row case](unit-seven-independent.md). No priority claim is
included.

## Completeness

The strict inequalities exclude partial contacts, since there is no
nonempty list of native angles summing to 180 degrees. A complete
vertex has valence three. With bounded positive areas and diameters,
discarding a fixed-width window boundary loses O(R) tiles. The two
counts in the proof then imply both species are present at equal
asymptotic density relative to each other. Arbitrary native labelings of
symmetric copies cause no difficulty since each tile supplies one of
each native corner. All counts in any finite refinement are bounded
after normalization. A further subsequence can track the arrangement
of every star and its immediately adjacent faces. A positive occurrence
has some positive supporting arrangement across each side by bounded
degree. Induction therefore preserves all such arrangements and crowns
at each pruning step.

For the frequency polytope, dependence on a positive support permits
a small perturbation of both signs. The converse follows by uniqueness
on independent supports and nonnegativity on the zero slots. Finite
convex decomposition of the positive point implies the union of
extreme supports is exactly the original inventory. This matters when
each partition added separately gives rank at most five. One can pick
three independent extra row images from the union. They arise from
three distinct partitions since each partition contributes at most
one dimension. For a pair of partitions the rank also equals eight
minus the number of connected components of their bipartite incidence
graph. Each dependency assigns one constant on the left of each
component and its negative on the right, with one edge for each native
label. This gives the stated ranks even with shared triples.

I checked the repeated corner cases in the size formulas. A residual
block with two independent rows on three labels each used twice has
row counts summing to three and bounded by two. The all-ones case
duplicates a row. The others have counts 2,1,0 on the first row and
the complement on the second. With six rows in total, the residual
block has three or six labels, and the [independent mass test](unit_seven_audit.py)
gives 57 and 645 raw labelled systems, of which 18 and 600 respectively
are positive independent, five forms each. The two residual stabilizers
and the permutations of isolated triples and of their labels preserve
the collection of subsequent spaces. Changing the native starting point
or reversing either traversal preserves existence of tilings. Thus the
placement reductions do not assume any ordering of the actual angles.

The all-ones vector is in the required span. Projection along it gives
a strictly positive dependence on the nonzero images of the true
inventory. A line must therefore have both directions. In a plane
every nonzero vector, even one absent from the tiling, gives a linear
determinant functional with nonzero values on the spanning images.
Those values require both signs. Two independent projected vectors
admit an injective two-coordinate projection of their span. A primitive
exterior product up to sign identifies that span, as wedging with
another vector tests membership. Clearing denominators and dividing
by positive gcd preserves ray signs.

## Computation

I reran the producer and terminal verifier and inspected their logic.
The [audit script](unit_planes_audit.py) separately groups projected
planes by primitive echelon pairs and confirms all 18,453 groups and
the 1,218 accepted full sets. It checks both-ray lines of every six-row
form and the partition ranks above. It retests all placements with the
oriented token checker, independently of the producer's signed ray
routine. It reprojects the surviving directions and compares the full
saved dictionaries including required sets. It shares the producer's
system and placement iterators. The first audit version underestimated
the number of rank-six unions by assuming that seven distinct rows
always give rank seven. The audit now computes each partition union
rank directly. The original enumeration used elimination throughout.

| Largest support | Unsigned | Signed after P test | Projected | Allowed sets |
|---|---:|---:|---:|---:|
| 4 | 82,998 | 14,593 | 7,789 | 815 |
| 5 | 4,755 | 599 | 151 | 63 |
| 6 | 4,237 | 384 | 235 | 56 |

In the terminal verifier a strictly positive excess solution must have
some positive vertex coordinate for each index because the polytope
is bounded. A crown reads the host, previous mate, and successor of
the current mate at its initial corner. Reversing the shared side
interchanges the flanks, giving next of the succeeding mate and
previous of the preceding mate. Hence peeling preserves the positive
inventory. Rank below seven contradicts its hypothesis. The 828 sets
lose 66 at the angle check and 91 at crown rank. The gluing reader
tests every side for paired involution and the predecessor-mate cycles
for period three with no fixed point. Connectivity, triangular links
of total angle 360 degrees, and reversal across equal sides give
compact oriented flat surfaces. Their complete simply connected covers
are planes. The free cocompact orientation-preserving deck actions
are translation lattices.

The eleven geometric exclusions use the previously audited rational
Taylor test. I checked the use of turns, both signs of each coordinate
and the convex error bound, including the zero degree-24 sine term,
the mean phase rotation and the intersections with crossing edges
on each cut. The replay covered 2,615 nodes and 1,313 excluded leaves.
In the exception subtracting 28b from 0ab and 389 from 49a gives the
same signed difference d as stated. Twice the heading of side 3 is
t₁+2t₂+2t₃=2π−2d. The transverse sum of sides 2 and 4 is
−2 cos((t₀+t₁+t₂)/2) sin(d/2). Its sign agrees with sin d for d nonzero.
Thus d vanishes and adding 08b is valid. The extra four-face record
passes the augmented row-rank test. All uses of bounded quotient
searches are for positive witnesses.

Finally the angle span contains 1 in degree units by the polygon sum,
as does the deviation span by its nonzero sum on P. They coincide.
Every realized row annihilates the deviations, giving the dimension
bound claimed. I found no unresolved defect within these hypotheses.
Rank eight and higher are outside this review.

All commands completed in the locked Python and Sage environment,
assertions enabled, deterministic, no seed or wall-time limit.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 4
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 5
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes.py 6
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_planes_verify.py --regenerate
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/unit_planes_audit.py
