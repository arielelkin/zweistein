# Matched triples and supplementary spokes for complementary pentagons

19 December 2026. [Independent review](../reviews/zero-g.md) passed. No new metric
or priority claim.

Take genuine convex pentagons P,Q with side words 01234, 02413. Let
equal digits specify equal lengths, with five rationally independent
lengths. Use any plane tiling by the two shapes with arbitrary contacts
and hands. In growing squares take common subsequential limits of all
frequencies below, per tile. The fixed metric gives the needed bounds by
packing, positive minimum angle and bounded side lengths.

**Claim.** Unless the pair admits a doubly periodic tiling, put

* Z equal to the frequency of full triples with three matched rays,
* L equal to the frequency of two-corner T's with a matched spoke
  and distinct outside labels.

Then

    1/6 ≤ Z ≤ 2/3,       Z + L ≥ 1.

In particular L ≥ 1/3. Every T counted by L is mixed. The bounds apply
when the discrepancy space in [the parity test](parity-five.md) vanishes.
They need no bound on valence across different metrics or on the sizes
of actual blocks.

## Accounting

Exclude consecutive supplementary angles by the
[periodic singleton](pentagrid-pentagon-angular-reduction.md). Use the
[bank convention](pentagon-fault-budget.md). At a full vertex of k native
sectors count the d mismatches between neighboring sectors on its k rays.
At a T count them on the k−1 rays between sectors, treating the two
outside labels separately. Equal starts force whole matches. Every
finite block with mismatches is a permutation on its two banks, with
at least two sides on each and two mismatched ends. A **swap** has
exactly two on each, in reverse order. Thus every swap uses two T's
with distinct outside labels.

Write H for all T's, M for all mismatched ends, and C for T's with
distinct outside labels. Put D = H−M. Each finite mismatched block
has at least one internal change of label on each bank, so

    M ≤ C ≤ H.

Moreover the mismatched ends on blocks other than swaps have
frequency at most D, since each such complete block has at least
four internal T's for two ends. As in [the fourth shared side](pentagon-bank-one.md),
cut or unbounded blocks cost only O(R) ends in a square of side R.
All their internal T's can be retained in the upper bounds.

Use these frequencies and sums.

    S    full triples with d = 1 (simple triples)
    B    full triples with d ≥ 2
    W    sum of d−1 on the B triples
    Q₄   all full vertices of degree ≥ 4
    K    sum of k−4 on these vertices
    J    sum of k−2 on T's
    U    two-corner T's with d = 1
    V    two-corner T's with d = 0 and identical outside labels
    R₀   sum of d on full vertices of degree ≥ 4 and T's with k ≥ 3

Total sector count 5 and angle sum 3π per tile give

    H + 2Q₄ + 2K + 2J = 1,
    Z + S + B = 1 + K + J.

Indeed two times the full count plus H is 3. Substitution in
M = S+B+W+U+R₀ gives

    Z = D + W + U + R₀ + 2Q₄ + 3K + 3J.                     (1)

Since C ≤ L+U+J, subtract M to obtain Z+L ≥ 1. Each L spoke joins
different species. A same-species match would repeat a corner and
give identical outside labels, or give supplementary adjacent corners.

## The upper bound on Z

Use the [complementary triangle argument](pentagon-complementary-whole.md)
locally at each fully matched triple. A P center i has rays i−1,i,i+1
and P sectors on either side of i, and a Q center uses steps of two.
Centers within one species are confined to two consecutive slots since
nonconsecutive ones give a four-face torus. Thus if the proportions
are r,s, then the total P-center frequency is ≤ r by the common P
corner, and analogously for Q.

Number each corner just before its outgoing side, from 0 to 4 on P
and 5 to 9 on Q. Use F and T followed by the corner numbers for
angle sums 2π and π respectively. Positive centers at the same name
on both species are impossible. At name 0 they give F018 and F356,
hence F2479 by the total angle sums. These three equations give
one of [the checked cells](parity-five.md). Here is a direct check
independent of that list. Use two abstract copies of each face with a choice of endpoint
identification on each side. At label 0 pair the two P sides by half-turn and the
two Q sides by half-turn. At labels 1,4 pair P to Q with P corners
1,0 respectively meeting Q corner 8, both Q sides incident there
meeting the P's that form a triangle on side 0. Likewise at 2,3
use the Q corners 6,5 meeting P corner 3. The four remaining
corners per species form two four-corner links, each
with sectors 2,4,7,9. More explicitly number P copies and Q copies
by 0,1 within each species, pair P copy i with Q copy i at labels
1 and 2, and with Q copy 1−i at labels 4 and 3. The unused links
then give F2479. The [flat development](bank-parities.md) gives
a periodic tiling. Rotating names covers the other centers.

Write xᵢ and yᵢ for P and Q center frequencies, respectively.
At every label i, all flank occurrences

    fᵢ = xᵢ₋₁ + xᵢ₊₁ + yᵢ₋₂ + yᵢ₊₂

require separate mixed whole edges up to zero limiting frequencies.
Within one species only one of the two indicated centers can occur,
and it requires a specified indexed endpoint of the mixed edge.
Across species, a P triangle and a Q triangle cannot occupy opposite
ends of one mixed edge. For example at mixed label 0 in a P triangle
centered at 1 the corners are 01 and 02 in side-pair notation.
At the other end they are 04 and 03, so any matched triple requires
the third corner 34, which gives another P triangle. Relabeling
covers every case. A center at i consumes two same-species side
incidences there, and each side has two endpoints. Thus

    fᵢ + xᵢ ≤ r,     fᵢ + yᵢ ≤ s.

