# Working notes on two pooled lengths

No theorem is claimed. These are necessary tests in a proposed proof.

Start with the [honeycomb reduction, frequencies and flat gluings](hexall.md).
Throughout, aᵢ = βᵢ − π/3, where βᵢ is the exterior turn at the
start of side i. In a hypothetical counterexample there is a mixed
trivalent whole-edge field, with both species and mixed vertices
of positive lower density. Its signed links survive the same initial
pruning. The native corner totals in the limiting link counts are
one on the first member and m > 0 on the second, counting repeated
indices repeatedly. A link can occur only if its three deviations
sum to zero. A valid closed gluing all of whose links have zero sum
already proves the conclusion.

## Constraints on the individual hexagons

Use the following necessary conditions in the absence of a periodic
alternative, on all cyclic shifts where applicable.

1. When sides 0 and 3 agree, corners 1,2,3 do not have zero sum.
   When sides 1 and 3 agree and sides 2 and 5 agree, corners 0,1,3
   do not have zero sum. Use the latter test also in reversed indexing.
   Both are proved by the [small gluings](hexall-rest.md).
2. On lengths X,Y,Y,X,Z,Z use the [three-pair inequalities](hexall-rest.md#an-inequality-for-three-equal-pairs).
3. When all three opposite pairs agree in length within each pair,
   the differences βᵢ − βᵢ₊₃ alternate strictly in sign. To see this,
   use the [opposite side calculation](hexall-equilateral.md#opposite-side-sums).
   Its three coefficients acquire their respective positive side
   lengths as multipliers. The dependence among the three directions
   is unchanged. If all coefficients vanish then opposite vectors
   cancel pairwise, giving a central hexagon which tiles periodically.
   Otherwise the δᵢ still alternate strictly, including across the
   wrap. The difference formula there gives the asserted signs.
4. Where the second face is equilateral, use the [equilateral order
   and spread bounds](hexall-equilateral.md) with simultaneous ties
   allowed. Remove its pure links on three distinct indices, as
   justified there.

Use binary side names 0,1. Choose a lexicographically largest
deviation vector among relabelings by independent dihedral actions,
exchange of faces and simultaneous permutation of the two names
which preserve the written length pair. In case 4 restrict to
actions fixing the entire second indexing. In the linear system it
suffices to require weak maximality at the first moved coordinate
for each allowed permutation. For a corner map k ↦ i+hk with
h = ±1 within the new block, side k corresponds to the old side
starting at i+hk if h = 1, and i+hk−1 otherwise. No ordering of the
two numerical lengths is assumed.

## A closed walk around every incident face

For each signed link t use a Boolean meaning it occurs. As elsewhere
the sign convention is rotation of a link, or reversal with simultaneous
sign flip. An occurrence always implies the angular equality. An
unsigned triple with positive weight must have some occurring signed
link over it. Weights on unsigned triples are obtained by summing
signed counts over them. Require the corner totals and positive mixed
total stated above.

Support of a signed link now imposes a stronger constraint. At each
of its three corners, treat the corresponding face as host. By
reversal and sign flip if needed take that corner positive, and
rotate to put it first. Write this version of the link as

    ((c,+), (j,g), (i,h)).

Insert an arc in layer c from state (i,h) to state (j−g,g), labeled
by t. Subtraction is within the native block of six. Every such arc
of every occurring link must belong to a closed six-step walk
using occurring links, advancing one host corner at each step.
The assertion holds even if some of the original letters agree.

Indeed, position the host positively at the origin with native zero
in its block at slot zero. At its corner in slot d, the neighbors in
directions d and d+1 supply the third and second letters respectively.
The third is read at neighbor slot d+2, and the second at d+4. On
passing to the next host corner, the second neighbor becomes the
third, now read at d+3, hence at index j−g. The six actual neighbors
realize the walk. Choosing the host in this argument does not impose
a global choice of handedness on any species.

To verify this necessary condition, pick one layer in each block
as root and run forward and backward reachability from each state
at that layer. A reachability bit may be true only if there is a
predecessor bit with an occurring arc between them, using reversed
arcs in the backward search. The initial bit is true only at the
chosen state. For an arc d steps beyond the root, require that when
its link occurs, some common root state reaches its tail in d steps
and its head in 5−d backward steps. A genuine field satisfies all
constraints by taking all actual reachable states. Reachability
uses only Boolean operations and six layers.

## Ruling out a single direction in deviation space

A few obstructions use the following univariate test. For a
nonequilateral member with binary word w and integer vector v of
sum zero, test whether its deviations can be τv with τ > 0.
If v is zero, the six unit directions are the sixth roots of unity
up to a common factor. Their sum vanishes. If the subcollection at
sides named 1 has nonzero sum, closure is impossible for unequal
lengths.

Otherwise let hᵢ = Σⱼ₌₀ⁱ vⱼ, D = max hᵢ − min hᵢ, and write

    Uᵢ = exp(i (iπ/3 + hᵢτ))

with the first i in the exponential denoting the imaginary unit.
These are the unit directions up to rotation. Closure requires
the sum of the U vectors on sides named 0 to be collinear with the
sum on sides named 1. In particular

    Σ sin((j−i)π/3 + (hⱼ−hᵢ)τ) = 0,

where the sum is over wᵢ = 0, wⱼ = 1. Set x = tan(τ/2)/√3.
Writing m = −min v, p = max v, the turn bounds 0 < βᵢ < π imply

    0 < x < u = min(1/(3m), 1 if p=1 else 2/(3p)).

Indeed τ/2 < min(π/(6m),π/(3p)). Use convexity of tangent from
zero to π/6 for the first bound and also for the second when p ≥ 2.
Use tan(π/3) = √3 when p = 1.

Multiply the sine sum by 2(1+3x²)ᴰ/√3. For n = hⱼ−hᵢ use

    exp(i nτ) = (1 + sign(n) i√3 x)^(2|n|) / (1+3x²)^|n|.

Expansion gives an integer polynomial P of degree at most 2D.
With u = r/s written in positive integers, inspect all coefficients of

    (s(1+y))^(2D) P(ry/(s(1+y))).

If all nonzero coefficients have the same sign and at least one is
nonzero, no y > 0 can be a root. The substitution covers (0,u), so
this direction is impossible. The linear system therefore excludes
the ray of positive multiples of v, or the zero vector in the first
case. The test only excludes directions proved impossible for the
actual polygon. It does not impose rationality of the actual angles.


## Additional test for alternating lengths

If three consecutive deviations are t, −t, t then all deviations
alternate. Indeed take them at corners 1,2,3. Directions θ₀ and θ₂
are 120° apart, as are θ₁ and θ₃. Each pair of unit directions
sums to one unit vector at its mean direction. Combining these
with the remaining unit vector on each parity gives two sums with
axes (θ₀+60°+θ₄)/2 and (θ₁+60°+θ₅)/2. Their difference is
(β₁+β₅)/2 strictly between zero and π. Closure with the two
positive lengths forces both sums to vanish separately. Each
parity triple is then equally spaced, proving the test.
