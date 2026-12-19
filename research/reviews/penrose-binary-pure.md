# Independent audit of integer replay and binary metric exclusions

18 December 2026. **Valid** for the [rank-three result](penrose_vertex_binary_rank_exact.md)
under the [previously reviewed hypotheses](penrose-vertex-binary-rank.md).
**Valid necessary tests** for the lower ranks. Exhaustion of the latter
is unresolved by this audit. The board, incidence, singleton escape and
propagation dependencies remain as in the earlier review. This is a
restricted Penrose expansion test.

## Rank and packing

I replayed the [integer code](penrose_vertex_binary_rank_exact.py).
The twelve before and after counts all match the
[rank table](../searches/penrose-vertex-binary-rank.md), with 360, 284
and 36 domain failures respectively and zero survivors. The code imports
modules including NumPy but uses only integer, symbolic rational and
combinatorial operations in this path. No fixed-width reduction enters.

* Each isolated thin corner takes 2H minus two or three thick angles.
  Summing and setting equal to 3H gives precisely the grouped test
  with right hand side 7H. The absolute bound 22 times 125 covers a
  digit of this test. Each thin coordinate is bounded by 625 on
  a dimension-three basis, hence the tests involving two thin slots
  and H have digit magnitudes at most 1875. Signed digits smaller
  in magnitude than 10000 suffice, since each successive residue of
  a zero sum must vanish. This argument concerns zero tests and does
  not require unique decoding of arbitrary signed expansions.
* In dimension four, failure of the full ring when the thin sum
  is identical implies a nonidentity among the seven required equations.
  All three signature types are included. The pivot formula preserves
  independence by retaining the distinct nonpivot coefficients.
  A last-only pivot forces H=0. The explicit checked bound on eight
  times the maximal coefficient covers every subsequent link of at
  most five slots, including repeats. Thus collisions among projections
  cannot change any needed equality.
* I checked the digit positions against opposite readings of the chord.
  In cyclic order the gained faces are 0 and 2. At the triangle one
  uses the end of 0 and beginning of 2. The remaining two plain
  quadrilateral positions have no dependency on the triangle's
  choice of plain face. The shared seams use the side before or
  after the central run and the next side outward on each face.
  Reversing the traversal subtracts one from a forward edge index.
  The independent byte masks intersect the same local tests as the
  [packed scalar recursion](../searches/penrose_vertex_binary_ring_exact.py).
* For packed rows with bound M, bit length b of 14M yields
  width ceil((b+1)/8) bytes. The guard G is at least 2^b, even
  when M=0. For d in {3,4}, the biased sum S ranges from 0 to
  2(d+2)M. Both G ± (S−(d+2)M) are in [0,2G), so even subtraction
  cannot borrow across digits. The high bit of the last little-endian
  byte survives in both exactly at equality. The fixture compares
  both algorithms for all twelve pairs, straight coordinate six,
  each permutation of (3,3,3,4,4), all 243 thin tuples over {4,5,6},
  and a zero lane, at five signed scales including a large integer
  and the change in width between 390 and 391. All passed.

## Lower ranks and erratum

The [earlier audit code](penrose_vertex_binary_low_rank.py) reconstructs
label-preserving cyclic maps by permutations, so reversal is included.
The two orbit comparisons correctly test coverage on the shared
inventories. The sampled differential includes the NumPy path and
is reconnaissance under §10. The live replay matched all twelve root
totals and samples. The script reads the exploratory directory only.
Even with --complete its interval and survivor counts depend on the
file contents and omit inline rejected rows. The [metrics reader](../searches/penrose_vertex_binary_metrics.py)
also relies on the advertised totals and valid generation. Neither
authenticates the exact run. Use clean scalar replay with assertions.

For a line with H fixed, a mixed equation a+bt=0 is either identical,
impossible or fixes t=−a/b. Normalizing b positive makes pair equality
exact. Intersecting both groups in mixed_events preserves all possible
points, with two unrestricted groups falling through to the generic
test. Radix 7M+1 covers all five-slot identities. A generic vector
represents a space contained in the kernel of its satisfied signatures
and sums. Hence testing properties on that entire kernel is safe,
even when the vector itself violates convexity. A rank-ten fixed-H
system has no free parameters. Its antisymmetric closure test is sound
because conjugation reverses the unit direction exponents. A nonzero
remainder modulo the cyclotomic polynomial prevents real closure.

