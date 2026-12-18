# Rotating triangle substitution with variable convex fusions

18 December 2026. **Computational evidence** over thirteen finite
domains and matching controls. [Independent review](../reviews/pinwheel-sweep-hostile-2026-12-18.md)
replayed both sweeps and verified the rotating overlap certificate.
No claim about arbitrary cuts, arbitrary unmarked tilings or
literature priority.

## Proposed construction and source audit

Fuse boundedly many atoms of a rotating triangle subdivision into two
convex shapes. If the local side contacts then forced a decoding of the
source, the growing orientation set could obstruct periods. Even
without decoding, a bounded fusion cannot erase *all* the growing
orientations in these patches. Indeed native directions inside a
single bounded cluster have bounded relative height differences by
crossing adjacent atoms. Each placement of its convex hull pins a
boundary atom's orientation up to finitely many choices of atom side.
This only motivates a search for the fusion. No enforcement by the
unmarked shapes is assumed.

Use T with right corner O=(0,0), long tip L=(2,0), short tip S=(0,1).
A large triangle with vertices (0,0),(5,0),(4,2) consists of the
following three triangles and a rectangle.

    ((0,0),(2,0),(2,1))
    ((4,0),(5,0),(4,2))
    ((2,1),(4,1),(4,2))
    [2,4] × [0,1]

The map (x,y) ↦ (2−(2x+y)/5,(x−2y)/5) sends this dissection to T.
Iterate by fitting each right triangle's O,L,S in order, preserving
its hand. Two choices of diagonal have very different consequences.

* **Rotating source** uses (2,1) to (4,0), giving two direct and three
  reversed children. Each child's long direction is congruent modulo
  quarter turns to the unit phase w=(2−i)/√5. A direct child in a
  direct parent adds one exponent of w. A reversed parent instead
  subtracts one. At depth n one can take k direct steps then reverse
  and continue with direct children. Varying the reversal depth gives
  n distinct exponents for n ≥ 1, since w²=(3−4i)/5 has infinite
  order. This is a finite-patch observation.
* **Control** uses (2,0) to (4,1), as in the
  [historical helper](pinwheel-barycentric-crossboundary-2026-10-19.py).
  All five children reverse hand, so successive exponents cancel.
  The original control search used that diagonal. Its bounded result
  is valid on those patches and gives no test of growing rotations.

This changes the earlier [three-triangle fusion](pinwheel-three-triangle-convex-clusters.md)
and [fixed center rule](pinwheel-barycentric-crossboundary-2026-10-19.md)
by permitting arbitrary cluster sizes up to a stated cap, changed atoms,
partial contacts, and variable assemblies. The prior [literature record](../literature/pinwheel-convex-cluster-boundary.md)
is background only. No theorem about a named source space is needed.

## Domain

Apply one uniform atomic dissection after subdivision. At depth 4
use the following eleven choices, with clusters of 1 through 12 atoms.

* **long** joins S to the midpoint of OL.
* **median** joins O to the midpoint of LS.
* **altitude** joins O to S+(L−S)/5.
* **allmed** uses the six triangles formed by the three medians.
* **fan** joins an interior point to all three corners, with weights
  on O,L,S respectively in 111, 211, 121, 112, 122, 212, 221,
  divided by the sum of the three digits.

At depth 5 use long and clusters of 1 through 20 atoms. At depth 6
use native uncut triangles and clusters of 1 through 25. At each
depth test both source diagonals separately. Preliminary depth 4
and 5 native counts are discarded reconnaissance because the
protected interior was empty or too small.

## Exact gates

[Generation](pinwheel_closure.py) takes rational points to integers
by one positive multiplier, planarizes shared sides on exact support
lines and records adjacency across positive length. Every convex
union of atoms is connected under this adjacency. Between interior
points of two chosen atoms a generic path inside the convex union
avoids the finite vertex set. From every singleton grow subsets
without repeating a subset. For a boundary segment directed with the
current subset on its locally left side, if any chosen vertex is
strictly on its right, the adjacent atom across that segment must
also be in any convex completion. Indeed the convex hull of that
vertex and segment contains an open portion of the adjacent atom.
Include all such forced atoms simultaneously or reject by the size
cap. Outer source edges can never trigger this condition. Otherwise
check that the convex hull's doubled area equals the sum of the
selected doubled areas and record the hull, then branch on each
adjacent atom. Area equality suffices by closedness. This explores
every convex union up to the cap by induction inside any target.

