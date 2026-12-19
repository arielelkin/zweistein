# One rank-five pentagon against a rank-four polygon of six or more sides

18 December 2026. **Internal proof for independent review.**
Assume genuine convex A,B with no singleton tiling, a pentagon A of
rational length rank five, an n-gon B of length rank four, n ≥ 6, and
joint length rank eight. Then the pair cannot tile, allowing both hands
and partial contacts.

## Winding only on A

Choose the generic joint kernel of the six moment constraints of the
[cyclic rank test](cyclic-moment-rank.md). Its dimension is two and
its restriction to A is injective. Indeed B has three independent slots
modulo A, and the moment rows on B detect the three-dimensional space
vanishing on A by weighting those slots heavily (three distinct circle
points are affinely independent). The same generic choice gives rank
three on B's four-dimensional assignment space, so B has restriction
rank one on the joint kernel. Every nonzero restriction has exactly
four changes after deletion, by the chord argument and variation.

Use the [augmented signs and retained walks](zero-perimeter-perturbation.md#reinserting-zeros).
Invisible B slots receive one common new direction z and both signs
via a tiny physical perturbation. For every generic pattern the full
lists have four changes. In a square of side R, all but O(R) interior
stars simultaneously attain the walk agreement bound. This uses the
interior star correspondence in [winding](winding-and-blocks.md),
which requires only the first sides on both banks at a ray and the
two consecutive sides on the bank of a T. No long-block bound enters.
By the three-independent-occurrences test in the augmented signs
argument each retained star spans at most a plane.

On A there are no invisible slots or consecutive negative multiples
by reinsertion. Its five evaluation rays wind twice in one sense as
in the signs and arcs proof. In particular **every consecutive pair
is independent**, since four short turns each strictly less than π
cannot reach 4π. Every retained star containing a native A corner thus
spans precisely the A plane, so no z occurs. At least one test gives
a tile agreement there. The turn formula forces a triple at a full
star and two native corners at a T, with one agreement for every test.
This also precludes any universal agreement and any repeated indexed
A corner. Nonempty agreement arcs concatenate in one sense by the
projective-circle argument in winding. Empty arcs merely identify
their projective endpoints. Consequently all native A copies in such
a star have the same hand. This assertion is local. No B coherence
or global A coherence is required.

## Counts without a run bound

Use A,B also for centroid counts. Both are Ω(R²) by singleton exclusion.
All estimates allow O(R) errors, including the fixed-width boundary
collar and the exceptional stars above. Let F,H count full stars and
T's, respectively. Then 2F+H=3A+(n−2)B by angles, and
3F+2H ≤ 5A+nB by corner counts, whence

    H ≤ A+(6−n)B.

Each whole AA match uses the same slot with endpoints exchanged at
retained stars, since A has distinct lengths and the hands agree.
Such a match cannot end at a T and no two can be adjacent, by the
[consecutive supplementary escape](coherent-pentagon-pair.md).
Thus each A has at most two AA matches, apart from O(R) exceptions.
The length spans intersect in a line, so at most one A slot can
match B. Write U_A,U_B for the counts of native sides outside whole
matches. Then U_A ≥ 2A.

Write L for the number of complete blocks with exactly one internal T
in the square. A complete block with h ≥ 1 internal T's contributes
h+2 unmatched sides, bounded by 2h plus one if h=1. Clipped blocks
cost at most h+2 sides each inside the square, with h now counting
interior T's there, and the number of clipped blocks is O(R) by
packing sides near the square boundary. Equivalently take a generic
square avoiding vertices on its boundary and count all sides
intersecting the square, differing from centroid counts by O(R).
Every one-T block uses B because A has independent lengths. Hence

    2A ≤ U_A ≤ 2H+L−U_B ≤ 2H ≤ 2A+2(6−n)B.

This rules out n ≥ 7. At n=6 all inequalities are equalities within
O(R). In particular there is one shared A slot s, and all but O(R)
A copies have it paired to B and exactly two other sides paired to A.
Moreover U_B=L up to O(R), so outside O(R) exceptions every unmatched
B side is the sole B side on a one-T block.

## Saturation contradiction at six

On a one-T block with a sole B side, its length equals a sum or
difference of two A lengths and therefore belongs to the line spanned
over the rationals by s. In the independent A basis this is possible
only for a sum s+s (a difference cancelling to zero is impossible).
Such occurrences are O(R) since s is already paired whole except on
O(R) copies. Thus L and U_B are O(R).

There remain H=A+O(R) T's. Except for O(R) of them, both consecutive
bank sides at a T belong to A, since every such side is unmatched
and an unmatched B side can touch at most two bank junctions by its
endpoints. Both native corners are therefore A at a retained two-corner
T. Their spoke cannot match whole, by the supplementary escape.
Each of these corners is consequently between two unmatched A slots.
In a typical A, after deleting the shared matched s, the other slots
are 1,2,3,4 in order. The two AA matches are nonadjacent. Their
complement among those four is adjacent only for matches 1 and 4,
leaving the single possible corner between 2 and 3. Thus both native
corners would have the same indexed A corner, impossible by retention.
Exceptional tiles and stars together affect only O(R) T's. This
contradicts quadratic A count.

The argument leaves two pentagons and cases with a lower-rank pentagon
and higher-rank partner untreated. No computation or priority claim.
