# Independent review of the five-distinct pentagon argument

19 December 2026. **Verdict — valid** for both
[the synthesis](../lemmas/pentagons-distinct-whole.md) and
[the complementary cycles](../lemmas/pentagon-complementary-whole.md).

## Claim and hypotheses

Each of two genuine convex pentagons has five distinct side lengths
internally. The existence of one whole-edge plane tiling implies
existence of a doubly periodic tiling under the unmarked rules.
Both hands are available. The conclusion can use a different
tiling and may omit a species.

I tried assigning unequal lengths to both sides of the same name,
reversing the second cycle, and varying the completion of a partial
matching of the two palettes. Distinctness within a species makes
the common lengths a partial bijection, so any completion labels
the sides injectively on each tile. All witness matches have equal
names. The proof only needs the converse for particular mixed
matches when building a new surface, as checked below.

A five-cycle has five nonedges. If any nonedge is common, its two
names select the nonconsecutive X sides, all other lengths are
distinct within each species, and all X and Y matches respect
the selection. This is precisely the case covered by the
[distinct bank theorem](../lemmas/pentagon-rail-distinct.md)
with [independent review](pentagon-rail-distinct.md). Otherwise
the second edge set equals the first nonedge set, the cycle of
steps two up to reversal. There is no third case.

## Counting and possible zero frequencies

I counted centroids, vertices and edge midpoints separately in a
square of side R. Any disagreement in their incidence counts is
confined to a fixed-width collar with O(R) tiles by bounded
diameter and positive area. With F tiles, the angles and corner
counts give V = 3F/2 + O(R) and sum of degrees 5F + O(R).
Every sector is a genuine corner. Each degree is at least three,
so the number of triples satisfies

    N₃ = 4V − sum of degrees + sum over d≥5 of (d−4) N_d
       ≥ F − O(R).

Even without the singleton reduction, each species supplies at least
N₃ corners. Indeed each triple has three distinct names, and a
single five-cycle has no triangle. Hence each limiting species
fraction is at least 1/5. This reasoning also applies in whole-edge
limits with the common nonedge. Where the source uses a monohedral
classification I take the [stated external theorem](../lemmas/pentagrid-pentagon-monohedral-filter.md)
as imported, without rerunning that search.

For complementary cycles every unordered pair is one corner of
exactly one species. A triple consists of two corners from the
same cycle sharing a side i and one corner from the other cycle.
The two corners at i are opposite native ends of side i. Their
identification with the interiors on opposite sides determines a
half-turn, including when those corners happen to have equal angles.
The two remaining rays are mixed.

## Independent check of the four faces

Two nonconsecutive centers of the same species can be renamed
1 and 4 by making their intervening label 0. For the other species
as principal one, first multiply by the inverse of 2 modulo five.
The two triples force mixed lengths 0,2,3. Their six distinct
corner pairs are 01,12,02 and 03,34,04. Their complement is
31,14,42,23, of total angle 2π by subtraction from 6π.

I tracked both face and outgoing side through successive links.
In the following table each two-digit entry is a face followed by
its outgoing side, and each row closes onto its first entry.

    00 23 14
    01 12 20
    02 30 11
    03 31 24 32
    04 10 33
    13 21 34 22

These are all twenty incidences once each. The transition at side k
first applies the given XOR mask, then takes a step +1 on faces
0,1 or −2 on faces 2,3. Each mask is nonzero and involutive,
and the only masks switching species are on 0,2,3. Connectivity
follows since 1 and 2 generate the face indices under XOR.
In particular splitting both names 1 and 4 between the two
species causes no length mismatch.

Reversing the boundary parametrizations gives an oriented
surface without boundary. The cycles give single circular links
of total angle 2π, including when faces repeat in a link. The
metric is locally Euclidean, and compactness gives completeness.
The simply connected complete flat cover is the Euclidean plane.
Its deck group acts freely and preserves orientation, hence acts
by translations. Discreteness and cocompactness give a rank-two
lattice. Lifting the face interiors yields disjoint tiles with
their closures covering the plane.

## Consecutive centers and sparse defects