For matching length words aligned by a cyclic map or reflection, two
agreeing endpoint angles of one side determine the adjacent sides
after choosing the same inward half-plane. In a strictly convex
pentagon the two newly determined vertices are distinct. Their
diagonal separates the fifth vertex from the aligned edge. The two
prescribed remaining radii give at most one circle intersection on
that side, proving congruence. This works also for unequal radii.
The production predicate restricts this to the exceptional side of
00001/00001. Both alignments are checked consistently across the
entire basis. The audit's more general predicate compares a particular
solution and every homogeneous fixed-H direction, equivalently.

**Erratum.** The [earlier review](penrose-vertex-binary-low-rank.md)
illustrates this with (30,114,58,58,1,30,−56,114,58,115,87).
The endpoint pairs (30,1) and (30,115) differ. Its own code correctly
prints open family. An applicable example is
(−40,166,−82,84,1,−40,−82,166,84,1,43).
This error affects the prose example only.

## Line closure

I checked [the Laurent solver](../searches/penrose_vertex_binary_metric_line.py).
A rank-two homogeneous kernel containing a positive H has some
angle independent of H. Inverting that two-column minor produces
H=1 and that angle equal to t. Intersecting strict angle intervals
therefore starts at (0,1). For common denominator D put
x=exp(iπt/D). Each exterior turn at angle a+bt has multiplier
ζ^(D(1−a)) x^(−Db), ζ=exp(iπ/D). All exponents are integral.
On the unit circle the Laurent involution is complex conjugation.
Closure of A+rB and C+rD' for a common real r forces both
antisymmetric products and AD'−CB to vanish, including zero
coefficients. Clearing monomials cannot remove a unit root. The
zero gcd case is conservatively retained. Otherwise the canonical
embedding and algebraic roots cover all common zeros. The allowed
arc has length at most π, so strict left and right imaginary-part
tests select it exactly, excluding both endpoints. Supplementary
escapes are removed only at their actual parameters or identically.
Direct substitution permits unconstrained ratios for two zero terms,
rejects one inconsistent equation, and requires positive, distinct
from one, equal ratios where forced.

Initially a missing label in 00000 could leave a Python integer zero
without a polynomial dictionary. The author changed both initializers
to ring zeros before batch checking. This would crash, never reject.
The 00001/00000 exploratory run had no angular survivors. The corrected
fixture passes a genuinely closing 00001/00000 line through two basis
choices. It tests a pentagon pair locally and claims no plane tiling.

### Independent checks of two early patterns

Normalize angles by π and read each 00001 polygon with side four
pointing right. Write E(s)=exp(iπs). The first four directions must
sum to the same real number in both species.

* For thick (1−t,6t−2,2t,2−4t,2−3t) and thin (3−5t,*,*,*,t)
  with the three middle entries any permutation of the thick middle
  entries, write x=E(t) and b,c for the first two permuted slopes.
  The sums are f=x−x^−5+x^−7−x^−3 and
  g=x^5−x^(5−b)+x^(5−b−c)−x. The fixture computes the monic gcd
  of x^15(g−f) and x^15(f(x)−f(1/x)) over the rationals for all
  six permutations. It is x^8(x²−1), impossible for 0<t<1.
* For thick (5/3−t,−4/3+2t,2/3,2/3,4/3−t) and thin
  (5/3−t,2−2t,−4/3+2t,2/3,t), strict bounds imply 2/3<t<1.
  Cancel their common first direction. The remaining equality is
  2E(−t)=E(3t−5/3)+E(t)(E(2/3)−1). Taking squared modulus after
  moving the last term to the left gives
  7−4√3 cos(π(2t+5/6))=1. But 2t+5/6 lies strictly between
  13/6 and 17/6, where the cosine is strictly less than √3/2.
  This includes the signature line of the erroneous example above.

These checks are restricted to the displayed patterns. No general
exhaustion follows. New pattern derivations await independent review.

## Replay

Pinned arisearch environment, assertions enabled, no seed or time limit.
The live directory changes as jobs finish. The other two commands
are independent of logs.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_rank_exact.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_binary_low_rank.py --live
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_binary_pure.py
~~~
