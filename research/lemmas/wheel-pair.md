# A six-child pentagon image with two prototiles

18 December 2026. Draft for independent review, with a finite linear-real computation.

Suppose two genuine convex pentagons A,B have geometric similarity
substitution rules with common linear factor λ>2, either hand and arbitrary
partial contacts allowed. If λA has six whole children then one species
has adjacent supplementary angles, hence a [periodic singleton escape](two-angle-pentagon-pair-cairo-reduction.md).
In particular when both images are nontrivial, avoiding that escape requires
at least seven children per image and λ²≥7. Indeed the smallest area
parent and the [minimum six result](pentagrid-golden-metric-small-substitution-obstruction.md)
first give λ²≥6. This argument needs neither primitivity nor a field
hypothesis. It does not settle larger images or unrestricted tilings.

## Finite reduction

Assume no adjacent supplementary angles in either species.
Use the [universal wheel](six-child-topology-universal-wheel.md).
A ring of five A children is impossible by applying λ>2 to the
longest side of A, each parent side being exactly two exposed sides.
Choose one ring B at parent corner zero. Index the parent corners
0 through 4 counterclockwise, and choose native B indices so the
selected copy reads 56789 counterclockwise starting at the parent
corner. All other ring words run cyclically either way from any
native corner of either species. In each word the slots in order
are the parent corner, next side split, next interior vertex,
previous interior vertex, previous side split. The center word C
runs in either native order, with C[i] the previous interior vertex
of ring child i. Native side j starts at j in increasing native order.

Replay using locked Python and Z3, no explicit limits, seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/wheel_pair.py

The [script](../searches/wheel_pair.py) branches over 20 center words
and 20 possibilities independently in each of four remaining positions,
testing necessary conditions on real variables. Angles in units π are
strictly between 0 and 1, total 3 per species, adjacent sums unequal to
1. Positive lengths are each less than half the native perimeter.
Match each child's first angle to its parent corner and its center-facing
edge to the corresponding center side. At successive ring children match
the shared seam lengths and require a flat split and a full inner star.
The two outer sides together must exceed twice their native parent side.
All conditions persist under extension, so infeasible prefixes prune.
Only completed SAT and UNSAT calls enter the result. Solver trust
remains for exclusions. The relaxation omits closure and exact inflation.

The feasible prefix counts at depths one through five
(i.e. 20 / 242 / 815 / 346 / 460) give [460 lists](../certificates/wheel-pair.json).
They are exactly all ten center orientations of A times these ring words,
first word always F=56789, with four further independent choices from
one of the following sets.

* F or 59876
* F or 76598
* F or 87659

One can check the list description directly.

    mise exec -- conda run --no-capture-output -n arisearch python -c 'import json,itertools as t; r=json.load(open("research/certificates/wheel-pair.json")); f="56789"; assert len(r)==460 and {tuple("".join(map(str,w)) for w in row) for row in r}=={("".join(str((i+s*j)%5) for j in range(5)),f,*a) for i in range(5) for s in (1,-1) for b in ("59876","76598","87659") for a in t.product((f,b),repeat=4)}'

## Two different exposed slots

Use degrees below. Reversing the traversal and relabelling B by
interchanging 6 with 9 and 7 with 8 exchanges the last two sets.
Take both F and 76598 present. Each outgoing split is slot 6,
so angles 8 and 9 are both supplementary to 6. Every incoming
seam is side 8, so sides 5 and 6 also have its length, normalized
to 1. Put u,v the lengths of sides 7,9. The central A has both
u and v as side lengths and no others. Every inflated side has
length 1+u or 1+v. Thus λ|u−v|≤|u−v| and u=v.

The diagonal from 5 to 7 now cuts off an isosceles triangle.
The remaining quadrilateral 5789 has equal legs 78 and 95
and equal angles at 8,9, hence is symmetric across the perpendicular
bisector of 89. Consequently angles 5,7 agree, both 108 since
they supply all the angles of the parent. Summing B angles gives
angle 6 equal to 36 and angles 8,9 equal to 144. But then base
57 must be longer than 89 by the outward tilt of the legs,
whereas its length is 2 sin(18°)<1.

## One exposed slot

All parent angles are 108, and the central A is equilateral since
each child presents side 7 toward it. Thus A is regular. An odd
ring has two successive copies of the same hand, so slots 6,9
are supplementary. If both hands occur there is also a split with
equal angles, forcing both slots to be right angles. In either
case write the angles of B starting at 5 as

    108, x, y, z, 180−x     with x≤90 and y+z=252.

In the uniform case reflect the whole configuration and reindex
if necessary so that the smaller flank is the outgoing split angle.

The smallest angle across both species must have some occurrence
flanked by two angles each participating in a sum of native angles
equal to 180. Indeed iterate the rules inside its species until
the inflated sides exceed all child diameters. One child fills that
smallest corner, putting its neighboring corners on open sides.
Neither y nor z can serve as such an occurrence of the minimum,
as its neighbor from the pair together with even the minimum gives
252. Thus x is the minimum and 108 must participate in a flat sum.
Both y,z exceed 72, and 180−x≥90. Hence 72=kx for an integer k≥1.
The case k=1 gives adjacent supplementary angles, leaving x≤36.
Only the uniform hand is possible now, and the other flank of
the minimum forces y≤180−x.

Scale the central regular pentagon to circumradius 1. Its center
coincides with the inflated parent's center because all five
ring copies are obtained from one another by successive rotations
of 72 degrees around the latter center (same hand and same exposed
slot). Place one parent edge horizontally directed right on the
line of height zero, with midpoint at the origin. Its split point
is (s,0) with s<λ sin 36. The corresponding inner vertex has
coordinates

    (sin θ, λ cos 36 − cos θ).

The incoming central edge direction is θ−36. At this vertex the
ray to the previous inner vertex thus has direction θ+144,
and the ray to the split has direction −x. The counterclockwise
angle from the former to the latter is y, so θ+x=216−y modulo
360. The seam gives

    s = sin θ + (λ cos 36 − cos θ) cot x,
    cos(216−y) > λ cos(36+x).

Yet 36+x ≤ 216−y < 144 and 36+x ≤ 72. Decreasing cosine and
λ>2 contradict this strict inequality. This completes the exclusion.
