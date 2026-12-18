# Fresh hostile review of the revised Cairo payment

18 December 2026. **Verdict valid** for the [corrected theorem](../lemmas/cairo-one-shared-side.md).
The [earlier audit](cairo-one-shared-side-independent.md) changed the demand
for two d's and a 120-degree B corner to one unit. I independently checked
the corrected argument including competing endpoint demands. No further
repair was needed.

The claim excludes every plane tiling for the pentagon with angles
120,120,90,120,90 and outgoing lengths x,y,w,z,x and a convex B with
n≥6 genuine sides of distinct lengths sharing one value s. The n+3 values
are rationally independent. The checks allow either hand and arbitrary
partial contacts.

## Where a deficit could arise

Writing all charges in thirds, the cost remaining after weights has
quadratic bulk coefficient zero on A and −6(n−5) minus the B weight sum
on B. This is nonpositive. For n≥7 even the worst sum −n−2 suffices.
For n=6 and one lowered 60 endpoint, at least one of the four other
corners away from s differs from 120. With only one candidate it sums
to 300 with the other endpoint. Otherwise at most one candidate is
forbidden, since a 60 endpoint cannot sum to 240 with a genuine corner.
With two lowered endpoints the other four angles sum to 600, and two
of these four equal to 120 would force the remaining pair to sum to
360. The necessary raises avoid all 120 angles and the designated
adjacent pairs.

At a T with d and one partner the partner is a 60 B corner, lowered
if there is a matched spoke. Extra corners leave at least seven thirds.
A full star of valence at least four has at most two d's. A trivalent
star with two or more mismatches pays even with two d's, because its
third angle is 120 and cannot have raised weight. Three d's have odd
mismatch count, hence three in this case. A matched trivalent walk
must use the x loop, and the remaining two angles are both 120 on a
retraced edge or two more loops. All three weights are −1.

For one mismatch, cut the walk at its open ends. Positive weight
requires d. If there are two B steps, d must be outermost because
its two distinct labels cannot both be s. The two B angles sum to
240 and share a label. Retracing gives two 120's, and otherwise
the raise exclusions apply. With a single B step it too is outermost.
The remaining pair is dd or d adjacent to a right A step. The B angle
is respectively 120 or 150 and lies at s. The weights sum to
**three thirds** or one third. In the first case the dd return begins
on s, and the unmatched pair is s versus a private B side u. With no
B step only ddd can cause a deficit, of six thirds on w versus z.

## Attempts at double spending

Return to whole units. At least six interior T's suffice by allocating
three to each end including its ray deduction. A line or ray uses only
the allocations at existing ends. With four T's, two ordinary claims
of one already fit. At a large end each bank starts on a right-ended
A arm. An equal spoke with another A corner repeats that arm, leaving
d before the required third arm. Hence the third must belong to B.
This is impossible on the bank starting at the shared arm, and on
both banks if the other end is large. An equal spoke with B instead
requires s=x or y and can affect only one initial T per end. Thus
one extra unit is available for large plus ordinary, and two for
large plus large. Distinct first and last T's on each three-side
bank and the absence of simultaneous interior endpoints prevent reuse.

On a two-T ordinary swap, an extra corner at either T suffices.
Otherwise the private u cannot start at the 120 or 150 endpoint q
when paired with an A angle of 90 or 120. Its far endpoint must be
right or 60 respectively as required by the A angle. Its other side
is private and cannot match an A spoke. Even if the return s in the
dd case belongs to B, its new spoke cannot be the side beyond u
on the simple B cycle of length at least six. Each T then supplies
at least one, covering even two corrected claims. A large end is
impossible since u is private.

On a w,z swap starting at ddd both first corners at the T's are
right. At most one outgoing side is B. An A return forces the other
right corner and a mismatched x,y spoke. A B return excludes another
large end and supplies at least one, or at least two with extra
corners. Every A return can draw one additional unit from the
x,y block. Its first sides end at 120 and at least one label is
private to A, making a two-T swap impossible. With four T's the
three labels per bank cannot include x,y,w,z, excluding a large
claim on the other end. This leaves room for a second spoke claim
or an ordinary claim. The originating T spends its own star cost
on the w,z swap and receives a distinct payment from the x,y
block. That block never needs to use the originating T as one of
its interior T's. Each T has just one straight block through it.

## Limit and scope

The possible extra transfer through a spoke adds only a bounded
distance. Deeper T's on long blocks remain unused, so the
[window and compactness argument](../lemmas/pentagon-fault-budget.md)
gives a bounded-block tiling. The four A arms are distinct, excluding
A alone by the [private-arm argument](../lemmas/partial-contact-cairo-private-arms.md).
B alone has no closed three-step walk or imbalanced finite bank
multisets, contrary to its negative unweighted bulk coefficient.
Both species therefore have positive lower density. Assigning an
arbitrary rational-linear change to lengths gives equal total change
on both banks and bounded increments by the block bound. The
[area proof](../lemmas/area-signature-obstruction.md) then limits
the dimension after closure to four while n+3−4≥5. This contradiction
uses all the stated independence and sharing assumptions. No
remaining uncertainty within those hypotheses was identified. A
second shared value or an additional length relation remains outside
this review. No search or novelty assertion is involved.
