# Finite signature reduction for all metrics of unequal case 6

18 December 2026. **Internal proof awaiting fresh review.** Under the
[case 6 words and assumptions](three-angle-case-six.md), the signature
of equalities of sums of at most **75** slots per side suffices for
plane tilability and existence of a translationally periodic tiling,
including all previously exceptional positive metrics. This gives
finitely many algebraic samples by the same signature argument.
It does not decide the samples or establish periodicity. No novelty
claim. The only part needed from the [body test](three-angle-case-six-body.md)
is the bounded body equation, not its rank argument.

## Flank balance

Use the case 6 definition of a used Q occurrence. Record the two
indexed P legs presented to its flanks. Call the occurrence mixed
if the indices differ, and pure of type L or l otherwise. Retain
all mixed occurrences, and retain pure occurrences only if both
pure types occur somewhere in the entire witness. We show all
retained occurrences have one numerical Q length.

Suppose two retained lengths differ. Both leg indices must appear
and there are at least two used Q indices. We may reflect P and Q
independently, permuting indexed lengths and the recorded hands.

* If y and either outer slot are used, choose x as that outer slot,
  with the following refinement. Some pair of occurrences, one of
  y and one of an outer slot, together present both indexed legs.
  Otherwise comparison with any fixed y and then any fixed outer
  occurrence forces a common single leg everywhere. Reflect Q so
  this outer occurrence is x. Its u flank forces u=L after reflecting
  P. Its other flank begins with y toward z. The y occurrence has
  flanks starting with x toward u and z toward v. At least one of
  these three transverse equations starts from l.
* Otherwise only x,z are used. Their different lengths force u,v
  different by perpendicular projection. Set u=L and v=l.
  Both traversal directions starting with y occur. They can be
  selected with different starting legs. If impossible, every
  y-starting flank uses the same leg, so one index is always mixed
  and the other always pure of a single type, contradicting retention.

## Exact cone enumeration

[The first script](../searches/three_angle_six_cones.py) uses the real
cubic field of β from the body test with its root in (0,1) selected
exactly in Sage AA. Free variables A,L,l,x,z determine the other
slots. The body formula gives C=A/T−βL/T−L+l and D by exchanging
L,l. Projecting the headings −6,−3,0,3,6 in units π/7 gives

    v=L+(x−z)/β,     y=(T(u+v)−β(x+z))/2,     u=L.

Impose nonnegative lengths and normalize the five variables to
sum one. This bounded polytope has its vertices among intersections
of four independent active inequalities with normalization. The
script tries all such intersections. Each further equality cuts
the current polytope. Keep vertices on the cut and intersections
with edges crossing it. Two vertices on an edge have no third vertex
satisfying all their common active inequalities, since those equalities
define the minimal face containing them. Thus the implemented pruning
cannot omit any edge. Discard empty sections and sections with a
slot vanishing throughout, which leaves precisely sections meeting
strict positivity by vertex averaging.

For a transverse equation on a leg h beginning against an internal
Q slot q, try the following opposite lists, with g the other leg,
r any Q slot and p any internal Q slot among x,y,z.

    q, q g, q A, q A r, q A p A, q A p A r

This follows from the case 6 bound h<5A/2, alternation and
|h−g|<A. In all but the first two options the far end of q is
interior to h and meets A. Hence a new P leg opposes the next
side of the same Q in the same direction. Recurse on either leg,
stopping at u or v where only direct equality with a leg is
possible. This overcounts since other terms of the list are not
tested for all their own flank constraints.

The first branch above tries the seven leg triples other than
(L,L,L), the second both assignments of distinct legs at y.
There are respectively 28 and 3 distinct sections of cone dimension
two. Impose also one compulsory C or D equation from the body
test. The 298 distinct rows allow one through five alternating
terms starting with either species. At either end P can use A,L,l
and Q any slot. Internal terms use A or x,y,z respectively.
The union contains **522** normalized points, with no remaining
positive-dimensional sections after normalization.

## Finite local deletion

[The second script](../searches/three_angle_six_arcs.py) checks all
522 points. Encode the two directed versions of side i as 2i and
2i+1, in order A,L,C,D,l,x,y,z,v,u. Toggling the low bit reverses
direction. Function other selects the other ray of the same corner.
A contact record is an unordered pair of directed sides emanating
along one common ray. Enumerate full cycles by lists of entering
rays summing in angle units to 14, requiring a minimum code first
and allowing ties and repetitions. Each corner leaves by its other
ray, paired with the next entering ray. Both hands are allowed.
Separately allow every transverse pair at a straight fan by angle
sum seven. This gives 3190 full lists including duplicates and
210 distinct pair records in the union.

For each pair let a be the longer directed side and c the shorter.
Equality requires the reversed pair at the far endpoint. Otherwise
c ends against the interior of a, so must admit another directed
side d along the line with supplementary corner. The other rays
at this join must form a viable transverse fan. If a ends at a 2,
its endpoint must be simultaneous. Continue subtracting d from
the remaining length in that case, forbidding overshoot and
requiring the reversed final pair at equality. Positive lengths
ensure termination. If a ends elsewhere we simply stop after
requiring the first fan, leaving further contacts unconstrained.

Repeatedly retain pairs having some such list with surviving
transverse fans and, where required, a surviving far pair. Remove
full cycles having any lost pair and fans whose transverse pair
was lost. Take the union of pairs in surviving cycles and fans.
This descending process preserves every actual occurrence by
induction. A lost native corner excludes the witness since both
species occur by the used-slot hypothesis.

For each of x,y,z test both flanks independently against surviving
fans. The transverse Q side is the other ray at that end and the
P leg has code 2 or 9. Take all products of surviving choices.
Apply the retention rule to this superset, which can only enlarge
the set of retained lengths. **Zero** points allow two distinct
retained lengths. This contradicts the initial supposition.

## Transfer

On a finite bank all used occurrences form one consecutive run
in its internal Q subsequence. Each intervening A contributes one
leg of each index. Thus the absolute leg imbalance is at most two,
so there is at most one discarded pure occurrence. On a periodic
line no such occurrence survives by repetition.

If no retained occurrence exists, there is at most one used Q
per bank, hence at most nine sides and no periodic line block.
Otherwise let B be the common retained length. Every slot is
shorter than 5(A+B) by case 6. Remove two possible noninternal
ends, up to two internal Q ends, the possible discarded occurrence,
and up to two unpaired A sides. The rest contributes k(A+B).
The removed total is below 35(A+B), so pair counts on opposite
banks differ by at most 34. Replace equal B slots and cancel
common pairs. At most 68+7 terms remain on either side. Periodic
line laps have equal pair counts by alternating equal lengths.
Now apply the same bank deformation and one-to-two-period transfer
as in case 6 in both directions.

## Replay

Locked Sage environment, assertions enabled, deterministic exact
arithmetic without timeout, solver or random choices. The second
script reruns the first. Both completed. Intermediate development
runs without propagation and without fan filtering are discarded
reconnaissance. An initial Python-float embedding failed at setup
and was replaced by exact root selection.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three_angle_six_arcs.py
