# Hostile review of the seven-length pentagon theorem

19 December 2026. **Verdict valid.** The [theorem](../lemmas/pentagons-seven-lengths.md)
concerns two genuine convex pentagons with at least seven different lengths
across the ten native sides. One whole-edge plane witness suffices for
existence of a doubly periodic alternative allowing unrestricted contacts
and both hands. I import the singleton classification and the reviewed
row, palette and strip results cited there.

## Coverage

I inspected and reran the [independent partition checker](pentagon-rail-palette-check.py).

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-rail-palette-check.py

It exhausts the set partitions of ten slots for each block count from
five to ten, checking the totals by the Stirling recurrence. The two
dihedral actions and exchange of pentagons remove whole orbits. The
first-occurrence names retain equality information. The choice of
successful test can vary with the ordering, but failure of all tests is
invariant. At seven the 67 orbits split into 13 apart, 11 private, 18
distinct, 6 monochrome, 4 tip, 2 triple and 13 residual. The latter
agree exactly with the union of the two tables. Higher counts leave
none and are also covered directly by the [palette argument](pentagon-rail-palette.md).
The [palette review](pentagon-rail-palette.md) checks those eliminations.

## Checking the ten row cases

I rotated each word into the order X, base, X, roof, roof. P reads
12300. In table order Q reads

    45600 40560 60455 42562 62455
    56142 56144 14546 14564 15604

In every case the union of X names misses both sets of Y names.
Take the defect-free row limit before using any roof propagation.
It retains both species since absence from arbitrarily large disks
would imply a singleton tiling. The two-Y star count and stack do
not use monochromaticity. In the first five cases X forbids species
changes within a row. Even a repeated roof or a base also occurring
on the roof contributes its full multiplicity to seam counts. The
signed-turn estimate forces equal asymptotic proportions of the two
presentations in each monochrome row, since supplementary base
angles have already been excluded. Each seam therefore identifies
the Y multisets of its rows, impossible as the stack is connected
and none of these five Q multisets is 002.

In the next four cases every 0 faces a 0 on P and is on a roof.
Two coincident tips would give two angles strictly below π filling
the entire star, impossible. Each end of a matched 0 thus extends on
one bank to another 0, and propagation both ways gives an entire
row of P with the same presentation, violating the same turn bound.

For 04156 the base names 2,5 separate the species and never occur
on roofs. Opposed tips extend any roof contact both ways, so each
seam is uniform in base versus roof. Every base seam has identical
species on its banks in common longitudinal order. If constant,
the facing row violates the turn bound. A change forces X=1 on both
banks. Propagation left and right is unique because the other X
is 3 on P and 6 on Q. I checked the possibility of reflected hands.
The index of the base endpoint is fixed by the incident X name on
each tile, independently of reflection. Hence both bank sums coincide
and are π. Positive minimum length makes the entire seam a straight
line. The stack has infinitely many disjoint base seams, necessarily
parallel. Tile interiors cannot cross them, so an intervening strip
satisfies the full containment condition of the strip theorem.

## Checking the three marked cases

After deleting the two marked corners the surviving P graph is the
cycle 0,1,2,3,0. For Q the added paths are respectively 0,4,5,6,0
and 1,4,5,6,1 and 3,4,5,6,1. Thus even allowing repeated corner
indices there is no unmarked closed walk of length three. For a
side-R square let H sum the valence excess over four at high vertices,
E count marks beyond the first in triples and U count marks elsewhere.
Counting all marks gives F+O(R) while triples number F+H+O(R).
Consequently H+E+U is O(R), with no cancellation possible.
Fixed-radius neighborhoods of these defects occupy area O(R), so
arbitrarily large defect-free disks exist. Whole-edge limits preserve
the indexed stars by anchoring a tile and extracting exact finite
patches, since relative whole-edge placements have finite choices.

For 04456 and 14556 the flanking outside names are respectively
0,5 and 4,6. The third ray forces equal flanking indices because
the marked corner itself cannot recur at the triple. Exclusively
using one flank would consume two of it per Q, while only one is
available per Q up to perimeter error. Q has positive lower density.
Both equalities are thus necessary and the tip with both distinct
flanks sums to 2π.

For 13456 neither 45 nor 56 can occur in a triple even before
deletion. After deletion the graph is a four-cycle plus a path
of length four between two different vertices of the cycle.
A four-step closed walk with a path edge cannot be a simple cycle.
It backtracks, using one edge four times or two incident edges twice
each. At 45 or 56 both endpoints have degree two, so in the latter
case the two indexed angles are consecutive on Q, forcing a periodic
singleton. The former forces both 45 and 56 to be right angles,
again consecutive and supplementary.

No defect requiring repair remains. This checks neither essential
partial contacts nor the lower length counts. It supplies no new
geometric realization or novelty assertion.
