# Independent audit of the pentagon and heptagon family away from 75°

20 December 2026 · Research protocol §8

**Claim reviewed.** [The manuscript](../proofs/zweistein.md), Theorem 1 and
the portion of Theorem 2 proved in §§2–7. Take real parameters
`0<x<1`, `0<c<1/2`, with `b=(1/2+x+c)/√3≠1` and
`60°<t<90°` defined by `cot t=2c/√3`, and exclude only `t=75°`
from this review. The specified convex pentagon and heptagon admit
plane tilings, and every tiling splits canonically into the indicated
five-piece groups. Consequently there is no nonzero translational
period. In particular this covers the fixed pair at `x=12/25,c=1/4`.
I allowed reflections, single-species attempts, coincidences of lengths,
partial contacts and arbitrary placements.

## Geometry and parent

I independently wrote the [symbolic check](heptagon-family.py) from
the coordinates. It checks all seventeen points at the sample, the
general parent walk, the Hat specialization, the outgoing lengths and
angles of each piece, and the six cancelling seams. It works over
`ℚ(√3)[x,c]`. Vectors come from rotating positive
horizontal steps or `(c,±√3/2)` in multiples of 30°. This
determines each formal angle from consecutive vectors. Taking the
representative at 75° is safe because both endpoint tests bound that
same affine function throughout the interval. Each list turns positively
by one turn. Together with closure this gives the claimed strict
convexity. The three direct pentagons and one reversed pentagon agree
by the cyclic lengths and turns. The unequal paths from R distinguish
the scale even at `b=x`.

For a separate simplicity check, set `k=√3 b/2`. The chain
1 through 6 is strictly increasing horizontally, at heights at most
`-b/2`. The reverse chain 12 through 7 is horizontally nondecreasing
at positive height, with a single vertical edge. Here `b<2/√3`.
The left connector 12–0–1 lies at horizontal coordinates at most zero
and reaches `-b/2` only at 1. The right connector 6–7 has horizontal
coordinate at least `5/2+k` and reaches `-b/2` only at 6. These
chains meet only at consecutive ends. The parent runs counterclockwise.
Winding numbers therefore give the interior multiplicities in §3,
and taking closures covers the edges.

