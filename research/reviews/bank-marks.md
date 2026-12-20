# Independent review of the aligned pentagon indices

19 December 2026. **Verdict — valid** for [bank marks](../lemmas/bank-marks.md).
This is an analytic review. I use the corner convention in that file.

## Claim and assumptions

Take two genuine convex pentagons. Give each a cyclic numbering of its
sides modulo five, allowing independent reversal and shift. Require that
equal lengths have equal indices, that one length never equals a sum of
two or three, and that equal two-term sums have the same index multiset.
The tests allow repetition. Existence of an unrestricted plane tiling
then implies existence of a doubly periodic one. The new tiling can omit
a species. It need not agree with the original witness on any large disk.

I checked the preliminary escape separately. At a side with supplementary
endpoint angles the half-turn construction flattens both endpoints, with
six convex corners left in opposite pairs. The
[hexagon argument](../lemmas/pentagrid-pentagon-angular-reduction.md)
therefore applies. Throughout the remaining checks neither species has
such an angle pair.

## Alignment and short blocks

I tried inconsistent alignments of three or more common lengths. For
lengths distinct within each word the union of the two undirected
adjacency graphs has a triangle whenever two common labels have different
cyclic distances. Distance one supplies the edge and distance two the
other two edges through a third, distinct label. Conversely aligned
indices give a homomorphism to a simple five-cycle, ruling out triangles.
For sufficiency, any two shared labels at equal distances in both words
can be aligned by a dihedral map. For ordered anchors 0 and 1 the
remaining slots have distance vectors (2,1), (2,2), (1,2). For anchors
0 and 2 they have (1,1), (2,1), (1,2). Thus every remaining shared
slot is forced. Zero or one anchor imposes no obstruction. The equivalence
does not say that the other length tests follow from triangle-freeness.

A potential problem with counting unequal rays is that matching indices
permit unequal lengths, and an unequal ray might only meet two partially
overlapping sides. At a comparison both native sides start at the point,
so their ray is at a simultaneous bank break, including a spoke at a T.
The two straight rays of a T are never compared. Conversely every finite
block end has one comparison. This uses the
[straight run decomposition](../lemmas/block-sign-variation.md), which
allows simultaneous breaks even along a longer collinear run.
A block with no interior T is a whole match and has equal indices.
A finite block with exactly one interior T violates the one-against-two
test. An infinite block has infinitely many interior T points by bounded
side length. Consequently the first T from each unequal end is a distinct
charge, at uniformly bounded distance. T points are interior to only
one block, regardless of how many other blocks end there.

For an independent check let E count excess native corners above three
at full vertices and above two at T points. With the notation of the
lemma and errors O(R) from the collar,

    2F + H = 3N,    E = 5N − 3F − 2H = (N − H)/2.

Also F − F3 ≤ E, giving F3 ≥ N up to the collar error. Since the chain
F3 ≤ M ≤ H holds with bounded charge distances, E = O(R). Full vertices
of higher valence, extra unequal rays, unequal spokes and unclaimed T
points are all sparse. Valence is bounded by the positive minimum angle.
Long blocks cannot hide in a disk avoiding these defects by a fixed
margin. After the nearest T to an end, every subsequent T except
possibly the one nearest the other end is unclaimed. Gaps and end
distances are bounded by a tile diameter. A two-T block with both ends
charged must be two against two by the one-against-three test. Unequal
ends and equality of index multisets force the reversed order, even
without equality of individual lengths in like slots.

For each fixed disk radius, the union of the corresponding enlarged
defect neighborhoods meets a large square in O(R) area. This gives
arbitrarily large clean disks. Relative placements at positive contacts
there have finitely many choices since the bank lengths and positions of
the contact within both lists determine the offset. A path from the
anchored tile to any tile in a fixed disk can be perturbed away from
vertices and shortened in the adjacency graph to avoid repeated tiles.
Packing bounds its length in a fixed enlargement. Consequently exact
patches stabilize on a subsequence for every fixed disk. This rules out
escape by a continuous slide, collapse of a short contact or survival of
a sparse exceptional line in the extracted witness. No recurrence or
positive frequency for either shape is needed.

## Hands, whole matches and indices

In this witness every nontrivial block has two unequal ends. A T spoke
is a whole match, since it is an equal comparison. At each full triple
the two equal rays likewise belong to whole matches. The two bank
indices of a swap are distinct neighbors of the common spoke index,
so their cyclic distance is two. A three-step walk connecting them
has to be monotone modulo five. Any reversal would give distance one.
The same monotonicity holds for the two-step walk at a T. Reading a
fan in one sense therefore gives a common hand for its native tiles.
The straight tile at a T is not counted in this reasoning. Instead the
two bank pairs are joined through the full triples and each bank through
its spoke, connecting all four tiles. This suffices even for a partial
contact in the middle of a swap. Positive-contact connectivity gives a
global hand.

