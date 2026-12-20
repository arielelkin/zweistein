# Four private sides and the numerical length count

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-palette.md).
No priority or new example claim.

## Four private indexed sides

Suppose a whole-edge plane tiling by a convex pentagon P and another
convex polygon Q uses P syndetically (every sufficiently large disk
meets P). Assume that four consecutive sides of each indexed P always
meet the identical indexed side of another P. Both hands are allowed.
Then the unmarked pair has a tiling with a nonzero translation, hence
a [doubly periodic alternative](unrestricted-one-to-two-periods.md).
In particular, four distinct lengths each occurring only once among
all the side slots suffice. For a pentagon partner one may drop the
syndetic assumption by [compactness](two-type-uniform-density.md)
and [singleton classification](pentagrid-pentagon-monohedral-filter.md).

Write the cyclic angles as A,B,C,D,E, also naming the corners, so
EA is the uncontrolled side. Suppose no consecutive pair sums to π,
since otherwise P tiles periodically by the
[half-turn construction](pentagrid-pentagon-angular-reduction.md).
At each vertex, read the P corners as walks in the path

    0 --A-- 1 --B-- 2 --C-- 3 --D-- 4 --E-- 0

with the two zeros identified. The labels 1 through 4 are the
controlled sides in order. Separate at all uncontrolled contacts,
so an open string begins and ends at 0. If there are no breaks,
the walk is already closed. Such a walk can never cover all five
angles, whose sum is 3π. It is therefore a closed walk in a tree,
visiting each used corner an even number of times. It uses at most
two adjacent angles, since three consecutive ones sum to more than
π. In particular at a vertex of C there is no break, since from 0
one needs at least three angles to include C.

Each controlled contact is either reflection across its line or a
half-turn about its midpoint. The latter requires the two angles at
its ends to have sum less than π, by the doubled count at either
end. Call such a pair small. Two small pairs cannot be disjoint by
the angle sum, so there are at most two, and if two they are adjacent.
If at most one controlled pair is small, three prescribed reflections
give a period by [the prescribed-neighbor theorem](three-forced-neighbors.md).

Use the following observation. Any one corner H that never occurs
at a broken walk has angle at most π/2. If larger, the full vertex
must use H exactly twice and exactly one adjacent angle J at least
four times, since 2H+2J=2π is excluded. Thus J ≤ (π−H)/2, and
only one of the two neighbors can qualify since three consecutive
angles sum to more than π. Counting in growing squares would require
at least twice as many J occurrences as H up to O(R) boundary error.
Their counts are equal up to O(R), and quadratic by syndeticity.
Here and below the boundary errors follow from bounded diameters
and positive tile areas.

If AB and BC are small (or the reversed case), CD and DE are forced
mirrors. They make D at most π/2, since their two images of P are
distinct and meet the original at D and the mirror group around D
cannot have a mirror through the interior. Explicitly, reflecting
one mirror in the other already gives a line strictly inside the
sector if its angle exceeds π/2. Every product of the prescribed
reflections gives an indexed placement by iteration, so a nonidentity
mirror through the interior contradicts disjointness and uniqueness
of the placement index per occurrence. Now C ≤ π/2 by the observation.
Hence AB being small contradicts the total 3π.

If BC and CD are small, AB and DE are forced mirrors. No walk at
B or D can break, since a broken walk containing B would have to
include A as well, and similarly for D and E. Thus B,C,D are each
at most π/2, with at least one strict inequality. Hence A+E>3π/2.
The two mirror lines intersect beyond A and E, forming a sector
containing P of angle A+E−π>π/2. Indeed the triangle cut off by EA
on its exterior side has base angles π−A and π−E. The open segment
AE spans the sector from one bounding ray to the other, so an
intermediate mirror through the apex cuts the interior of P. As
above, reflecting one bounding mirror in the other produces such
a line, impossible. This exhausts the small pairs.

## Numerical palette

For two pentagons use q for the number of distinct numerical side
lengths in the two words combined. No rational independence is
assumed. If q ≥ 8, a whole-edge plane witness implies a doubly
periodic alternative. Indeed discard singleton cases first. At
least one length must be shared, by connectedness across edges.
If only one is shared and it occurs just once in a five-distinct
word, use the four-private theorem. This covers all one-shared cases
with q ≥ 8, since at least one word has five distinct letters. In
the remaining case both words have five distinct letters and share
two. Each has three private letters, among them two nonconsecutive
ones. Choose these as X on each species and apply
[the monochrome row theorem](pentagon-two-rail.md).

## Census with q at least five

The [exact enumeration](../searches/pentagon-rail-palette.py)
gives the [table and residual words](../certificates/pentagon-rail-palette.txt).
The following replay uses only integer comparisons and finite sets in
the pinned Python environment, without a solver, seed or time limit.
The run completed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-rail-palette.py

The words consist of the two consecutive sets of five slots. Generate
all set partitions into at least five letters by introducing letters
in first-occurrence order. Retain the lexicographically least such
encoding under independent rotations and reflections and exchange of
species. After discarding disjoint words and the four-private case,
try every pair of independent two-side X selections on the two cycles.
Require all X letters distinct from all Y letters across both words.
Scan the two starting slots in lexicographic order on the canonical
word pair, testing the categories below in order at each selection.
Record the first success. Other selections can also work.

* **Distinct.** The three Y lengths in each word are distinct.
  Apply the [distinct rail theorem](pentagon-rail-distinct.md).
* **Monochrome.** The X sets are disjoint between words and one
  species has three distinct Y lengths. Apply the monochrome row
  theorem linked above.
* **Tip.** The Y sets are disjoint between words and one species
  has three distinct Y lengths. Use the same row limit as in the
  monochrome theorem, before using any X restriction. Each roof
  tip has a trivalent star. On that species the two roof edges
  can only meet identical roof edges of its own species, with tips
  at opposite ends by the trivalent star description. Thus the
  tip and its two flanking corners sum to 2π, giving consecutive
  supplementary base angles.

Finally the **triple** test labels a corner with consecutive lengths
x,y as available if for some z both x,z and z,y occur as unordered
consecutive pairs. Repetition and loops are allowed. Every trivalent
corner must be available. In a square with F tile centroids and side
R the angle sum gives 3F/2 + O(R) vertices, and the total valence
is 5F + O(R). Thus at least F + O(R) are trivalent, requiring at
least 3F + O(R) available corners. If both species have at most
three and one has strictly fewer, syndeticity contradicts this
bound.

Only 13 of the 67 patterns with q=7 escape this list. Each has a
word with one adjacent repeat and no other repetition. Among pairs
with five distinct lengths on **each** pentagon exactly two escape
the tests, 01234 paired with 02413 or 02415. These are counts of
equality patterns only. Escaping a test does not imply tileability.
The hypotheses concern a single whole-edge witness and impose no
conclusion on tileability involving only partial-edge witnesses.
