# A periodic alternative for a common side length

18 December 2026. **Internal proof with finite computation. [Independent
review passed](../reviews/unit-census-independent.md).** No literature priority asserted.

## Claim

Let P be a convex pentagon and Q a convex heptagon. Suppose all twelve
sides have the same length and every interior angle is strictly between
90° and 180°. If the two shapes tile the plane, they admit a tiling with
two independent translations. This includes reflections, arbitrary
contacts and permission to omit a species. The conclusion concerns an
alternative tiling. It does not claim that every tiling has a period.

This finishes one subclass of the [two tile problem](../../research-problem.md).
No actual metric or new plane tiling is inferred from formal contact data.
The argument has no implication here for pairs having two or more side
lengths or other face sizes.

## Choosing the right rank

Use the [boundary count and positive inventory](unit-planes.md) with
native corner numbering assigned on every tile. The strict bounds
exclude a corner on a side interior and force three corners per vertex.
Thus all contacts along intervals are whole sides. Species counts have
the same leading term in large squares. Pass to a common subsequence
of limits for vertex frequencies divided by the pentagon count. The
positive triples S, written as rows of native multiplicities, satisfy

    Σ x_s s = (1,...,1),     x_s > 0,     s δ = 0,

where δᵢ = (angleᵢ − 120°)/60°. Any further refinement by signed
vertices or fixed-radius neighborhoods preserves this positive support
after summing. Every positive refined pattern has positive support
across a prescribed neighboring edge. Each supporting occurrence serves
only boundedly many requests. Boundary losses are negligible. These
facts apply even in the presence of zero-frequency defects.

The [regular result](regular-multiple.md) handles a regular P. If
rank(S) is at most seven apply the [low-rank theorem](unit-planes.md).
If **any** algebraically balanced set has rank at least ten, apply the
[rank-ten theorem](unit-projection-multiple.md) and its
[review](../reviews/unit-projection-multiple-independent.md).
Algebraic balance means a positive combination giving the native ones
vector with every row annihilating the actual deviations. In the rest
we may therefore suppose rank(S) ≥ 8 and no such rank-ten set exists.

Merge equal deviations across both polygons into k labels with
positive multiplicities n summing to twelve. Let B be the image
of S, combining duplicate rows, and let d = k − rank(B). Its rows
have positive weighted sum n. The system obtained by expanding all
rows of B in all native ways has rank 12−d and is algebraically
balanced. Indeed split each occurrence uniformly among the slots of
its label, independently even for repetitions. The row differences
obtained by changing just one slot span all within-label differences,
since every label occurs. Projection onto labels has precisely those
differences as kernel. This expansion contains S, hence **d = 3 or 4**.
The number d is a nullity, with no assumption that the actual angles
have rational dimension d. A basis of B covers all k labels since n is
in its span. Thus k ≤ 3(k−d) and 5 ≤ k ≤ 12.

## Incidence enumeration before placing labels

The [generator](../searches/unit_census.py) ranges over a basis of B.
Two different triples cannot share two occurrences, since two angle
values determine the third. Consequently two supports as ordinary sets
share at most one label. They cannot coincide either, including the
case of two different doubles on the same pair. Enumerate bipartite
incidence graphs with k labels and k−d basis rows using the locked
Nauty generator `genbg` with these arguments (K is k−1).

    genbg -q -Z1 -z -d1:1 -DK:3 -a k (k-d)

This uses the standard generation up to permutations within both
parts. The first-part degree bound is redundant. Each second-part
neighborhood has size one to three, the neighborhoods are distinct,
their pairwise intersections have size at most one, and no label
is isolated. The Greechie output lists these neighborhoods in
one-based hexadecimal through C. For (12,3) use all 24 residues
of the generator's res/mod partition. Skip an impossible part-size
pair if 3(k−d)<k.