Remove collinear points, compare complete cyclic squared-distance
words in either order, and reject triangles, quadrilaterals, centrally
symmetric hexagons and pentagons matching the sufficient periodic
families of [preflight](../discovery/preflight.md). A missed omission
only makes the remaining cover test weaker. All remaining classes can
use any occurrence, regardless of hand or internal dissection.

[Coverage](pinwheel_cover.py) protects atoms at adjacency distance
at least K−1 from any atom touching the outer boundary in a positive
length, for cap K. In an extension using the displayed patch intact,
an atom cluster reaching outside must link the protected atom to a
boundary atom and then to an outside atom. This needs at least K+1
atoms. Thus every eligible cluster covering a protected atom was
enumerated. If any protected atom has no candidate, stop. Otherwise test all unordered
pairs of distinct surviving congruence classes. One-class use is
included because a pair need not use both, and there are at least
two classes. First require some occurrence on every protected atom.
Then take a protected atom with fewest remaining choices and branch
on each cluster covering it, deleting occupied atoms from the target
and requiring all further clusters to be disjoint even outside the
protected region. This is a finite exact cover test. Failure concerns
the proposed source fusion only.

## Outcomes

[Rotating source](../certificates/pinwheel-spin.json) has 682,992
convex subsets across the thirteen domains, counting repetitions
between runs. Median, altitude and allmed fail even with every
remaining class available. In the other ten domains 412,447 pairs
miss some atom. Nine pass that test and all fail disjoint coverage
in at most four recursive nodes each. The 25-atom native run alone
gives 312,876 convex subsets, 401 retained classes and 80,200 pairs,
all missing at least one of the 5,242 protected triangles.

The nine individual-coverage [inputs](../certificates/pinwheel-spin-pairs.json)
also received the [unrestricted early screens](../certificates/pinwheel-spin-preflight.json).
Four failed necessary tests and five remain unresolved there. These
additional tests have no role in the source exclusion. In particular
bare shapes may admit unrelated arrangements.

For a drawable two-placement failure use results[4].diagnostic,
the rotating 111 fan. Atom 1865 has only a class 67 placement and
1871 only a class 13 placement within this pair. The saved polygons
both contain (920,900) strictly, as the five oriented edge determinants
are respectively

    10050,13140,5880,3520,4910
    10050,2020,2420,3285,19725.

[Control](../certificates/pinwheel-sweep.json) has 487,722 convex
subsets. No setting survives. Its long-leg depth 5 run had 2,701
pairs, 1,014 failing individual coverage and 1,687 failing simultaneous
coverage. Use results[0].diagnostic for a three-atom conflict with
eight placement options.

The experiment stops at this source and these cuts. A new source
cut chosen across both sides of a triangle edge could avoid the
two forced fan placements. Changing the cap alone gives no mechanism
to enforce a source decoding.

## Replay

The [runner](pinwheel_sweep.py) records one entry per domain. The
counts are triples of cluster size, hull side count and number of
subsets. Shape indices start at zero and the unit field is the
coordinate multiplier. Uncovered witnesses are (depth from boundary,
atom index). No random seed, solver cutoff or time limit applies to
the coverage test. Use pinned Python 3.12.16 and Sage 10.9. The
separate preflight includes its own budgets and solver versions.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.pinwheel_sweep /tmp/spin.json --spin
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/spin.json research/certificates/pinwheel-spin.json
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.pinwheel_sweep /tmp/control.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/control.json research/certificates/pinwheel-sweep.json
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.preflight research/certificates/pinwheel-spin-pairs.json > /tmp/spin-preflight.json
```
