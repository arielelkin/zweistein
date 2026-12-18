# Independent review of the fixed-ear Penrose transfer

**18 December 2026 · Verdict: valid under the stated construction hypotheses.**
I checked the [spoke argument](../searches/penrose-spoke-transfer.md) for a
unit, edge-to-edge rhomb tiling containing the specified finite source. Each
whole seam fuses one triangular and one quadrilateral sector. The resulting
strictly convex pentagons occupy at most two congruence classes with one
designated triangular ear per class up to symmetry. Under these assumptions
each resulting shape admits a periodic tiling alone.

## Attempts to invalidate the reduction

**Wrong hand at the short edge.** Put the long base at 0,1 and the fourth
rhomb vertex at v. The two short edges read in their long neighbors'
orientations run from 0 to v and from 1+v to 1. Their apices are v Z_d
and 1+v(1−Z_b). Reflect the latter in the perpendicular bisector of the
base. This gives −conj(v) Z_(b*), so the reflected row really needs
exponent 5−m. Rotating the rhomb by π exchanges (a,b) with (c,d)
without toggling hands. The same label is read on a seam from either
side, because both readings use its long orientation.

**Missing contacts or boundary labels.** I reconstructed the two phases
from the [source rhombs](../searches/penrose-center-voronoi-quadrilateral-2026-10-19.py)
through the line before `centers=`. I paired oppositely directed edges in
counterclockwise order and colored the connected vertex graph alternately.
At the selected color endpoint of each seam I recovered the two angles
from twice the dot product of the incident unit vectors, matching against
w^m + w^(−m) exactly. Both phases have 815 seams, with the two tables
in the report up to exchanging phases. All twelve required ordered pairs
occur. The surrounding tiling supplies labels at the patch boundary. The
contact test permits different realizations of one rhomb for separate
contacts. An actual tiling supplies all those witnesses, so this relaxation
is safe for rejection. Passing it would leave global consistency unproved.

**Coincident radii, unused rows and reflection degeneracy.** Each apex
lies strictly below the base. Its distances to 0 and 1 therefore determine
it uniquely, with reversal swapping the two oriented labels. Within a class
equal radii force coincident apices. Between classes, two distinct common
radii force identical triangles up to reversal. With just one common radius,
the only possible further coincidence is the reflected label of an
isosceles triangle on one side. If both triangles are isosceles, a common
radius already forces equality. The independent enumeration below allows
an empty row even if a hand is unused. It tries every nonzero relative
rotation modulo ten for a single shared radius. Differences 4, 5 and 6
cannot connect two exponents in 1 through 4 and reproduce the separated
cases. Arbitrary argument differences outside the rotation group likewise
give separated rows. This checks both the extra cases and the reduction to
17 patterns in the [original enumeration](../searches/penrose_spoke_transfer.py).

## Independent replay

The expanded domain has 861,983 matrices counted across patterns, including
duplicates. Exactly eight pass. All eight have four constant rows with
values 1,2,3,4 in some order, and conjugate rows sum to five. They occur
only for the common isosceles apex.

```sh
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
from itertools import product
angles = range(1, 5)
patterns = [(p, 0) for p in ("0123", "0023", "0022", "0101", "0000")]
patterns += list(product(("0103", "0003"), range(1, 10)))
total = passed = 0
for orbits, k in patterns:
    rows = {(0, 0, 0, 0)}
    for orbit, t in product(set(orbits), range(10)):
        exps = [(t + (k if i == 2 else 0)) % 10 if g == orbit else 0
                for i, g in enumerate(orbits)]
        rows.add(tuple(e if e in angles else 0 for e in exps))
    for M in product(rows, repeat=4):
        total += 1
        if len({x for row in M for x in row if x}) < 4:
            continue
        L, S = [0]*5, [0]*5
        for a, d, c in product(range(4), repeat=3):
            m = M[a][d]
            if m and M[c^1][d^1] == 5-m:
                for b, y in enumerate(M[c]):
                    if y == m and M[a^1][b^1] == 5-m:
                        L[m] |= 1 << a
                        S[m] |= 1 << b
        if all(L[m] & S[n] for m, n in product(angles, repeat=2) if m+n != 5):
            assert orbits == "0000"
            assert all(M[a][0] + M[a^1][0] == 5 for a in range(4))
            passed += 1
assert (total, passed) == (861983, 8)
PY
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_spoke_geometry.py
```

**Escape and scope.** With a common isosceles apex the two junctions
are forced for each long base. Reflection exchanges m with 5−m.
Checkerboarding the long directions on a one-type rhomb grid preserves
each entire subdivision by isometry and pairs opposite sector types at
every seam. Thus the same pentagon fills each seam and inherits the two
independent parity-preserving translations. The retained example also
passed exact geometry replay with 315 + 500 pentagons, depth about 6.72834,
and 130 translation classes of complete edge neighborhoods.

No mathematical repair was needed. I requested explicit wording about
whole-edge contact in the source hypothesis. Any extension allowing
inequivalent ears on the same shape needs a new enumeration. This review
does not exclude that extension or address the general convex-pair problem.

## Extension to three distinguished ears

**Verdict: valid** for at most three roles in the
[three-role extension](../searches/penrose-three-roles.md), with the same
source and seam assumptions. I specifically tried reversed order around
a neighboring rhomb, unused hands and a shape admitting more than one
unit diagonal.

The two diagonal reflections of a source rhomb give the odd-cell lists
(b*,a*,d*,c*) or (d*,c*,b*,a*). In either case the opposite cells
supply c,d,a,b on those seams. Comparing just the triangular apices
produces the second and first checkerboard predicates respectively.
The pentagon is determined by the long quadrilateral plus that triangle,
so labels need not be equal for this periodic escape. In contrast the
source exclusion correctly asks for identical labels on both readings
of a seam. The chosen role and hand can be assigned globally per seam,
including when either reflection choice represents the same shape.

All nonzero apices lie in an open semicircle, so the extremal shift
difference within one rotation orbit is at most four. The ordered pair
of orbit IDs of a label and its reflection fixes the two distances
from the ends of the unit base. This forces a unique apex below that
base. Hence equal shifts within one orbit correspond exactly to equal
reflected-orbit IDs. A shift at most the maximum in its orbit stays
below the base, and is impossible for a long spoke. Subtracting the
conjugate of the opposite reflected spoke from the first gives v.
Opposite labels a and a* would force v to be purely imaginary.

I ran the [retained replay](../searches/penrose_three_roles.py) and a
separate implementation. In the latter I partitioned the six labels
before symmetry reduction, assigned all shifts with minimum zero, and
canonicalized full patterns under all 48 ordered hand choices and role
permutations. For each of the 306 representatives I directly tried all
four angles and 6⁴ cyclic words, storing consistent assignments as six
spoke codes with zeros for unspecified entries. This avoids reliance on
reinstating reflected dimers. Reflection about the perpendicular bisector
of the first long side indeed changes the tuple to
(5−m,a*,d*,c*,b*). Half-turns let a neighbor use either position of
the required parity. Joining matrices for angles 1 and 2, then joining
any still missing role through every compatible dimer containing it,
gave 498,351 full assignments. Testing the four stars in order left
2,499, 14, 4 and 0. The source replay found all four stars in each phase.

No repair was necessary. The claim still excludes only this construction
using up to three roles. Different diagonals of a pentagon may supply
additional roles, and the argument does not bound their number in general.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_three_roles.py
```
