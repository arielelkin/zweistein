# A shared side on a hexagonal connector for switching banks

18 December 2026. **[Finite sweep independently reviewed](../reviews/cairo-shared-connectors-independent.md).**
The [deletion criterion](../lemmas/bank-slot-deletion.md) passed review.
The [Cairo budget](../lemmas/cairo-one-shared-side.md) has a corrected
payment accepted by a [fresh reviewer](../reviews/cairo-one-shared-side-fresh.md). The constructions here are two banks, even
when infinite in both directions. No plane tiling is claimed.

## Construction and domain

Take A exactly as in [the original bank experiment](fault-bank-words.md).
Its four numerical lengths x,y,w,z span the field F=ℚ(√3,√5)
over ℚ. Base 0 is e→a of length x. Base 1 is c→b of length y.
In the poses specified there, the left endpoint is right-angled
and the right endpoint has angle 120.

The proposed mechanism is to alternate these two choices with
a common hexagon B, allowing independently ordered banks of the same
total span. Test every hexagon with first directed edge horizontal
to the right, left angle 60, right angle 90 and all turns positive
multiples of 15 degrees. Its edge directions in units of 15 degrees
are exactly

    0, 6, i, k, l, 16       with 7 ≤ i < k < l ≤ 15.

There are 84 choices. Require one indexed B side j (zero-based)
to have one of the four A lengths s. Thus the finite domain has
84×6×4 = 2,016 records with no symmetry quotient. Reflected
placements are allowed. The other five B lengths are required to
be independent modulo F over the rationals. This would give joint
rank nine, excluding all periods under the no-singleton condition
by the [period theorem](../lemmas/periodic-area-pencil.md). The
private-arm result excludes A alone. A rank-six B is excluded
alone by the unweighted count in the Cairo budget.

## Exact rank test and metrics

Let C,S be the two rows of direction cosines and sines. Use the
real field E=ℚ(√2,√3) inside the 24th cyclotomic field, in its
standard embedding. First choose positive B lengths b by setting
b₁=1 and b₂=b₃=b₄=1/2 and solving the two closure equations for
b₀ and b₅. In all 84 cases the exact inequalities

    min b > (max b)/20,      b₀ > 3(max b)/4

hold. Set b*=sb/bⱼ. For a basis v₁,v₂,v₃ of the kernel of
C,S and the jth coordinate row over E, take

    B lengths = b* + Σ (√pᵢ / 100000) vᵢ / max |vᵢ|,

with p₁,p₂,p₃=7,11,13. The displayed example uses the ordered
echelon basis of the right kernel in Sage. The perturbation is
less than 0.00012 in each slot by the triangle inequality. Since
each s exceeds 0.7, all lengths remain positive and the base
exceeds 1/2. All vectors in the sum vanish at j and preserve both
closures.

A rational relation modulo F on the five other lengths has a
coefficient vector h with hⱼ=0. The independence of √7,√11,√13
and 1 over the compositum EF forces h to annihilate the three
basis vectors. Thus h=αC+βS+γeⱼ, where eⱼ is the jth coordinate
row and α,β,γ are in E. Its value on the lengths is γs, so
γ must belong to E∩F=ℚ(√3). Conversely every nonzero such relation
is forced for all closed lengths with the specified slot value.

To decide this, require αC+βS rational off j and in ℚ(√3) at j.
The first two columns are the coordinate axes, so α and β are
rational except for α at j=0 or β at j=1, either of which may
also have a √3 term. A nonzero solution gives a nonzero h since
the remaining directions span the plane. The script tests rational
matrix nullity in the power basis of the 24th root u, using
√3=2u²−u⁶. All decisions use exact arithmetic.

## Scope of the banks

Each B projects onto its base interval, since all directions
after the first have nonpositive horizontal component. Each A
projects into its base interval extended by 1/2 on the right, as
verified from its two exact coordinate lists. Consecutive tiles
have disjoint interiors by convexity and the supplementary base
angles. Nonconsecutive tiles have disjoint horizontal projections:
every intervening A base exceeds 0.7 and every intervening B
base exceeds 1/2. Thus either binary sequence may be used on each
side of the line, finite or bi-infinite. Reflect the second bank.
The whole seam is locally covered for bi-infinite sequences.

For equal-content binary words the two finite banks have the same
span. With 0 repeated h times followed by 1 repeated h times
against the reverse, there is no earlier simultaneous endpoint
before the last B begins. Indeed rational independence of distinct
labels makes a coincidence imply identical multiplicities. This
forces equal total side counts even when the B base equals x
or y, hence identical B counts, and then identical prefix content.
The difference of the two spans after the first h letter-and-B
pairs is h(x−y), unbounded with h. These long blocks are legal
within the packings. They do not prove any further extension.

## Results and replay

[Code](cairo_shared_connectors.py) and [full catalog and drawing](../certificates/cairo-shared-connectors.json).
Each catalog row records i,k,l,j and the outcome shared by the four
choices of s. All 2,016 records were exhausted. No seeds, timeouts
or numerical tolerances were used.

| Outcome | Records |
| --- | ---: |
| Rank nine impossible | 20 |
| Rank nine and excluded by deleting side j | 1,188 |
| Rank nine but a parallel pair survives deletion | 376 |
| Rank nine but deletion leaves a gap at least 180 degrees | 432 |

The five lower-rank rows before choosing s are
(8,10,12,1), (8,10,12,3), (8,12,14,1), (8,12,14,4),
(10,12,14,5). For every rank-nine row, irrespective of deletion,
the [separate endpoint proof](../lemmas/cairo-one-shared-side.md)
excludes all plane tilings. That argument covers arbitrary partner
angles and does not rely on the numerical enumeration.

The drawing shows the 24 polygons from 000111 against 111000
with i,k,l=8,11,14 and j=0 sharing w. It is an example where
the deleted directions fail to form a pentagon. Only display
coordinates are rounded. Replay with the locked Python and Sage
environment. Append `--write` to replace the JSON.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_shared_connectors.py
```

A different rational coupling, such as a sum of two A slots equal
to a B length, changes the finite blocks that can appear. A direction
gap under deletion of at least 180 degrees avoids the deletion
criterion. The present arguments do not settle that combination.
