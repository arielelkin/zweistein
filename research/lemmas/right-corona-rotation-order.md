# Rotation-order obstruction for forced right-profile walks

18 December 2026. **Internal proof awaiting independent review.**

Use the indexed placements and universal directed implications of
[directed corona centers](directed-corona-centers.md). Take a closed
walk with product g from one state to itself, and assume some occurrence
of that state. If g has nonidentity orientation-preserving linear
part, then g is a rotation with center z. Every tile at the source
automatically prescribes the copies g^k of its model for all k≥0,
after conjugating by its indexed frame.

Positive rotation powers produce infinitely many distinct indexed
placements in a bounded disk if the linear part has infinite order.
A compact convex pentagon has finite isometry stabilizer, so the
geometric copies would also be infinite, contrary to local finiteness.
If the order is n, choose any closed disk of positive radius r
in the interior of the model, with center x. The n rotated images of
this disk have distinct centers and pairwise disjoint interiors.
Indeed, a repeated geometric tile with different indexing would
invalidate that inference if the tile had a nontrivial rotational
symmetry. In the two right profiles the angle labels have
multiplicities 2,1,2. The unique alpha vertex is preserved by every
polygon isometry. A nonidentity rotation preserving the pentagon
would fix that vertex and the centroid, which are distinct. Thus
these profiles have trivial orientation-preserving stabilizers.
Writing D=|x−z|, the minimum distance between disk centers is
2D sin(π/n). Every such forced walk therefore requires

    r ≤ D sin(π/n),    hence    n r < 4 D.

The bound uses π<4 and holds for n≥2. The order obstruction uses a
single occurrence, with no recurrence or bounded-gap assumption.

## Arithmetic use across metric strata

In the shared chart every native unit direction has angle kπ/2+mb
for integers k,m. Aligning indexed sides forms sums or differences of
these expressions. For an implication graph coming from such
motions, lift its state graph by a handedness sign. For an edge with
orthogonal part R(φ)J_h, where J_h is identity for h=+1 and reflection
across the horizontal axis for h=−1, lift it from sign ε to sign εh
and assign the signed exponent εm of its rotation parameter φ.
Along a lifted closed walk the orientation is direct, and the sum
of those exponents is the coefficient of b in the rotation angle.
If implication edges are available at every original indexed
occurrence, a reflected copy of an entire witness provides the
other starting handedness when needed. The same test applies to a
graph with handedness-specific implications for occurrences in its
stated lifted component.

In a strongly connected component, solve an integer potential
system with one variable per state. For an edge i→j of signed
exponent m require p_j−p_i=m. A solution exists exactly when every
closed directed walk has zero exponent. For the reverse implication,
choose a directed path from a fixed base to each state and use its
exponent as the potential. Append any return path to the base to show
that the path exponent is independent of the choice of path.
Thus an inconsistent potential system supplies a closed directed
walk with angle m b+kπ/2 and m≠0. Any occurrence of its base requires
b/π rational. For the tested rational chart point (cos b,sin b)=(3/5,4/5),
rational b/π would make 2 cos b a rational algebraic integer, by
summing a root of unity and its inverse. The value 6/5 is not an
integer. The walk therefore excludes its base there. Strong
connectivity propagates the same exclusion to the component.

A fixed forced cycle can give a finite exceptional list on a compact
metric region where the particular inscribed disk radius has a
positive lower bound, the cycle translation is bounded and its
rotation angle stays a positive distance from multiples of 2π.
Indeed z=(I−R)^{-1}t when g=(R,t), so the center distance is uniformly
bounded on such a region. The disk bound then bounds the order, making
the possible rotation angles finite modulo 2π. If m≠0 each angle
gives only finitely many admissible chart values. This conclusion
is conditional on a specific universal directed walk surviving
on the region. The one-ring packing transcript does not construct
such walks.
