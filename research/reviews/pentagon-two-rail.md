# Independent review of the two-rail pentagon lemma

19 December 2026. **Verdict — valid.**

## Claim and hypotheses

I reviewed [the two-rail lemma](../lemmas/pentagon-two-rail.md).
In each of two genuine convex pentagons mark two nonconsecutive edges X
and call the remaining edges Y. A whole-edge plane witness must respect
the X/Y partition, and X contacts must preserve species. If at least one
species has three distinct Y lengths, the unmarked pair has a doubly
periodic tiling. The markings constrain just the witness. Reflected
placements are allowed, and a periodic tiling may omit a species.

I used the [imported monohedral theorem](../lemmas/pentagrid-pentagon-monohedral-filter.md)
only in the case where some species tiles alone. The dependency is the
general classification cited there, independent of the special angle
words considered in that file. Under the remaining assumption that neither
species tiles alone, both must occur in every plane limit. The limit
argument would apply even without the quantitative density estimate.

## Attacks on the limit and the row structure

I tried allowing a sparse set of exceptional vertices, including one
on each of an infinite set of distant seams. A full star has degree at
least three and nonconsecutive X rays, so the defect (Y-ray count minus
two) is nonnegative. Counting ends of shared Y sides gives three rays per
tile on average. Summing the genuine angles gives three vertices per two
tiles. A fixed-width boundary collar accounts for all discrepancies,
with O(R) tiles by area packing. The sum of defects is O(R), so fixed
radius neighborhoods of bad vertices cannot cover the inner square for
large R. After anchoring a tile within bounded distance of a clean disk
center, a bounded window has only finitely many labeled possibilities.
Indeed an interior path to each relevant tile can avoid vertices, and
its tile walk after erasing loops has bounded length by packing. Each
whole-edge step has finite choices, including both hands. Diagonal
extraction with increasing clean radii therefore gives an actual
defect-free tiling.

The formal straightness argument does not assume the seams are
Euclidean lines. At degree three the two Y rays enclose one formal
straight angle and two right angles on the two banks. At degree four
they enclose two right angles on each bank. In a finite disk bounded
by a simple edge cycle of length m, summing the face angle sums and
subtracting 2π per interior vertex gives (m−2)π by Euler's formula.
Hence a Y cycle, or a Y arc closed by one X chord, would have too
little exterior turn. A connected Y component is consequently a
proper simple line, since it is locally finite and two-regular.

A tile cannot return to a bank in a second interval. That would put
both its roof and its base on one Y line and give a forbidden chord.
Successive intervals on one bank share the intervening X side. At
its far end the two tiles use opposite continuations of the Y line,
since each uses the Y ray neighboring that X on its own side. Thus the
opposite intervals form a walk with no reversal, and a walk infinite in
both directions exhausts a line. Each row gives the entire strip between
its boundary lines. Its interior and its shared open X edges form a
connected open set closed relative to the complement of the two lines,
by the stars and local finiteness. Crossing a boundary moves to its
opposite side, so by separation the successive lines cannot revisit an
earlier line. Every edge neighbor is in this stack. A generic finite
path between tile interiors proves the required connectivity.

## Attacks on balancing

Even a simple row might wind repeatedly. For the n-step path between
X midpoints, each open step belongs to a distinct tile interior and its
endpoints are distinct except for the prescribed consecutive joins. Thus
the chord direction has a lift over the convex parameter domain s < t.
Along the path t = s + 1 each successive pair of step vectors interpolates
by positive combinations, so its angle change is the principal signed
turn. Moving instead by way of (0,n) fixes one endpoint at a time.
Segments meeting a disk of radius r about that endpoint number O(r²)
for r ≥ 1 and turn the chord by at most π each. All other contributions
sum in absolute value to O(n/r), since step lengths are bounded. This
gives O(n^(2/3)) uniformly, without bounding the winding by a constant.

For a separate sign check, direct all X sides from the lower bank to the
upper in the topological strip coordinates. Choose the row direction
so each next tile lies on the right of its entering X. Write u_i for
the directed X angles and v_i for step angles from X_i to X_(i+1).
Both u_i−v_i and u_(i+1)−v_i have representatives in (0,π) by strict
support at the two sides. With v_i lifted by principal turns, lift each
u using this interval. At the common X the two lifts agree, since the
v difference and the difference of the two representatives are both
strictly smaller than π in magnitude. Hence the principal X turns sum
to the path turn up to bounded endpoint errors. Traversing the lower
base in the positive boundary direction gives X turn π−α−β for base
angles α,β. An upper base gives its negative. Reversing the native hand
can only exchange α and β in this calculation. A zero value has the
[half-turn hexagon escape](../lemmas/pentagrid-pentagon-angular-reduction.md).
Otherwise the counts differ by O(n^(2/3)). In particular, if a length
occurs k times among the three Y sides, its count is kn/2 + O(n^(2/3))
among 3n/2 + O(n^(2/3)) seam edges. Cutting the interval at either
end costs O(1). The limiting proportion k/3 is identical on both banks.

## Attacks on propagation

With distinct Y lengths on both banks, equal bases would synchronize
all base intervals. The change to a roof following a base would place
both tips together, contradicting genuine angles at a full star. Such a
change is forced by uniform positive frequencies for both roles.
Consequently the row species alternate. With A below B and bases a,b,
the common roof edge c must carry the two tips at opposite endpoints.
The full decompositions in the two possible cases are

| Seam | Lower A | Upper B | Roof directions on both rows |
| --- | --- | --- | --- |
| b c a | (b c) (a) | (b) (c a) | up, down |
| a c b | (a) (c b) | (a c) (b) | down, up |

Each a belongs to one B roof and each b to one A roof, so these blocks
partition the line even at a reversal of block order. The same copying
rule holds with B below by exchanging the names. The integer indexing
is consistent across the stack because the row adjacency graph is a
line. A seam pairing consecutive tiles can have only the even or odd
starting positions. Both parities force opposite bits across every
consecutive pair. One parity permits varying bits but fixes all
pairings under a shift by two rows.

In either case the proposed shift preserves the labeled oriented
boundary cycle of each tile. The bit specifies the roof bank, and
the position in its roof block specifies which end of the roof has
c. Distinct roof lengths fix the hand even for equal X lengths.
The shift preserves the endpoints of every gluing in row coordinates.
A direct isometry on one tile therefore agrees with that on each
neighbor, since two distinct ordered endpoints determine a direct
isometry. The infinite orbit of a tile excludes any finite orbit and
any bounded orbit by packing. This supplies a nonzero translation,
exactly the hypothesis of the reviewed [one-period theorem](../lemmas/unrestricted-one-to-two-periods.md).

## Defects, repairs and limits

No mathematical defect or proof repair was necessary. The seam
proportions are asymptotic, as the error estimate above makes explicit.
I used the cited monohedral classification as an external theorem and
did not independently reproduce its exhaustive search. No new
computation enters this review. The proof leaves repeated Y lengths
on both species, changes of species across X, and pairs lacking the
specified whole-edge witness outside its scope.
