# Independent audit of the short permutation synthesis

20 December 2026. **Verdict valid**, with the exact computational inputs
identified below.

## Claim and hypotheses

I reviewed [the synthesis](../lemmas/pentagons-short-permutations.md).
For two genuine convex pentagons each having five distinct numerical
lengths, let C = max(100000,N), with N defined by the
[one-sign argument](../lemmas/pentagon-complement-cycle.md).
Every equality of two nonempty sums with at most C entries combined,
allowing repetition, must have equal numerical multisets. Under this
hypothesis any plane tiling implies the existence of a doubly periodic
tiling. Both may use reflections and partial contacts, and either may
omit a species. The two tilings need have no patches in common.

Equal labels across species refer to the same numerical length, even
when they have different side indices. Subtraction of multiplicities
gives the claimed rational-independence corollary. A longer dependence
can coexist with the hypothesis. No argument may assume that the
numerical rank equals the number of labels.

## Attempts to defeat the reductions

* **Omission.** The relevant passage of the [singleton source](../lemmas/pentagrid-pentagon-monohedral-filter.md#external-dependency)
  is its general external classification, as distinct from the local
  test of three angle words. There is also a direct check within this
  theorem. A singleton witness obeys the length tests through four combined entries of
  [aligned indices](../lemmas/bank-marks.md), by numbering its own
  five sides. Use that proof through the common hand conclusion with
  every tile of a single species. The counting, clean disk extraction
  and monotone index walks there use no second species. In the extracted
  witness a T has consecutive supplementary prototype corners by the
  monotone two-step walk. Such a T must occur since H = Ntiles + O(R)
  there. The half-turn pair across their common side therefore gives
  the centrally symmetric hexagon and its lattice tiling. This also
  treats the initial escape if the supplementary angles were already
  present. Thus the singleton inference here can be checked without
  independently rerunning the classification.
* **At most two shared lengths.** For ten formal generators, identifying
  the two occurrences of each shared length gives a quotient with
  independent formal labels. Every relation of size at most 20 already
  vanishes there by hypothesis. Conversely all these identifications
  occur as two-term relations. The formal dimensions are therefore
  10−s, 5 and 5, as required by the [short rank audit](short-sign-cutoff-metric.md).
  The earlier [coherent pair review](coherent-rank-eight.md#pentagons)
  covers the geometric step even though the component lemma still has
  a draft header. In the bounded, coherent witness one cannot have a
  one-T block by the three-term hypothesis. Its shared-length threshold
  is then three. Applying the formal consequence after excluding both
  singletons is legitimate.
* **Three shared lengths.** The gaps count corners. Each is positive
  and their sum is five. The only possible patterns have either one
  odd gap, which is 1, or three odd gaps with a single 3. Thus
  matching parities leave unequal gaps only when the two length-three
  paths use different endpoint pairs. In that case the middle labels of
  the two consecutive triples are precisely the two common adjacent
  labels. Name the first middle 1, the second 0 and the third shared
  label 4. Read the first triple as 014 and the second as 401.
  Independent relabeling of private sides gives 01456 and 01234.
  Equal indexed gaps allow independent reversal to put the three
  shared labels in the same cyclic order, then rotation aligns them.
  The [parity](bank-parities.md), [alignment](bank-marks.md) and
  [displaced triple](pentagon-bank-coherent.md) audits apply at 160,
  4 and 14 combined entries respectively. I checked the earlier
  correction in the displaced triple text. It now says six nontrivial
  blocks among 17. Replaying its independent checker confirmed the six
  supports and all 24 split maps.
* **Four and five shared lengths.** The first words 01235 and 01234
  in the two rows align with 01234 on every shared label. The remaining
  nonterminal words with four shared lengths are 01245, 01325, 01345,
  01352 and 01452. Their cutoffs are 160, 32, 32, 2000 and 160. The
  two five-shared interior words 01243 and 01342 use 160 and 100000.
  This exhausts the [seven reviewed rows](pentagon-bank-more.md).
  In particular their initial whole-edge escape uses only a separate
  [whole-edge witness](pentagons-distinct-whole.md) if one exists.
  The bounded witness used in the other branch comes from the stated
  component cutoffs. The final five-shared word 02413 uses
  [the complementary audit](zero-metric.md), including the correction
  terms for nonpermutation blocks, at 8192. The proofs require
  distinct lengths within a word, which survives all relabelings.

## Uniformity of the remaining cutoff

Reading AXBCD, YCABD as CDAXB, CABDY and numbering CDAXBY in order
gives 01234, 02415. Consecutive supplementary corners were excluded by
the singleton escape. The [one-sign periodicity audit](pentagon-bank-one.md)
uses the [cycle estimate](pentagon-complement-cycle.md) only through
the O(R) bound on the number of complete nonpermutation blocks.
It charges their ends and keeps interior joins on long banks. A bound
on their total length or on all contacts would be unjustified.

I tested dependence of N on the metric, in particular collapse of the
length of a cycle under normalization. The cycle tests concern fixed
words and a finite set of choices of rays and stars. A sequence of
unbounded maximum-to-cycle ratios has a subsequence with the same
choices and limiting normalized lengths and angles. At least one length
survives and all labels of the cycle vanish. On either polygon with
surviving labels a gap exceeding a half-turn prevents closure, while
equality forces collinearity of all surviving directions by projection.
These are exactly the weak alternatives used in the reviewed vanishing
test, including coincident directions. I replayed the independent
encoding. It rejected the 1565 incompatible pairs, the opposite-sign
query outside the excluded orbit, and the 637 vanishing choices.

Thus the trial integer h in that proof is bounded independently of
metric and can be found by increasing integer tests with real quantifier
elimination. The angle equations use products of unit directions
and finite winding counts as in [angular signatures](../lemmas/finite-angular-signatures.md).
If there are no passing cycles the first test is already negative.
Removing the common divisor of departure counts costs a factor at most
six. With H = 6h the stated N = 103000(1+6H) is absolute and computable.
The transfer of arbitrary source metrics to new polygons is unnecessary
for this use of the estimate.

## Independent finite coverage check

The [checker](pentagons-short-permutations.py) uses unordered pairs of
undirected edge sets of simple cycles. An edge set determines a simple
cycle up to reading direction and starting vertex. Taking the unordered
pair therefore implements the permitted symmetries, including when both
cycles coincide. All alphabet bijections are tried. This does not rely
on the prior overlap census.

For s = 3 fix the first word 01234, choose any three of its labels, add
56 and permute the second word. The 1200 inputs split as follows.

| Case | Count |
|---|---:|
| Aligned after identifying private slots | 200 |
| 01234 and 01526 | 400 |
| 01234 and 02516 | 200 |
| 03142 and 05126 | 200 |
| 01456 and 01234 | 200 |

For s = 4,5 generate all possible normalized second words in lexical
order and assign all relabeled edge-set pairs the first word reaching
them. Count the resulting names on the 120 permutations of 01235
or 01234 respectively. Rotation can move the sole missing first label
to 4 in the four-shared domain. Both rows agree exactly.

    01235  01245  01325  01345  01352  01452  02415
       10     20     20     10     40     10     10
    01234  01243  01342  02413
       10     50     50     10

All three checks completed in the repository lock with assertions
enabled, Python 3.12.16 and Z3 4.16.0 for the cycle test. The first
two use integer and set operations alone. No explicit seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/pentagons-short-permutations.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/pentagon-bank-coherent.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/pentagon-complement-cycle.py

## Defects, repairs and limits

No defect found in the synthesis and no repair required. This review
uses the cited prior component audits for the other finite searches
and gluings. The exact SMT checks still trust Z3 without standalone
UNSAT traces. I did not evaluate N, establish priority, verify any new
metric realization or decide cases with internal repetitions or short
nonpermutation identities.
