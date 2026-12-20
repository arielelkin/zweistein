# Independent review of one discrepant label on complementary pentagons

19 December 2026.

**Claim reviewed.** For two genuine convex pentagons with side words
01234 and 02413 on the same five distinct lengths, suppose every equality
of two nonempty length lists with repetitions and at most
N = 2^(10^7) terms combined is a permutation. Under either definition
of G in [the prior lemma](../lemmas/parity-five.md), if G contains a
singleton, the [claim](../lemmas/parity-five-one.md) is that existence
of any tiling implies existence of a doubly periodic tiling. The witness
may use either hand, partial contacts or a single species.

## Assumptions checked and attempted counterexamples

I used the cited periodic singleton result and the witness preparation
in the [two-label proof](parity-five.md). In the limiting-frequency
version, sparse odd vertices cannot hit all disks of any fixed radius
inside the squares. In a placement limit on expanding clean disks,
colliding native corners are a union of complete even groups since
corners of the finitely many local indexed copies persist. A disappearing
straight sector has no bit. This supplies evenness everywhere without
assuming any limiting frequency is preserved. The two effective tests
on the individual species have their sole agreements at A01 and B24.
Ordinary comparisons use the same cut r XOR 20 on both banks, because
the integrated medial bit stays constant on each positive overlap.
These facts survive reflection and require no periodic primitive.

### Boundary and approximation

I checked the sign deficit independently by counting physical stars.
Use F and H for full and half frequencies, and A and C for frequencies
of differing ordinary signs at between-sector rays and outside pairs,
respectively. Then 2F+H = 3 and the total native count is 5 per tile.
The sum of event counts is 1+A+H−C. Subtracting the sum of star lower
bounds 4F+3H−5 gives X = A−C. Even corner bits give the required event
parity at each star. In a complete block the bank-multiplied changes
equal two minus the end differences plus the interior differences.
A permutation block pays at least two by equality of the label
multisets, and any larger payment is at least four by cyclic parity.
Any other complete block can contribute at most two to A−C.
A cut or unbounded block can contribute adversely only at its ends.
The number of such blocks meeting the square is O(R), since each must
use a side in a fixed-width collar and each side belongs to one block.
Thus X+2D ≤ 2B. Complete nonpermutations consume more than N sides each
among five per tile, so B ≤ 5/N after taking limits. Arbitrarily many
joins on rare blocks cannot reverse this inequality.

I tested each deletion estimate with multiple incidences at a single
vertex and with both ends charged to the same join.

* For a bad star with k sectors and excess x ≥ 1, k ≤ x+4 ≤ 5x.
  Thus at most 10B sectors per tile are lost. Each of at most 4B
  exceptional mismatch ends per tile touches two incident sides.
  Excluding tiles with these incidences or a bad corner therefore costs
  at most 18B tiles per tile, hence at most 90B sector choices.
  An ordinary mismatch must have an interior join on each bank since
  a single side would force a whole match. If the starting signs agree
  a mixed permutation would pay at least three, so the first-join
  comparison must hold. An uncharged outside pair may lead to another
  outside pair even along an unbounded line.
* The arbitrary cuts and the comparison of mismatch ends with joins
  lose at most 2B before deleting bad stars, using rays as units.
  The implementation doubles both sides of the latter comparison,
  also within tolerance. For a fixed dart each exceptional mismatch
  end can appear at most once since the labels differ. Charges from
  opposite ends onto one half-fan use distinct outside occurrences,
  even if they have the same type. This gives the 4B allowance for
  first joins. The whole and nonwhole dart balances follow bounded
  individual sides. Each deleted sector costs at most four units in
  each of these rows, allowing for the doubled comparison.
* Retaining only swaps with all four incidences present leaves
  nonnegative residuals. A bad star can spoil at most k swaps by its
  k rays or, at a half-fan, k−1 rays and one outside pair. The residual
  join inequality loses at most 4B for nonpermutations, 40B for
  restoring discarded swaps and 40B for deleting bad incidences.
  A two-by-two swap contributes two ends and two joins even if their
  types coincide. Whole blocks contribute neither.

