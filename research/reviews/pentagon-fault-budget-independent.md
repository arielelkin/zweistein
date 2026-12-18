# Independent audit of the pentagon fault budget

18 December 2026. **Verdict valid.** The claim in
[the budget](../lemmas/pentagon-fault-budget.md) concerns two genuine
convex pentagons of joint rational side-length rank at least nine,
each unable to tile alone. It excludes any tiling of the plane by them,
with arbitrary isometries and unrestricted side subdivisions.
The [companion seams](../searches/fault-bank-words.md) are finite packings.
Their existence does not contradict the claim.

## Geometric and accounting attacks

* A vertex with a straight sector might split another straight run.
  This changes no count. There is only one possible straight sector
  in the presence of a native corner. Along its own line it is
  interior to one block. It can also be the common start of sides
  in other directions. Each unequal comparison on those directions
  incurs its own end deduction. A vertex at which two bank endpoints
  coincide needs no T transfer along that line. A block cannot have
  an equal first or last pair unless that pair constitutes the block.
  Each step between consecutive T's has length at most a tile diameter.
  Hence transfers over up to three steps on a long run, or over the
  entire length of a short one, are uniformly bounded in range.
* Directly cancelling the d terms leaves
  3Σk−10F−5H including the T increments, hence zero to
  boundary error by the two angle and incidence sums. Both counts
  have O(R) error from tiles meeting a fixed-width collar. An
  unbounded run needs no total cost, only the stated local transfers.
* Arbitrarily many short runs can align on taking limits. The relevant
  bound is on blocks. A contact in the limit has a point internal
  to both sides, with the two tiles covering a neighborhood. If the
  approximants lose the contact there, a shrinking gap between the
  two tiles must contain points of a third tile. A subsequential
  limit of that tile contains the chosen point and has positive
  area, which contradicts the local coverage. Alternatively, join
  two interior points tending to the contact point by a segment.
  With no third tile possible nearby, it crosses the common boundary,
  which must separate their neighborhoods by a straight line. The finite
  lists covering that contact have whole sides and common endpoints
  preserved by convergence. A new coincidence can only reduce the
  required number of sides. This justifies applying §§2–4 of the
  [reviewed area proof](../lemmas/area-signature-obstruction.md)
  to all additive changes respecting closure in the limit. The two
  shapes are both necessary, so the positive density condition holds.

## Local attacks

* Rank at least nine permits at most one independent rational relation.
  A repeated side excludes every one-against-two match. Identifying
  two nonadjacent labels on one five-cycle leaves a double edge and
  a triangle. Its only closed walk of length three uses consecutive
  corners summing to 360, hence leaves two consecutive supplementary
  angles. For a single shared label the two cycles glued at that
  label have no such walk.
* In the short case, failure to pay at the middle requires identical
  right corners. If X=2Y then an unequal-spoke T of valence two
  inside any one-against-two match is impossible, since opposite
  indexed ends of Y are nonsupplementary. This precludes simultaneous
  demands on that same unit. In the adjacent case, a charge imposed
  at the b end uses exactly the b sector on X and either a or h on Y.
  No sector can participate twice in charges of this kind. At the
  a end two a,a demands would force three a sectors. Thus the
  trivalent stars actually charged a whole unit have enough capacity.
* For the last case a=b=120, h=90, the available steps of a
  three-step path are three consecutive corners, three copies of
  one corner, or one corner twice and its neighbor once. Testing the
  sums with g+j=210 gives exactly the potential demands involving
  p in the proof. In particular with g=135 it is j=75 which receives
  positive weight, and it participates in none. The listed case
  g=150, j=60 is even excluded by j+b=180. At g=120, the swapped
  labels on a g,g,g mismatch can have only the h and j right angles
  as supplementary endpoints, preventing a second demand on X,Y.
  For g=60 the swapped pair has no supplementary endpoints. A block
  with t=3 must have net multiplicity difference ±(X−2Y), forcing
  one common extra label across the banks. This precludes a mismatch
  using two labels outside X,Y.
* With one adjacent repeat, a swap at a simple A star indeed has
  only A sides. For a two-corner T, an equal spoke across distinct
  bank labels can only connect b and e. A three-step path from y to z
  must then take the loop and the two edges through x, leaving
  b+a+e < 360. When both spokes are unequal, half the residual at
  the two T's suffices per end if and only if the stated weight
  inequality holds for an end requesting payment.
* In the exceptional angle word, a full star with two d corners
  and a B angle can need 5/12, covered by two demands of 1/4.
  A d,d,d star instead needs two units, solely on w,z. A three-side
  bank beginning and repeating w from d reaches d again and must
  next use z, which has no endpoint below 90. The same holds with
  w,z interchanged. Therefore in a t=4 block the first T's on both
  banks pay the required extra units. In a w,z swap, each interior
  T has c,e and external x,y. The far endpoints a,b on these
  spokes cannot meet any A endpoint at a T. Thus each additional
  draw is on a different ray-end account of a block with t≥4 or
  unbounded. The opposite end could draw again, but a t=4 block
  cannot have both x,y and w,z mismatches because three sides per
  bank cannot contain four labels. A t≥6 block can meet even two
  two-unit demands. The spoke transfer and the swap transfer together
  still have bounded range. This checks against double spending.

## Independent finite proof

The [integer checker](fault_bank_charge_exact.py) imports no producer or
solver code. It enumerates indexed incoming and outgoing edges in both
orders at each corner. It builds triples by chaining the two equalities,
then builds swaps by taking all next edges and their endpoint corners
on both banks. Its counts are 17 ordered flat, three full and 231 swap
rules, retaining bank order. For each of the 121 integer zero-sum
weights with entries between −3 and 1, every violating rule supplies
an affine system in the five angles. A counterexample must satisfy
at least one such system for each weight.

Begin with the affine space of angle sum 540. On each current space
remove the weights that already fail identically there. If one remains,
select one with the fewest potentially violating systems and recurse
on all those intersections. Inconsistent intersections, forced
out-of-range angles, and forced supplementary neighbors can be
discarded. Every nonempty recursive step decreases dimension because
the chosen weight was still available. All arithmetic is integer row
elimination with positive pivot multipliers. With no weight left the
checker requires a point, back substitutes, and requires one of the
two stated angle words. It visits 42 nodes, discards 63 additional
intersections by the angle tests and finds both exceptional words.
There is no discretization of the real angles, symmetry quotient,
randomness, time limit or omitted branch. No proof step needs to
trust an SMT unsatisfiability report.

## Companion check and replay

The four A length generators span the radicals 1, √3, √5, √15.
For B, √33 isolates h, then √14 isolates L, leaving the three private
radicals √7, √29, √11. The two A bases have endpoints 90 and 120,
and B has endpoints 60 and 90. Each B projects into its own base,
and its base exceeds the sum of two A diameters since a convex
polygon's perimeter is at least twice its diameter. This suffices
for disjointness within arbitrarily long banks. Equality of total
prefix lengths requires matching each of the three base counts.
The reversed constant halves yield no common earlier prefix, with
the start of the final B the first simultaneous endpoint. The
private-arm singleton obstruction applies to A. For B alone the
positive non-right weights give a strict contradiction using the
adjacent-repeat section's B-only argument. The finite word counts
and exact separation of the retained 32 faces both replayed.

All three commands completed under the locked environment. The
diagnostic drawing is in [the retained JSON](../certificates/fault-bank-words.json).

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/fault_bank_charge_exact.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fault_bank_charge.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fault_bank_words.py
```

No mathematical defect or repair was needed. No claim follows for a
higher-sided partner, lower rank or a pair with a singleton tiling.