Each noncentral corner meets exactly one side in a swap. Such a side
joins one outer triple corner and one native T corner. Hence a tile has
an odd number of centers, at least one. There are F3 = N + O(R) centers
in all, so the second extraction removing extra centers is justified
by the same disk argument. With a single center j the four remaining
corners form a path, whose unique perfect matching gives swap sides
j−1 and j+2.

I tested a C-C gluing with different centers. On either tile, side k
goes from corner k−1 to k, and if C then the center is one of these
two endpoints. Since both tiles have the same hand, the whole match
identifies k−1 with k in each direction. Different center indices would
put both centers at one endpoint, forbidden at a full triple. Equal
indices put them at opposite endpoints as required. More generally
each end of a whole match is full exactly when one of the two corners
is central there. At a D-D match neither end can be full, and at a
C-D match only one end can be full. At a T the two native corners
are consecutive in index and supplementary, forcing different species.
If both C sides had D mates then the two adjacent T corners would
force both endpoints of D to be outer. A single whole mate could not
supply two central corners. Thus each tile has a C-C mate.

## Audit of the compact surfaces

For a triple t at index j, let L(t), M(t), R(t) denote its *faces*,
and let p(t) be the proposed opposite triple. Traversing one bank from
t to p(t) gives the following corner sequence, writing face and corner
as an ordered pair.

    (L(t), j−1) → (L(t), j−2) = (R(p(t)), j+2) → (R(p(t)), j+1)

Both steps traverse the sides backward. The middle equality comes from
the whole spoke j−2 with reversed boundary orientation. The other bank
is the same formula starting at p(t), traversed in reverse. This checks
the order of endpoints as well as equality of total lengths. It remains
to verify the intervening identifications and sums.

* **Equal flanks.** The opposite triples are ABA and BAB by the mixed
  T condition and the exclusion of three same-species consecutive angles
  summing to 2π. All three whole sides are witnessed mixed lengths.
  Pair the two faces on these sides. The links of the centers each
  take both outer corners of the other face. The two banks use A then
  B and B then A in the displayed convention. Their totals agree by
  the original swap. Each end of D supplies one of its witnessed half
  sums. A face occurring twice at a triple contributes distinct corners.
* **D-D, unequal flanks.** On D both tiles have center index j = k+2
  for side k. Reversal gives both mixed half sums. Subtracting these
  from the two pentagon angle totals leaves 4π for the six other
  angles. Hence either chosen triple and its species complement both
  give 2π. In the two-bit construction write c for toggling copy and
  s for toggling species. The flank maps l,r in either order are c,s.
  The spoke map is s and p = c on centers. The identity
  s l = r c verifies the displayed middle equality for all four
  triples, including the opposite orientation of the chosen word.
  For each swap the copy toggle preserves the two species in the bank
  formula, so bank totals agree. Only D and the chosen mixed flank
  need a shared length.
* **C-D only on D, unequal flanks.** The D endpoints are one T and
  one outer, forcing the same split at the two corners adjacent to
  the center. Thus each center has one mixed C-D and one monochrome
  C-C. In the normalized AAB triple at 0, side 1 leads to B centered
  at 3. B corners 1 and 0 are outer and T respectively. Its swaps
  force 2 to be T and 4 outer. This gives ABB at 3, with shared
  lengths 1 and 3. In the four-face map, putting h = 1−i, the complete
  lists of triple links and of bank joints are

      center      triple corners             joint from this triple
      A_i         A_h 4, A_i 0, B_i 1        A_h 3 = B_h 2
      B_i         A_i 2, B_i 3, B_h 4        A_i 1 = B_i 0

  Both joints are witnessed half sums. Each row for i = 0,1 has
  identical bank lengths in its two instances. Whole sides 0 on A
  and 4 on B toggle the copy and sides 1,3 toggle species only.
  These matches give precisely the endpoints shown.

In the first two maps every face appears once in each position L,M,R,
so its three triple corners and its two bank corners are used once.
The last table gives the same incidence check directly. The flanks close
each triple link with the bank identification, and no internal bank
point is identified to a triple. At a bank break its two native sectors
are already joined by a spoke into a half-disk. The facing half-disk
comes either from a side interior or from another such fan. Subdivision
at the union of the break sets thus gives a single circular link at
every vertex, with angle 2π. Each positive segment has exactly one mate
with reversed orientation.

These checks give compact oriented boundaryless flat surfaces. Any
component is complete. Its simply connected complete flat cover is
Euclidean, and each lifted polygon develops by a rigid motion even if
the quotient identifies two of its corners. This prevents a repeated
face at a quotient vertex from causing overlap in the plane. The deck
group acts freely by direct isometries, hence by translations. Proper
discontinuity and compact quotient give a rank-two lattice.

## Defects, repairs and limits

No mathematical defect found. No repair required. The argument does
not infer a clean witness by merely deleting defects, require equal
lengths at every like index, or impose a hand on the initial tiling.
The extra details above check the proof under its stated assumptions.
No specific metric pair is asserted. Unaligned cycles and failures of
the two short sum tests remain outside this conclusion.
