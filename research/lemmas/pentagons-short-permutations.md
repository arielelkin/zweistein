# A short length equality is necessary for two internally distinct pentagons

20 December 2026. [Synthesis reviewed](../reviews/pentagons-short-permutations.md). No priority claim or
particular metric. Uses the independent reviews of the linked results,
including their imported singleton classification and exact solver checks.

**Theorem.** There is an absolute computable positive integer C with the
following property. Let P,Q be genuine convex pentagons, each with five
different side lengths. Different species can share lengths in any order.
Suppose every equality of sums of two nonempty lists of their lengths
with at most C entries **combined**, repetitions allowed, is a permutation.
If the pair tiles the plane then it admits a doubly periodic tiling.
The statement allows all contacts, both hands and omission of either
tile in either tiling.

In particular the conclusion holds whenever the set of distinct numerical
lengths is linearly independent over the rationals. A length shared by
both pentagons is counted only once in that set.

**Proof.** Take C to be the larger of 100000 and the computable, unevaluated
integer N of [the one-sign argument](pentagon-complement-cycle.md).
If either species tiles alone use the [singleton classification and
periodic constructions](pentagrid-pentagon-monohedral-filter.md).
Let s be the number of lengths in common.

* For s at most two, use the [formal rank consequence](short-sign-cutoff.md#consequence-for-one-formally-free-pentagon)
  with combined cutoff 20. The quotient has one basis element per
  length since the relations in this range simply identify equal slots.
  Its dimension is 10−s and both species spans have dimension five.
  Under singleton exclusion the partner would need six or seven sides.
* For s = 3, record the three cyclic gaps between shared lengths on
  each pentagon, indexing a gap by its two end labels and taking the
  path avoiding the third label. If any gap differs in parity use
  [the three-shared test](bank-parities.md), with cutoff 160.
  Otherwise each list is a permutation of either (1,2,2) or (1,1,3)
  with the same type on both tiles. In the first type matching parities
  force all three gaps to coincide. When all gaps agree we can align
  the shared lengths, using [aligned indices](bank-marks.md), cutoff
  four. The remaining case consists of two consecutive triples with
  different middle labels. Label the common adjacent pair 0 and 1,
  with the third common label 4. In suitable hands and rotations the
  words are 01456 and 01234. Apply [the displaced triple](pentagon-bank-coherent.md),
  cutoff 14.
* For s = 4,5 normalize the first word to 01234. Among all independent
  cyclic shifts, reversals and species orders, renaming in the order
  of the first word and calling the other private length 5 if present,
  minimize the second word lexicographically. The table gives that
  word and the number of the 120 raw orders yielding it.

      s = 4     01235  01245  01325  01345  01352  01452  02415
                   10     20     20     10     40     10     10
      s = 5     01234  01243  01342  02413
                   10     50     50     10

  To reproduce the count, take every permutation of 01235 or 01234
  as second word, respectively. This suffices since the missing label
  on the first can be moved to 4. For each permutation compute the
  minimum over the two orders and ten readings of each word as above,
  then increment its column. Equivalently use the [overlap table](pentagon-five-distinct-overlaps.md)
  and its independent rotation check.

  The first column in each row uses [aligned indices](bank-marks.md).
  The remaining columns except the last in each row are exactly the
  [seven overlap cases](pentagon-bank-more.md), all with cutoff at
  most 100000. For 02415 apply [one sign](pentagon-bank-one.md) at
  cutoff N. For 02413 apply [the complementary case](zero-metric.md)
  at cutoff 8192.

The result gives no uniform exclusion when a length repeats within
a species, and allows exceptional short arithmetic relations to remain
undecided. No conversion of partial contacts to whole contacts is assumed.