If each species has at most one center then Z ≤ min(r,s) whenever
both occur, since two different centers of opposite species have
a common flank. A lone center also satisfies this bound. Otherwise
exchange and relabel to take P centers 0,1. If there are no Q centers,
then Z ≤ min(r,2s) ≤ 2/3. If Q has one center, it is 2,3 or 4, so
has a flank at 0 or 1. There Z ≤ r, and each xᵢ plus the one positive
y-term is at most s by the common flank. Hence Z ≤ 2s too. If Q has
two centers they must be 2,4. Use

    x₀+x₁+y₂ ≤ r,     x₀+x₁+y₄ ≤ r,
    y₂+y₄+x₁ ≤ s,     y₂+y₄+x₀ ≤ s

at names 0,1,2,4, giving 3Z ≤ 2 as claimed.

## Swaps and mirrors

Call a matched ray a mirror when it joins two copies of the very
same indexed corner along the same incident side. Its opposite
endpoint on that whole side is another mirror.

A simple triple traces a three-step walk on the complete graph of
labels. The two outer labels are the two starting sides at its
mismatch. The first and last steps are determined by those sides'
corner indices, and the middle step must connect the two intermediate
labels. Equal intermediate labels are impossible. Mirrors occur
exactly at immediate reversals of steps.

Consider a swap with both internal T's counted by L. Take the
swapped labels to be 2,3. This normalization works for any pair
by multiplying modulo five by a unit and adding a constant, allowing
species exchange. The spoke of an L join is a third label. It cannot
be 0, which would use two Q corners. Thus the two joins can only
be T47 (spoke 4) and T29 (spoke 1).

* Two T47 joins force the walk 3,2,0,2 at any simple endpoint.
  Indeed P side 3 runs from corner 4 to 3, and Q side 2 from
  corner 7 to 6. This is F366 and its unique mirror uses Q
  side 0. Likewise two T29 joins give F355 using Q side 0,
  by the label reflection exchanging 2 and 3.
* One T of each kind has a P-P endpoint with sectors at corner 3,
  admitting the simple triple F333. Its Q-Q endpoint has corners
  5,6 with the two incoming labels 3,2 and remaining labels 0,0.
  It cannot be simple. It cannot be a two-corner T either, since
  5,6 are adjacent.

Call a simple triple on a swap with two identical L joins special.
Its mirror cannot have another special triple at its opposite end.
Indeed a special triple with mirror at Q corner 6 on side 0 must be
the displayed F366 case. The relabelings act freely and transitively
on the 20 choices of a species, a mirror side and one of its endpoints,
since an ordered pair of distinct names determines a unique affine
relabeling modulo five. The opposite mirror would require F355.
But F366, F355 imply equality of angles 5,6 and F356. Using T47
and T29 and the two polygon sums gives F018 as well, the periodic
case already excluded.

## Counting the remaining mirrors

Let A count special triples and N count the other simple triples.
Let I count mirror incidences at those N triples. The distinct mirror
mates of the A triples lie among these I incidences or outside the
simple triples. Fully matched triples have no mirrors. The B triples
each allow at most one. Among two-corner T's only the V vertices
can carry one. A k-corner T with k ≥ 3 allows at most k−1 ≤ 2(k−2).
Hence

    S = A+N ≤ N+I + B + 4Q₄ + K + V + 2J.                    (2)

To estimate N+I count a simple endpoint by one plus its number of
mirrors, at most three. The non-swap blocks cost at most 3D.
Divide the swaps into the following cases.

* With exactly one L join the cost is at most five. A cost of
  six would require two simple endpoints with two mirrors each,
  so all three steps of each walk use the pair of swapped labels.
  The two outside sides of the L join then belong to the same
  species, as the corner between those labels is unique.
  This contradicts mixedness.
* With no L joins the cost is at most six. Taken together these
  two cases cost at most 5(U+J), since every non-L join on a swap
  uses a T counted by U or of size at least three.
* Identical L joins contribute nothing. Distinct L joins cost
  at most three, charged to the Q-Q endpoint in the normalization
  above. It must be a B vertex, a high full vertex, or a T with
  at least three sectors. It uses a mismatch there. No B vertex
  can receive two such charges. Each would need two adjacent
  corners on one species with the common side label pointing
  **away** from the mismatch at both corners. Two charged rays
  in a triple share a sector, so the two other sectors must use
  the two different corners neighboring that sector on its
  polygon. Three consecutive angles cannot sum to 2π in our case.
  Thus these swaps cost at most 3(B+R₀).

All mirror transfers and swap counts have bounded range. Therefore

    N + I ≤ 3D + 5(U+J) + 3(B+R₀).

Use (2), S = 1+K+J−Z−B and V ≤ H−M = D to obtain

    1−Z ≤ 3D + V + 5U + 6J + 5B + 3R₀ + 4Q₄ ≤ 5Z,

using B ≤ W and (1). This proves the lower bound.

## Scope

No parity or angular-rank hypothesis was used. The result gives no
periodic construction when both kinds of positive incidence persist
within the stated bounds. Preliminary solver probes for the case
Z = 0 are discarded. The argument above is independent of them.
