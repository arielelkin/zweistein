# Fresh hostile review of the Cairo charge argument and resonant seam

18 December 2026. **Verdict valid.** The
[charge theorem](../lemmas/bank-basis-cairo.md) excludes tilings by the
specified rank-four Cairo pentagon and any genuine convex n-gon with
n at least six, joint rank at least nine and neither species able to
tile alone. Its hypotheses hold for the
[resonant seam](../searches/cairo-resonant-seam.md), so neither the
infinite seam packing nor either local contact can occur in a plane
tiling of that pair.

## All partner angles and lengths

Write the A corners as `a=(x,x)`, `b=(x,y)`, `c=(y,w)`,
`d=(w,z)`, `e=(z,x)`, with c and e right and the others 120
degrees. The only A-to-A supplementary pairs are the right
corners. Every matched A-to-B side uses an unmarked B slot by
independence. A bank with no unmarked side uses only the independent
labels, so coincident endpoints force its length multisets to be
identical. This part of the proof does not require the unmarked
B slots to have distinct lengths.

The cost summation is `3Σk−10F−5H` after canceling the
unequal-ray charges against block ends, using one increment at
each T. The weighted A corners sum to zero. A B tile adds
(-2(n-5)) to the incidence and angle part and (2(n-b'))
in credits, for total `2(5−b') ≤ 0`. Collar errors are
linear in window size. A B-to-B match with an unmarked participant
contributes at least one unit per end. If a pure B zero-mismatch
trivalent star had no unmarked side, its closed length walk of
three steps would lie in the cycle or paths of marked B slots,
which contain no triangle or loop.

For a mixed trivalent full star with (j) copies of (d), the
deficit before credits is at most (1+2j/3-m). At (m=0),
the two A-to-B matches give a total of at least (4/3,2,8/3)
for (j=0,1,2), respectively. At (m=1) at least one of
those rays still matches. Its credit of (2/3) or (4/3)
covers the only possible positive deficits for (j=1,2).
At (m=2) only (j=2) can be short, by (1/3). A matching
A-to-B ray covers it, or both A-to-B rays fail and request
(1/6) each. A full star with four or more sectors has
baseline `3k−10 ≥ 2` and at most two (d)'s.

In an A-only trivalent star all corners are 120 degrees. If both
a (d) and a different corner occur, two mismatches separate
the incompatible length alphabets ({w,z}) and ({x,y}).
If all three are (d), the number of unlike rays is odd. The
case of one unlike ray requires two units there. In a T with three
or more native sectors at most one (d) occurs, and its weight
leaves at least (3-2/3>2). For two native sectors on the
same bank, the minimum mixed residual is (1/3) for (d)
and (2/3) for a right corner, as stated. The exposition omits
the (a,b) subcase in this list. Each has an (x) or (y)
spoke, so a mismatch earns one unit and a match earns one credit.
Either leaves at least (4/3) once its corner weight is deducted.
No downstream bound needs more. A T reached along (w) or (z)
from (d) has an A right corner with an (x) or (y) spoke.
If the next tile on the bank is B, the residual there is at least
one, also for higher valence.

## Simultaneous demands on the same block

The three end requests are mutually exclusive at any given ray
end and cost 2, 1 or (1/6). A 2-request starts both banks at
(d), with first lengths (w,z). A 1-request starts both banks
at right corners on (x,y). A (1/6)-request starts one bank
at (d) on an A-to-B mismatch.

* With no unmarked B, the only smaller sizes than (t=6) have
  (t=2,4). A two-by-two swap with a 2-request consists entirely
  of A and has a (c,e) T on each bank. Both spokes mismatch.
  Their star residuals and the two separate auxiliary requests
  supply four units. An auxiliary end cannot occur on a two-by-two
  swap of its own since both (x,y) then finish at 120 degrees
  opposite A. A two-by-two swap bearing a (1/6)-request has
  one A and one B corner on each bank and therefore at least
  (1/3) at each T.
* With no unmarked B and (t=4), the baseline two units pay
  two auxiliary requests or any smaller combination absent a
  2-request. A 2-request forces (w,z) on each three-side bank.
  On each bank a B second side supplies a unit at the first T.
  For an A second side an equal spoke would repeat the first
  right corner and the first side's length, bringing its far
  end back to (d). The third side would then have the other of
  (w,z) and only endpoints at 90 or 120, so it cannot make a T
  with (d). Thus the first T also supplies its unit here.
* With one unmarked B, its two credits cancel the end deductions
  and leave (t). At (t=3) the only deficit is two 2-requests.
  Those force both ends of each bank to be A, so the sole
  unmarked side is the middle side on the longer bank and the
  first T there pays one. At (t=2) with a 2-request, if one
  bank has just one side its far right corner on (w) or (z)
  rules out every request at the other end. Otherwise an
  unmarked B is a second side, its first T pays at least one,
  and the other end has at most a (1/6)-request. At (t=1)
  a 2-request leaves B and an A right corner at the far end
  and obtains one unit at its T. If there is a 1-request but
  no 2-request, both first sides are A and the next side on the
  longer bank is B. The short A side's far endpoint is (a)
  or (b), so no far end request applies. Two (1/6)-requests
  without either higher request need only (1/3).
* Two or more unmarked B sides give at least (t+2), which
  pays two maximal requests except possibly at (t=1).
  There the one-side bank cannot start and end at (d).
  The remaining combined request is at most three units.

A T uses its star residual only on its straight-line block.
Its auxiliary request, when present, occurs on a different
line and spends that line's block balance.
A block that issues auxiliary requests has a (w,z) mismatch
and cannot receive an auxiliary request at either end. Every
transfer has bounded geometric range. Long blocks spend only
the nearest three increments at either finite end and leave
every deeper T increment. This applies to rays and entire lines
as well. The resulting O(R) bound on deep T's gives arbitrarily
large deep-T-free disks by averaging. A block with over six
interior T's has a deep T within bounded distance of every point
of the block, since consecutive breakpoints are at most a tile
diameter apart. The reviewed contact-limit argument preserves a
uniform block bound at any positive contact. Thus every closed
additive length assignment has bounded increments and the cited
area obstruction applies to the space of dimension at least
`q−4 ≥ 5`.

## The explicit seam and its two finite contacts

The field (F) of the pentagon lengths has independent basis
`1, √3, √5, √15`, and contains all four A lengths
and (L). The fifth root (t) has degree five even over
`ℚ(ζ₄₈, √5)` by the tower law and the
power-of-two degree of this field. The (t^3) coefficient of
a dependence modulo (F) on (h,l,m,n,p) is the displayed
rational-linear relation on `1, √2, √6`; its coefficients
on (h,l,p) all vanish. The (t,t^2) coefficients then force
the rest to vanish. Consequently the joint rank is nine and
the bank offsets occupy the disjoint cosets (F,t+F).

The pentagon's right-angle arms are pairwise distinct, so the
private-arm singleton obstruction applies. For the octagon
the counting contradiction compares `8N ≥ 3F'+2H+O(R)`
with `3F'+2H ≥ (3/2)(2F'+H) = 9N+O(R)`.
The octagon therefore cannot tile alone even with partial contacts.

The [independent geometry check](cairo_resonant_seam_independent.py)
constructs the polygons from cyclotomic unit directions, solves
for the two unknown B lengths by vector closure and tests
separating projections. Equalities are tested in the quotient by
`t^5−2` over `ℚ(ζ₂₄₀)`. The sign tests use enclosing
128-bit balls at the specified embedding. The finite domain is all
supporting-edge tests for the two polygons, the four directed A
bases against B at both ends of a cell, and the two finite contact
triples. Every nonconsecutive A and B pair on a
bank is separated by longitudinal projection since the A overhang
is shorter than the intervening B base. The same holds for
nonconsecutive A pairs. Opposite banks have disjoint interior
half-planes. The complementary angles at the joints and the
absence of common breakpoints give local coverage along the
entire line. The outer boundaries of both banks remain exposed.

The sample's exception sets have arbitrarily large gaps and are
infinite in both directions. Any translation parallel to the
seam preserving the packing permutes its distinguished (L)
sides in index order and hence shifts indices by a fixed
integer. Nonzero shifts are excluded by these sets. Above the
seam the (x)-count through coordinate (R) is
`R/(L+x)+O(log R)`, whereas below it is `O(log R)`.
Thus the formal coefficient discrepancy is unbounded, even
with physical endpoint distance bounded by (L).

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_resonant_seam.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/cairo_resonant_seam_independent.py
```

The charge argument covers all partner lengths and all genuine
convex partner angles in the stated class. The omission in the
mixed T list is supplied above. The seam's no-extension inference
uses the unrestricted charge theorem, with both singleton
checks in place.
