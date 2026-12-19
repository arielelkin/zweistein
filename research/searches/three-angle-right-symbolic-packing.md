# Exact symbolic packing for one-ring bank assignments

18 December 2026. **Finite search and control replay. Independent review requested.**

This experiment adds geometric packing to the side banks of the indexed
right profiles 00, 01 and 11. It tests necessary conditions for a
persistent tiling using both species. Its candidate cases are the 44
signature headers in the three retained
[combinatorial crown gate transcripts](three-angle-right-crown-gate.md).
The metric domain for each signature has ten positive side lengths with
side 0 normalized to length one, shared angle chart and both pentagon
closures, and exactly the listed right-incident aliases. There is also
a slice with cos(b)=3/5 and sin(b)=4/5. The indexed model orientation
fixes the first edge at the origin pointing east. The bank enumeration
retains both handednesses and all admissible orientations of the
indexed atoms. There is no symmetry quotient of the crown choices.

The bank types follow the
[geometric strata lemma](../lemmas/three-angle-right-crown-strata.md).
Each central side chooses exactly one interface. Its Boolean guard
implies equal bank totals (or equal lengths for a transverse interface)
and, for two two-atom banks, unequal internal prefixes. At a right
corner, the chosen neighboring descriptors must assign the across and
join roles in opposite banks and give the same other right vertex.
At a nonright corner, the two selected endpoint labels and the root
vertex must have the alpha-beta-beta multiset. The model omits the
outgoing ray compatibility condition of the combinatorial gate. The
optional flow mode adds the separate necessary positive mixed bank
flow and does not tie the selected local banks to positive flow rates.

For a placement, let w be the signed unit direction of the incoming
native atom, r the root side unit direction, h the sign prescribed by
the bank half-plane and atom orientation, and J a positive quarter
turn. Subtract the atom start from an indexed vertex p, and transform
its displacement z by

    r (z · w) + h (Jr) (z · Jw).

The initial point on the root side line is obtained by adding signed
bank prefixes to the root side start. Unit normal axes are transformed
and then quarter-turned. Coordinates and axis projections are
polynomial expressions in the unit-circle chart and lengths, with no
division by a variable length. The root polygon itself is disjoint
from the opposite bank by the common bank line. If its own bank has
another atom, the two native right corners at the join put those
polygons on opposite sides of the perpendicular through the join.

Every allowed selected pair of other polygons must either have
identical vertex cycles up to shift and reversal, or have a weak
separating axis from an edge normal of one polygon. Weak separation
allows contact along any common boundary. The Z3 query adds these
predicates only on demand. A candidate model is converted to an exact
Sage rational or real-algebraic specialization by selecting the
indexed real root of each Z3 algebraic value. The specialist compares
an equal vertex set or nonoverlapping exact projection intervals.
Whenever that check finds a conflict, the solver learns the exact
symbolic separation-or-identification condition guarded by the
selected banks. Separation is encoded by requiring all differences
of the two polygons' projections along one axis to be weakly of the
same sign. Each learned clause is necessary throughout the chart and
keeps every geometrically valid configuration.

SAT certifies feasibility of the encoded bank assignments for both
central species at a common metric. Extension, coverage at all
points, compatibility of different root crowns, and periodicity
remain separate obligations. An UNSAT result excludes the precise
necessary conditions for the tested domain. Timeout or cancellation
is returned as unknown. The control fixtures use exact rational and
real-algebraic lengths from the crossed annulus and isolated 01
certificates. Their proved periodic tilings are independent of this
experiment.

## Replay

Python 3.12.16, SageMath 10.9, Z3 4.16.0. Default solver seed with
no randomized choices in the script. The sweeps use a 2,000 ms
timeout per solver check and at most twenty refinement rounds per
signature. The controls use the default 10,000 ms timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --fixture --flow
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --survivors --timeout 2000 --iterations 20
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --survivors --angle 3/5 4/5 --timeout 2000 --iterations 20
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --survivors --flow --angle 3/5 4/5 --timeout 2000 --iterations 20
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --survivors --flow --angle 3/5 4/5 --timeout 2000 --iterations 20 --baseline
```

## Results

The [controls](../certificates/three-angle-right-symbolic-packing-controls.txt)
both passed with flow enabled. The
[continuous sweep](../certificates/three-angle-right-symbolic-packing-continuous.txt)
completed all 44 queries with 21 SAT and 23 unknown. One continuous
query reached a geometry refinement before timing out. The
[fixed-angle sweep](../certificates/three-angle-right-symbolic-packing-fixed.txt)
found SAT for all 44 cases. Two cases required one geometry
refinement each.

With mixed flow added at the fixed angle, the
[packing sweep](../certificates/three-angle-right-symbolic-packing-flow-fixed.txt)
and [baseline sweep](../certificates/three-angle-right-symbolic-packing-flow-fixed-baseline.txt)
agreed on all 44 case outcomes, with 29 SAT, 14 UNSAT and one timeout.
The [timeout retry](../certificates/three-angle-right-symbolic-packing-flow-fixed-retry.txt)
returned SAT with zero refinements. Thus the fixed-angle combined
model ends with 30 feasible signatures and 14 exclusions. All
exclusions already occur in the encoding prior to geometric packing.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-symbolic-packing.py --profile 01 --aliases '((0,7),(2,5))' --flow --angle 3/5 4/5 --timeout 10000 --iterations 20
```

The next geometric step needs simultaneous compatibility across
root and neighboring crowns. The tested one-ring model can prune
specific bank assignments, and the retained transcript gives no
whole-signature exclusion attributable to geometry.