With no two positive centers nonconsecutive in their own cycle,
each positive center set has size at most two. If nonempty, its
triangles consume one fixed native corner of that species per
triangle. Thus their respective limiting frequencies are bounded
above by r and s. The lower bound on triples and r+s=1 force
both equalities. This rules out an empty set despite the possible
presence of zero-density stars.

Suppose P has centers 0,1 of positive frequency. Count P sides of
name 0 individually, counting two P sides for a P-P match. At
least p₀ are on P-P matches, since each center 0 uses two endpoints
and each side supplies at most two. At least p₁ are on mixed
matches since corner 01 occurs only once per P side of name 0.
Equality p₀+p₁=r saturates both counts. On all but a vanishing
fraction of mixed sides of name 0 the endpoint pairs are therefore

    P01 with Q02, opposite P04 with Q03.

If the opposite vertex is trivalent it needs corner 34, belonging
to P. Neither endpoint can give a Q triangle. Every Q triangle
centered at 2 or 3 would require such a mixed side, and a sparse
exception supplies at most two vertex incidences. At name 1 the
corresponding pairs are P01 with Q14, opposite P12 with Q13.
The missing corner 23 again belongs to P, excluding Q centers 3
and 4. In Q order 0 and 1 are nonconsecutive, so only one positive
center remains. It consumes all Q sides there in Q-Q matches up
to vanishing density, impossible since the other P center needs
positive mixed mass there. Species exchange covers two Q centers.

If each species has one positive center, different names would
require mixed matches at one of the saturated center names because
the two possible nonzero cyclic distances are 1 and 2. Thus both
centers have the same name 0. The mixed sides at 1 and 4 use at
least r of each species and those at 2 and 3 use at least s.
Hence r=s. The specified endpoints exhaust the mixed sides, and
all other side identifications have zero limiting frequency.

I tested the possibility of infinitely many exceptional joins.
On the chosen subsequence their fixed-radius neighborhoods have
area o(R²), so arbitrarily large clean disks exist by taking each
radius in turn. After fixing one tile frame, finite branching
across whole sides and the packing bound give a diagonal limit.
Every bounded disk is reached in bounded graph distance by crossing
a perturbed segment avoiding vertices. The limit therefore covers
the plane with all the specified joins. A direct isometry matching
two indexed tiles of the same hand propagates in both directions
across every side by uniqueness. There are finitely many such
orbits. If the direct symmetry group contained no translation
except the identity then commutators would be trivial. All rotations
would fix the same point, contradicting the existence of an infinite
tile orbit by packing. The [period argument](../lemmas/unrestricted-one-to-two-periods.md)
then applies. In fact finite tile orbits already suffice. Conjugating
one translation by any symmetry moving its direction produces an
independent translation. If none moves its direction modulo π,
all direct symmetries are translations or half-turns. Collinear
translations would then leave each orbit in at most two parallel
lines of centroids, preventing coverage by bounded tiles.

## Alternative finite check for the common center

There is also a direct eight-face certificate for this case.
The positive triangles 401 and 203 alone force all four nonzero
names to have shared lengths. Their remaining corner pairs
12,24,43,31 sum to 2π. Take faces in pairs with the indicated
species and cyclic step, and use reversed boundary gluing by XOR
as above.

    faces     0,1    2,3    4,5    6,7
    species    P      Q      P      Q
    step      +1     −2     −1     +2
    masks by side 0 through 4      (1,2,6,7,3)

The links in face-side notation are

    00 11 34
    10 01 24
    20 33 42
    30 23 52
    40 54 61
    50 44 71
    60 72 13
    70 62 03
    02 64 53 21
    12 74 43 31
    04 32 51 73
    14 22 41 63

The rows include all forty incidences once, and the masks generate
all eight indices. Name 0 stays within each species. Each link has
one of the three required corner sums. The same flat-cover argument
therefore verifies this alternative without an inference from
density zero to exact absence in the original witness.

## Defects, repairs and limits

No mathematical defect found and no repair required. The extra
gluing is an independent cross-check. All link tables here were
derived directly from the indicated permutations. No numerical
search or particular new metric realization is involved. The
review leaves repeated lengths within a species and the absence
of a whole-edge witness outside the synthesis. Neither lemma
settles the unrestricted two-polygon problem.