These bounds are below 200B ≤ 1000/N. All boundary estimates are
taken for a fixed metric before comparing the limiting error to N.

### Exact feasibility and support

The star angle equalities are filters evaluated at the actual angles.
No metric coefficients enter the tolerant linear program. In particular
the strict inequalities on positive support used later are absent here.
The largest row family has at most 2·4·8868 = 70944 inequalities
after splitting. Even doubling every other row, the families with sizes
10, 210, 20, 63, 40, 210, 210 and the normalization and aggregate
inequalities fit within 5000 rows. Nonnegativity is a variable domain.
A choice column uses just five positions, a swap column two ends and
two joins, and a star has at most four sectors. With multiplicities,
tolerance and slack columns, absolute entries are below 100.
After deleting dependent rows, a basic optimum exists by nonnegativity
and bounded objective below. Its basis dimension is below 100000,
each column norm below 2^15, and the integral right sides give any
positive optimum at least 2^(−1500000). Even the stated looser bound
2^(−2000000) exceeds 10^5/N. Thus zero is attained. This requires
neither a bound on the number of columns nor continuity of supports.

The exact solution may discard a species or all mismatches. Every
positive star position nevertheless occurs in a positive five-corner
choice by its own equality. The other four positions of that choice
are also positive, supplying witnesses for the endpoint and cycle
tests even after repeated pruning. Canonical reflection of a star
reverses both the sector order and its two darts, preserving the
neighbor associated to each named side. With first dart (j,+1),
the preceding sector abuts the side toward j+1. The next sector abuts
the side toward j−1. This agrees with the replay. A positive swap
needs positive counts of all its incident types by residual
nonnegativity. Finally 2F+H = 3 and five native sectors give
F₃−H₃ = 1 exactly, where the subscript counts native sectors.
No extra index coverage or mismatch hypothesis is needed.

## Independent finite verification

The [independent script](parity-five-one.py) uses the prior review's
map checks and adapts its star and frequency code. It imports no search
code. It verifies the 85 gluings and adds all pairs of nonconsecutive
centers in each native cycle. These ten pairs suffice by the
[four-face torus](../lemmas/pentagon-complementary-whole.md), whose
links require only the two triangle sums and the shared lengths.
The four affine relabelings fixing 3 act by multipliers ±1, ±2 around
3 modulo five. Multipliers ±2 exchange the species, so the starting
potential is then r XOR 8 before renaming and normalizing at zero.

For every representative the audit enumerates all strings on 20
oriented corners of lengths two and three for half-fans and three
and four for full stars, testing the event count before quotienting
by reflection and full rotations. The six pairs of star counts before
and after endpoint pruning agree with the lemma. The audit indexes
a tile side by its actual label, and retains the ordinary cut bit
in both mismatch and outside states. It composes two pairs of corner
relations to test closure around each supported sector, keeping the
first-join comparison from the exact choice equations. This is stronger
than the replay's separate endpoint and uncolored cycle tests, but
still necessary for each exact support. The independent count solver
uses the 15 distinct nontrivial cuts up to complement, allows zero
species and mismatch frequencies, and omits the redundant nonwhole
dart balances. Each excluded support core was rechecked on its own.

Both commands completed in the repository lock with Python 3.12.16
and Z3 4.16.0, assertions enabled, no explicit seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/parity-five-one.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/parity-five-one.py

Both angular solvers returned UNSAT on all six representatives.
In order 0, 2, 4, 6, 20, 28 the supplied replay used 2, 0, 3, 0,
11, 17 core exclusions and the independent audit used 2, 0, 1, 0,
10, 11. The number of cores has no bearing on the proof.

**Defects and repairs.** No defect requiring repair found.

**Remaining uncertainty.** Both encodings trust Z3 for UNSAT without
independent proof traces. Neither proves realizability of a formal
system, bounds the lengths of actual blocks, or treats G zero or
additional short nonpermutation relations.

**Verdict.** Valid under the stated assumptions.
