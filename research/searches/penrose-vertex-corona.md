# A three-length Penrose expansion has angle rank at most two

18 December 2026. Finite exact computation, independent review pending.
Take the [430-face isolation setting](penrose-vertex-isolation.md), one
pentagon per species, whole sides, one gain per face. Assume exactly
three side lengths and no adjacent supplementary angles on either tile.
By the [palette result](penrose-vertex-palette.md), conditional on its
solver answers, the thick and thin words in some native orders are
AAABC and AABAC in either assignment. The new computation uses only
this conclusion, the board and isolation including the all-thick split.
It needs no solver answers of its own.

**Claim.** The rational span of all angles and π has dimension at most
two. This concerns the indicated mechanism only. No existence follows.

## Proof

Use [the deterministic checker](penrose_vertex_corona.py). Label lengths
0,1,2. Corner j is between sides j−1 and j. At a shared side, either
traversal is allowed, so edge lists both orders of the two corners and
the lengths leaving those endpoints. The bridge routine lists possible
intermediate sectors around a vertex between specified lengths by
taking either order of the sides at each thick corner.

In a split all-thick five-link two thick faces share the new side.
At one end there is one more thick sector and at the other two. Call
the two resulting lists of thick indices c,d of sizes three and four.
The routine split enumerates the shared length and both incident
faces with their endpoints ordered from the trivalent vertex to the
four-valent one. The other corners are exactly the two bridges.
For an isolated thin face all five incident edges have thick neighbors.
Select a thick edge independently along each thin side in the direction
of the thin traversal. Consecutive choices determine the two adjacent
thick corners at a thin corner. The valences in isolation allow zero
or one further thick sector there, and at most two such extra sectors,
at distance two if both occur. This gives isolated, including all
possibilities without identifying a distinguished starting position.

The five thick angles T and straight angle h satisfy the thick sum
and both split equations. If these three rows are dependent, the code
checks that d repeats an adjacent pair twice, an excluded supplementary
pair. Otherwise the span has rank at most three by isolation. Suppose
it has rank three. These are then **all** relations on the six numbers,
up to rational linear combination. Replace these numbers by any vector
in the rational kernel of the three rows. This preserves every rational
equality, including after substitution of thin angles S by twice h
less the corresponding thick corner sums from isolation. The code
uses one integer combination of denominator-cleared kernel basis
vectors with coefficients 1, 10000 and 10000². This needs no injectivity
for equalities. There is a subtlety in testing the excluded equalities
(angle zero, straight or consecutive supplementary). For those tests
the combination must detect nonzero vectors. Each denominator-cleared
basis vector has entries of absolute value at most 5³ by Cramer's rule
on three pivot columns and the norm bound five on each equation row
(including h). Each compared form has coefficient one-norm at most
eleven after substitution. Thus all three coefficients in base 10000
are strictly smaller in magnitude than 10000. Reduction modulo 10000
and division twice proves that equality requires all three to vanish.
This would imply the same excluded equality for the actual angles.

Retain the thin sum and require the existence of trivalent vertices
with two thin and one thick face, two thick and one thin face, and
all thick faces. The first two occur at original trivalent links and
the last in the split. At each region, vertices traverses its faces in
positive link order. A state (species,j,d) enters a sector via its
native side j−1 for d=1 and side j otherwise, leaving by the other
one. It checks all seam lengths around the cycle and the projected sum.

For each tile start with forty possibilities indexed by the source
gain position, first native corner there and sign of native traversal
along the positive tile boundary. At source offset k from the gain,
the first corner's native offset is respectively 0,2,3,4 for k=0,1,2,3,
with the additional offset 1 also at the gain. The masks function
tabulates exactly this test. Use only complete links of sizes 3 to 5.
For each dissection from the isolation computation, join the region
tables on common faces. The sector traversal above encounters the
outgoing side before the incoming side because positive link order
passes to the neighbor across the incoming side. Hence the tile
traversal sign is −d. For the second corner at a gain (region bit
r=1), recover the first by adding d to j. For the first (r=0) use j
itself. Matching these recovered indices and signs suffices for the
join. All true placements therefore survive each table. Delete a
tile possibility only when no row remains supporting it with current
neighbor domains. Requeue affected links. Finding an empty domain
in this relaxation refutes the proposed projection.

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_corona.py
~~~

Pinned arisearch, assertions enabled, no seed or time limit. Thick
AAABC gives 91 split pairs and 428 isolation rows, thick AABAC gives
86 and 712 respectively. After projection, deduplication and trivalent
checks there are 126 and 562 cases respectively. All exhaust a domain.
Earlier small projection cover and angle-only tests, including a
restricted thin normalization inapplicable to some images, were
discarded reconnaissance and enter no claim. The check leaves smaller
ranks and smaller length alphabets open.
