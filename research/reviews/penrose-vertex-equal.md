# Hostile review of the one- and two-length Penrose expansion tests

18 December 2026. **Valid in the prescribed 430-face, whole-side,
one-gain expansion setting**, subject to the isolation and thick-split
lemmas. For one length the result is a periodic monohedral escape
or failure to realize the prescribed patch. For two lengths the
reviewed computation is a discrete incidence test with a CP-SAT
trust dependency.

## Equilateral polygons with arbitrary real angles

I checked [Rao, Table 2 and Figure 2](https://arxiv.org/pdf/1708.00274)
for the positive Type 2 implication. Any two nonadjacent native slots
can be indexed as c and e by a dihedral reindexing. A supplementary
sum on those slots gives a+b+d=2π by the pentagon sum and C=E is automatic.
The displayed Type 2 tiling is periodic. The adjacent case has the
independent half-turn construction. Thus removing either type of
supplementary pair is legitimate for an aperiodicity candidate.
The conclusion uses the positive construction and does not rely
on exhaustive monohedral classification.

With a thick split from the isolation calculation, every candidate
realization gives the three specified rational homogeneous rows.
Simultaneous dihedral reduction of the two multisets is sound because
both traversal senses and all native starts remain available throughout.
Matrices whose real kernels force h=0, angle 0 or angle h, or a
supplementary pair can be dropped. A surviving matrix has the two
free native coordinates in addition to h, checked by rank. With
h=1 and free native angles u,v, the coordinates x=exp(iπu/D) and
y=exp(iπv/E) lie on the open upper semicircle since D,E are positive
integers and u,v lie in (0,1). Principal arguments recover both free
angles. The five direction exponents start at zero and increment by
the turn π(1−Tⱼ) after each corner. Therefore the Laurent polynomial
is zero at a genuine realization. The inverted exponent polynomial
is also zero by conjugation because all three complex variables have
unit modulus. Clearing monomials at nonzero x,y is valid. Each
coordinate of every common zero is a root of its corresponding
nonzero resultant, and Cartesian pairing of all roots is an
overapproximation. Roots at zero and algebraic roots outside the
allowed semicircle cannot hide a true positive angle.

The principal argument and directed unit closure tests use enclosing
Sage intervals, with the independent exact sign test only where needed.
The exact supplementary filter compares the unit exponential to one.
The supplementary excess of two genuine angles is in (−1,1) and thus
cannot be a nonzero even integer. The interval overlap guards make the
filter conservative even for root pairs that did not come from true
solutions. In the thin branch start at (u,3,3,v,3) in the isolation
valence cycle. The first and fourth native corners can each use either
a pair or triple of thick sectors. The second, third and fifth use pairs.
Each loop allows repeated thick indices. The first four prospective
unit directions sum to s=1+x+xy+xyz. Unit closure requires |s|=1 and
s+xyzt=0, so both interval tests are necessary. The fifth turn is
covered by the angle sum. The exact thin supplementary check uses
r+s−3 in the thick degrees and therefore tests precisely the required
congruence for angularly possible thin candidates.

All possible region equations used in propagation have three to five
native indices, with multiplicity. For a true realization their raw
angle sums lie in the computed intervals; hence all its region rows
are included in the homogeneous projection system. Rational projection
keeps every included equality. False positive equalities, and extra
equalities created by the projection, only add local placements.
No angle inequality is imposed on the projected vector. The
[independent checker](penrose_vertex_equal.py) cross-checks the thick
split enumeration, the Laurent directions at two rational inputs
and the 28 projected propagation failures using the set-based
corona verifier. It shares the resultants and interval enumeration.
The original full replay independently reproduced 79 systems and the
reported tally of 58 retained thick root pairs.

## Exactly two lengths

Isolation forces the thin support to be a subset of the thick support.
Thus the thick word uses both labels. Normalizing the minority thick
label to 1 exhausts the three thick necklaces, one with a single 1
and two with two 1s. The thin word takes one of eight binary necklaces
under its independent dihedral action, with the labels fixed by the
thick word. A single shared variable on every old seam imposes exactly
the required length equality there. Each local placement traverses
its five native sides in either direction, assigning the first to
the new side and mapping the subsequent four to the old cyclic slots
starting at the gain. The auxiliary value 2 cannot occur in a
satisfying assignment because every affected variable is in a table
that uses only 0 and 1.

Each tested complete link must pick a disjoint noncrossing chord
matching and the endpoints are exactly the gaining faces. Both faces
incident to a chord use the same new side length. Incomplete links
are left free and can add assignments. No angle equations or coordinate
closure are imposed. The independent checker exhausts all binary
necklaces and explicitly constructs both the side assignment tables
and the full range of disjoint noncrossing chord sets for each actual
board link size. The original solver replays independently reproduce
all twelve OPTIMAL and twelve INFEASIBLE results. These are incidence
outcomes only. A proof trace for CP-SAT INFEASIBLE and an angle/metric
test for the surviving palettes are the next independent obligations.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_equal.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_eq.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00001
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00011
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_two.py 00101
~~~