A singleton stands for three equal labels so at most one occurs.
For each size-two neighborhood try both choices of the doubled
label. A label can occur with multiplicity at least two in at most
one row, since two copies determine the third label. For (12,3) only,
choose a basis extending an independent positive support for n, which
is now all ones. Such a support exists by taking an extreme point of
the bounded nonnegative frequency polytope, and any dependence on its
positive rows would give a two-sided perturbation. Thus the basis
admits nonnegative coefficients giving ones. A label used in just
one row of neighborhood size three, with no other incident row,
forces that row to have coefficient one. Remove all three labels and
every incident row, the others removed having coefficient zero.
Iterate, rejecting any uncovered label. This test precedes choosing
the doubles. It never requires positivity on an added basis row.

By integer elimination require independence, compute a kernel basis
as columns and let uᵢ be its rows. They must be distinct since the
actual deviations are in the kernel. Enumerate n by taking one of
each label, choosing a multiset of all but the last extra slot if
any, and retrieving the last by Σ nᵢuᵢ = 0. With no extras check
the sum directly. Let E consist of **all** triples with uᵢ+uⱼ+uₕ = 0.
These are exactly the triples in the basis span. All are geometrically
legal in angle sum, and they contain B.

The routine `support_low(n,E,d)` is a necessary test for a nonnegative
combination equal to n on rows of rank at least k−d. Row-reduce the
equations for the weights, rejecting inconsistency or inadequate rank.
An equation with coefficients all of one weak sign either forbids a
right side of the opposite strict sign or, at zero right side, forces
the weights with nonzero coefficients to vanish. Delete forced zeros
and repeat. A true positive support of sufficient rank survives.
Keep the full E for later use. Deduplicate (n,E) by refining colors
initially given by n using incident multisets of neighboring colors,
then trying every permutation within final colors. The multiplicities
travel with the labels. Equal output keys require an actual permutation,
which suffices even without optimal deduplication.

## Pentagon order and clipping