The basis coordinates at `b=√3` agree with the shaded polykite
in [Smith et al., Fig. 1.1](https://arxiv.org/pdf/2303.10798#page=2).
I checked the hypotheses in [§1.3](https://arxiv.org/pdf/2303.10798#page=8)
and [§6](https://arxiv.org/pdf/2303.10798#page=46). Theorems 1.1 and
2.1 cover reflections, existence and exclusion of even one period.
Theorem 6.1 applies at every positive ratio except one, including 1/2.
Use its actual change of side lengths. Each incidence with a maximal
segment retains the side index, important because the parent has two
westbound unit sides. Such segments are finite. A period induces a
permutation preserving the ordered side lists. In the changed tiling,
one tile determines the endpoint of each incident segment by subtracting
the preceding lengths. Thus it determines the position of every tile
on those lists. Along paths crossing sides away from vertices the
displacement propagates to all tiles, and distinct images prevent a zero
displacement. This transfers a single period in any direction.

## Enumeration and contacts

The independent checker enumerates all 6,175 multisets of 2 to 5 of
the **twelve indexed corners**, with repetition. It tests the two
targets 180 and 360 by rational arithmetic, identifying equal letters
only in the resulting words. This domain is exhaustive since all
angles lie strictly between 60 and 180 degrees. No cyclic order, reflection
or geometric feasibility filter is used. The result agrees with every
entry in §7 including the 75° row. I also ran the author's 1,278-word
enumerator against its certificate. Both completed under Python 3.12.16
and SageMath 10.9 in the locked environment, with no solver, randomness
or search cutoff.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/heptagon-family.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/heptagon-angles.py
```

These checks establish vector identities and possible angle sums only.
The fixed example also follows from the root of unity test since
`2 cos(2t)=-22/13`. The normalized October example of Bayly has
`0.19<c<0.20`, hence falls strictly between the two resonances
75° and 80°.

I tried to break the proof by changing the order of the sectors,
by shortening an incident side and adding a further tile, and by
interchanging sides of equal length. The following checks concern
the revised text.

* A straight sector allows only BD or RR. A shorter side on a common
  ray must end with such a sector. Sides from B, D and R end at
  necessarily full corners. Hence those sides cannot end short.
  The same **inequality** holds for sides from C.
  An overrun of 15–13 forces B against 13–3, where either B side would end short at a full corner. There is no assertion that
  13 is always full. A straight side along 2–3 is allowed.
* For BCR and CCR the unit side of R violates that inequality. For
  BCC the forced BBF at F sends either A or U to C, excluding BCC.
  For CCD both D sides must equal r, so both far corners are E. At 80° a neighboring
  F would leave a 40° gap. Sending both C sides towards D there
  instead puts F with F on their mutual ray, leaving the same gap.
* In BCU the B side towards U has **numerical** length x, even if
  `x=r`. Neither B nor C can end short. A U with any side at least
  one is impossible. The remaining U has lengths b,b. If `b<x`,
  only R can end short on the x side. Another R must then supply
  exactly `x-b` because its far end and the x endpoint are full.
  Both its options exceed this residual. Thus `b=x`. The bounds
  `0.15<c<0.155` at 80° imply `b>0.88>r`, forcing an overrun of
  a C side. This uses only the directional statement at 13.
* At AAC, mixing choices requires `b=r` and puts B with U.
  Choosing b twice also requires `b=r`. It places U at F and at
  13, forcing 13 full **in this case**. The only possible angles t
  are 70° and 80°. Here `x>√3-1` and `r>√3/2` imply
  `s<1+s-r<min(x,r)`. In DEU a short E side must terminate
  at D of index 14. The B continuation cannot fill 1 or `1+s-r`.
  In DFU both F ends are full and too close. In ADDU or DDDU
  the long side faces either A or D. A can stop only at B, but no
  D length fills `1+s-r`. A matching D places C against the
  remaining D or A side, whose endpoint contradicts AAC. This checks
  both possible orders of the two remaining sectors.
* Once P₁ and P₄ are placed, F has B, so only BBF remains. A with U
  could still arise in ADDU. Both D would be of index 14, and two
  adjacent D would force E with E. Otherwise A is between them. On
  its side to B, equality leaves an unfillable 80° gap, a short D
  ends at a full E, and a short A requires a D length `s-r`
  smaller than every option.
* Thus even at `x=r` the B sides towards 11 and 7 cannot send A
  to U. The first fixes P₃. At 8 the complementary right angle
  has both far ends full and `b≠1`, forcing its unit edge to
  pass through 14. The second comparison now fixes P₂. The four
  placements use indexed directed edges and a prescribed half-plane,
  which allows both hands and leaves no ambiguity.

All extra sums away from 75° contain C, D, E or F. Each such corner
now has a prescribed occurrence incompatible with the extra sums.
Every A therefore belongs to one of the forced groups. The unique
pentagon AB side excludes double assignment. Q has a unique U and
different adjacent angles there, so the construction commutes with
translations. Neither single-species option escapes these arguments.

## Findings and verdict

An earlier draft incorrectly required fullness at 13. I rechecked
the directional repair identified in the parallel review, including
its uses at BCU and CCD. I found omitted ADDU and DFU possibilities
at 13 and a separate ADDU possibility in the last A–U comparison.
The revised §§5 and 7 resolve all three branches as detailed above.
The revised scale argument and indexed period transfer also resolve
the potential ambiguities from repeated side lengths.

**Verdict — valid** for Theorem 1 and Theorem 2 with `t≠75°`.
No unresolved mathematical objection remains in that scope. The 75°
reconstruction in §8 is a separate review. This audit uses the
published Hat theorems and makes no priority finding about a later
Bayly revision.

## Separate review of the local coefficient lemma

**Claim.** [The ancillary note](../lemmas/heptagon-special.md)
asserts nonnegative total formal slope at every corner in every
admitted tiling for t equal to 70°, 80° or 82.5°, under the same
parameter and placement hypotheses. I checked this independently
of the manuscript's reconstruction. The enumeration above verifies the
sign lists by summing the coefficients of the indexed corners.

The potentially ambiguous phrase about D inside a longer side is
valid in its stated common-ray context. It concerns a side extending
from C past D at 13, so D shares its long side with B. It would be
false for an arbitrary line through 13. Only the directional result
is used. Thus the unit side of R rules out BCR and CCR.

At 80° the strict bound reduces to 2 cos 50° > 3−√3 by multiplying
by 2 cos 10°. The triple-angle cubic and its evaluation are correct,
with 45² < 3·26². This gives both required implications for b=x and
b=r. The BCU and CCD exclusions work as above. I tried both orders
of the sides at A in AFR and all three U positions in DFU. In AFR
the forced b=r gives x<r, so a residual 1−r is smaller than every
D side. In DFU the unit and longer U pair fails against F. The pair
1,x requires x=r and then a residual 1−r too short for R. The pair
b,b either splits r into two b lengths, leaving a side to A shorter
than every D option, or matches b=r, leaving s or 1+s against b.
The former is too short and the latter leaves less than b for R.
Consequently F requires BBF. In BBE the E side to U is too long
for B, and the alternative E side to F puts A or U at F.

**Verdict — valid.** No repair or unresolved objection. The note
proves a local sign restriction only. I also rechecked the new §3
simplicity paragraph of the main manuscript against the coordinates.
The two connectors attain height −b/2 only at their lower endpoints,
and the upper chain has only one vertical step. The paragraph is correct.