Use yᵢ = (angleᵢ − 90°)/30°. Every triple in E has sum three, and
the polygon sums must be three and nine. Initially impose just the
triple equalities and y ≥ 0. This polytope is bounded since every
label occurs. It has dimension d since all ones is strictly positive.
The [clipping code](../searches/unit_census_places.py) enumerates its
vertices by adjoining d zero coordinates, retaining unique nonnegative
solutions. Homogeneous integer coordinates use the last entry as a
positive denominator. Try every five-slot submultiset for P. By the
[equilateral ordering argument](obtuse-three-completion.md#ordering-an-equilateral-pentagon)
P has either five distinct labels or three with counts 2,2,1. Cut by
the P sum. The Q sum then follows from n. Both strict sides of this
cut must occur because a positive solution is relatively interior
and the all-ones point gives sum five.

Insert the distinct P labels in every strict increasing order,
clipping by the comparisons to the neighbors at each insertion. For
the sorted five labels a,b,c,f,g with repetitions, the native cycle
can be taken as a,f,c,b,g. Necessarily a=b iff c=f, and b=c iff f=g.
If a differs from b require y_f−y_c > y_b−y_a. If g differs from f
require y_c−y_b > y_g−y_f. These are precisely the cited gap tests.
Reversals are permitted independently on the two species.

For each strict cut require some point on the desired strict side
and then retain its closure. On an h-dimensional polytope keep old
vertices on the desired side including equality, and intersections
between opposite-sign pairs sharing at least h−1 active inequalities.
For an equality cut keep only the old vertices in the hyperplane
and the same intersections. A new vertex must lie on an old edge,
since a face of dimension two or more cannot be reduced to a point
by a single transverse hyperplane through its relative interior.
An edge has at least h−1 common active inequalities. Extra intersections
are inside the polytope and harmless. Masks record tight inequalities.
At a strict crossing the new point inherits exactly the common
tight inequalities, plus the cutting plane if it is an inequality.
The equality for P is implicit in the new dimension. Consecutive
strict cuts preserve full relative dimension whenever the required
strict solution exists. No rounding occurs in these tests.

## Signed endpoint support

The [parallel order test](../searches/unit_census_endpoint.py) uses a
4,320-bit integer, one bit for each pair of unoriented cycles on
the five and seven indexed slots. Fix slot zero first on each face
and take its smaller neighbor second. Use one representative for
identical label cycles up to dihedral actions. The native numberings
can always be reassigned to agree with the chosen cycles. Select
only bits passing the P tests.

For each expanded triple with native slots in sorted cyclic order
choose independently which step at each slot goes toward the next
sector. Reflection of the entire picture accounts for the opposite
cyclic order. Encode the two steps at i by 2i and 2i+1, so if the
chosen tokens are a,b,c the three rays are the unordered pairs

    (a,b xor 1), (b,c xor 1), (c,a xor 1).

At a remote endpoint both slots advance by their chosen steps along
the ray and both signs reverse. The precomputed step masks record
exactly which bits give each successor. Initially require the remote
pair to occur in an allowed triple ignoring signs. For every ray
collect the union of bits supported by a signed arrangement having
all three required remote rays. Update the remote requirements using
these unions with the two signs reversed. Iterate until stable or
empty. Removing an option with no remaining bits is permanent. At
each step require every native slot covered, and the surviving merged
triples to contain some subset passing `support_low` at rank k−d.
These subsets are precomputed in increasing size, skipping supersets
of previously passing subsets. The true B or a passing subset of it
will be present by positive frequency. These tests are necessary
even though a surviving bit need not have globally consistent choices.

## Quotients and crowns

The [terminal code](../searches/unit_census_terminal.py) expands E on
the native slots of each surviving word. It first tries 254 existing
quotient records from [low ranks](../certificates/unit-star-rank.json),
[seven rows](../certificates/unit-seven.json) and
[rank-seven planes](../certificates/unit-planes-records.json), with all
140 dihedral relabelings. A trie checks containment of a record's
stars in the expanded E. If found, this suffices for periodicity.
Otherwise deduplicate by native permutations from the same two
dihedral groups, minimizing degree words first. The expanded set
recovers the label partition itself, since equality of two coordinates
throughout its kernel means equality of the corresponding uᵢ. Thus
equivalent sets have the same merged rank tests.

Use the [oriented checker](../reviews/obtuse_four_oriented.py) with
the [audited conventions](unit-planes.md#terminal-verification).
Enumerate signed corner arrangements and cyclic side mates around
each tile, requiring allowed triples at every vertex. In a crown with
side p and its preceding, central and following mates j,k,l the facing
crown must show (k,next(l),p,prev(j)). This reverses traversal across
the edge and uses the other incident sides of the two neighboring
tiles. Delete unsupported crowns to stability. Every positive triple
must remain by refinement to positive neighborhoods. On remaining
stars apply the necessary weight test both natively with target ones
and rank at least eight, and after merging with target n and rank
at least k−d.

For every quotient used, the oriented checker verifies a connected
collection of faces, signs, a fixed-point-free involution on sides
with reverse boundary matching, and length-three vertex links. The
signs give P faces first then Q faces in equal numbers. The base64
bytes after the dot give mates in concatenated side order. The
all-zero length word means all sides are equal. Every link has
angle sum 360° by inclusion in expanded E. The resulting connected
closed orientable flat surface has complete simply connected flat
cover isometric to the Euclidean plane. Its deck motions preserve
orientation and act freely, hence are translations. Compactness
makes the group a lattice. This argument requires an actual shape
realization only on the branch under consideration.

## Metric test and last records

The [shape test](../searches/unit_census_shape.py) restarts from the
expanded native equalities, of rank 12−d. Use the same nonnegative
polytope and P sum cut, without needing any earlier order restrictions.
A region where a coordinate vanishes throughout cannot contain
the required strict shapes. For either polygon take heading zero for
its first side, then accumulate (3−yᵢ)/2 in 60° units on entering
each subsequent side. Subtract the mean heading. This common rotation
does not affect closure. Denote the resulting affine functions by hᵢ.

For vertices v of a region and an arbitrary point z = Σ λᵥ v with
convex weights, let F be either coordinate of the unit direction
sum. Taylor expansion about z gives

    |Σ λᵥ F(v) − F(z)| ≤ (π²/18) Σ λᵥ Σᵢ (hᵢ(v) − hᵢ(z))²
                       ≤ (11/20) Σ λᵥ Σᵢ (hᵢ(v) − mᵢ)²

for any mᵢ. The linear part cancels, and the weighted mean minimizes
the weighted squared deviation. Thus if one signed coordinate at
every vertex exceeds its corresponding right-hand error term without
weights, the same coordinate at every z is strictly positive.

Take S = 10¹⁴ and round each Shᵢ down. Use the midpoint of each
rounded range rounded down as Smᵢ, adding one unit to absolute
distances before squaring. The [audited trigonometric routine](../reviews/unit-projection-independent.md)
has coordinate error below 100/S including heading rounding. Seven
sides use less than 1,000/S. In scaled units the code takes the floor
of the quadratic bound plus 1,001. It checks common strict sign before
using absolute values. Otherwise bisect at the rounded midpoint of
the widest native coordinate range, retaining both closed children.
The selected cut strictly crosses the region by assertion. A small
width guard or depth 20 leaves the whole system undecided.

Of 1,430 systems, 1,423 fail closure. The seven others all have
[additional formal records](../certificates/unit-census-extra.json),
three with eight faces and four with sixteen. The
[verifier](../searches/unit_census_verify.py) checks their stars
directly, as well as the ranks, distinct label counts and all implied
triples for the compressed systems and terminal native systems by
Sage rational linear algebra. The quotient finder is needed only for
positive witnesses. No bounded failure is used. Combining the branches
proves the claim subject to the stated computation.

## Enumeration ledger

Columns count incidence graphs before double assignments, retained
compressed systems, cyclic placements after P order, signed survivors
and distinct systems requiring the shape test.

| k | d | Graphs | Systems | Orders | Signed | Terminal |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 3 | 2 | 5 | 3228 | 1722 | 0 |
| 5 | 4 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3 | 10 | 32 | 26126 | 7677 | 5 |
| 6 | 4 | 1 | 2 | 6264 | 1584 | 0 |
| 7 | 3 | 51 | 69 | 162215 | 35115 | 15 |
| 7 | 4 | 6 | 15 | 87888 | 16525 | 0 |
| 8 | 3 | 308 | 30 | 202606 | 1332 | 27 |
| 8 | 4 | 34 | 48 | 813898 | 137026 | 7 |
| 9 | 3 | 2279 | 202 | 3558810 | 7881 | 301 |
| 9 | 4 | 224 | 5 | 280980 | 1140 | 0 |
| 10 | 3 | 20600 | 397 | 17937900 | 4922 | 332 |
| 10 | 4 | 1723 | 50 | 7348260 | 11846 | 58 |
| 11 | 3 | 229717 | 533 | 68247000 | 2158 | 548 |
| 11 | 4 | 16122 | 75 | 23420700 | 5364 | 51 |
| 12 | 3 | 3113186 | 341 | 91477440 | 111 | 0 |
| 12 | 4 | 183497 | 57 | 43374960 | 756 | 86 |
| Total | | 3567760 | 1861 | 256948275 | 235159 | 1430 |

## Replay and status

Use the locked Linux x86-64 Conda environment with assertions enabled.
The first two producers split the graph domain, using one and three
processes respectively. The next two use four processes each. No
seed, solver cutoff or wall-clock cutoff is used. The complete finite
runs used `--write` on producers and `--generate` on the verifier for
the extra records. The following commands compare against retained
evidence. The independent graph generator is a trusted dependency.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_run.py 12
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_full.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_contact.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_terminal.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_shape.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_census_verify.py

In `research/certificates/`, suffixes k-d on `unit-census-` give
counts and sorted pairs (n,E). The corresponding `unit-contact-`
files contain zlib-compressed JSON with counts and one concatenated
hexadecimal string per system, twelve characters per placement,
P first. The `unit-terminal-` JSON files give counters and the sorted
native star systems, each triple written in hexadecimal. The
[shape summary](../certificates/unit-census-shape.json) lists unresolved
systems at depth 20. The extra quotient dictionary uses these strings
as keys.

An early exploratory invocation asked the generator for an impossible
five-label one-row cover and was corrected to skip 3(k−d)<k. Preliminary
placement counts and a deeper diagnostic on the seven survivors are
discarded. Neither is used in the proof. No novelty or minimum cell
claim follows.
