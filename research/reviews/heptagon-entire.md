# Whole-proof hostile review of the pentagon and heptagon family

20 December 2026. **Verdict — valid** for both mathematical theorems
in the [revised manuscript](../proofs/zweistein.md). This review covers
the version with the directional test at point 13 in §§5 and 7, DFU
and ADDU in §7 Step 2 and the separate ADDU argument in Step 3.
It includes the equal-angle case in §8. The earlier unconditional
fullness assertion at 13 failed the audit. The change and its effect
are described below.

## Claim, scope and assumptions

Take the parent with the fourteen steps of §3, the points of §2 and the
unmarked polygons P = (4,5,6,7,14), Q = (15,13,3,4,14,8,16).
For every real pair

    0 < x < 1,   0 < c < 1/2,   b = (1/2 + x + c)/√3 ≠ 1,

the pair admits a plane tiling. Every tiling by the pair partitions
canonically into the specified copies of the five-piece parent. No
such tiling has even one nonzero translation symmetry. Theorem 1 is
the exact instance x = 12/25, c = 1/4. The only restrictions on
placements are coverage by isometric copies with disjoint interiors.
I checked the possibility of omitting a species, arbitrary hands,
unmatched side subdivisions, length and angle coincidences and
interfaces between separately assembled regions. No substitution,
compactness inference, genericity condition or matching rule enters
the universal assertion.

## Construction and external theorems

I recomputed the geometry starting from the Hat coordinates in the
hexagonal basis, also recorded in [Kaplan's outline](../certificates/hat-voronoi-primary-geometry.js-2026-10-19.txt).
The doubled side is 2–3. Its midpoint differs from 13 by 1−x.
Changing the length-√3 steps to b produces the stated walk. The
[additional checker](heptagon-entire.py) uses coordinates
(u,√3 v)/12. Every coordinate and each component of the vector
identities is affine in x,c, so equality at the four closed rectangle
corners proves equality everywhere. This applies also to the
congruences. Starting at A in the order of P, the copies have indices

    P₁   15   0   1   2  13
    P₂    4   5   6   7  14
    P₃    8   9  10  11  16
    P₄   15   0  12  11  16.

Relative to P₂ the linear parts are rotation by 180°, identity,
rotation by 120°, and horizontal reflection followed by rotation
by 120°. I also checked the four seam vectors and all the remaining
P and Q vectors directly. Lifting the headings in §2 by whole turns
gives one positive circuit, with every interior angle strictly
between 60° and 180°. Each side strictly supports the other vertices
by the signed projection argument in §2. Thus there are five and
seven extreme points, respectively. Neither tile can be mistaken for
the other. The unique R of P and the first two lengths on each path
from it distinguish the sides even up to similarity, so no parameter
or hand ambiguity is hidden by equal angles. The unique U of Q has
neighbors D and E of different angles, fixing its indexing.

As a separate check on winding, every pair of disjoint-index parent
edges has a strict separating projection throughout the open rectangle.
For each pair the checker finds a common normal such that all four
endpoint differences project nonnegatively at the four parameter
corners, each difference positively somewhere. Each difference is
then positive inside by affine interpolation. Adjacent edges meet
only at their prescribed common endpoint. The five positively
oriented boundary chains cancel exactly along 15–13, 4–14, 8–16,
16–15, 0–15 and 11–16. The remaining chain subdivides only 2–3 and
7–8. Off these chains the sum of winding numbers counts interiors.
It equals the winding number of the simple parent, necessarily
positive inside since some interior of a piece is present. Any
overlap or protrusion would persist off the chains. Taking closures
also covers all boundary points.

I checked [Smith, Myers, Kaplan and Goodman-Strauss, §§1.2–1.3, 2 and 3](https://arxiv.org/pdf/2303.10798#page=5)
and [their §6, pp. 46–47](https://arxiv.org/pdf/2303.10798#page=46).
Theorem 2.1 gives existence and Theorem 1.1 excludes even a single
translation for the Hat, permitting reflections and arbitrary contacts.
Theorem 3.1 alone states only the strong-periodicity exclusion.
Theorem 6.1 applies to both positive ratios b and √3, including the
possible rational exceptional value b = 1/2 addressed in its proof.
The deformation changes the designated side lengths with angles,
oriented tiles and ordered incidences on maximal straight segments
preserved. These segments are finite. A translation in the first
tiling pairs oriented tiles with identical indexed positions on the
two ordered banks of each corresponding segment. In the changed
tiling the position of one tile determines the segment endpoint
from the lengths preceding its side, hence all the tiles on both
banks. Its displacement to its translated partner is therefore the
same for each such neighbor. A generic polygonal path between
interior points crosses finitely many sides away from vertices.
This propagates one displacement globally. It cannot be zero since
distinct tiles have distinct images. This uses the plane theorem
directly and needs no assumption on extension of finite patches.
Existence follows by deforming a Hat tiling and dissecting each parent.

## Partial contacts and the defect at point 13

A bounded disk meets finitely many tiles by the common area lower
bound and diameter upper bound for each fixed pair. Thus near a
corner the incident sectors really form a finite cyclic list. At
most one can be straight. Opposite sides along a shared ray may
stop at different distances. At the shorter endpoint the longer
side gives a straight sector. The other bank must continue with
the remaining native sector when the straight-sector table gives
exactly two native corners. A full endpoint cannot be passed.
These statements allow arbitrary offsets along a straight side.

**Defect and exact local counterexample.** The previous claim that
D at 13 is necessarily full did not distinguish the two possible
lines of a straight sector. Keep P₁ and Q. Put the unit side of a
further P from the midpoint of 2–3 to 2, with R at the midpoint,
its adjacent U at 2 and its interior below the line 2–3. These
three convex tiles have disjoint interiors by the supporting line
and the dissection. Since 0 < x < 1, the new side runs through 13.
At that point B and D share the ray toward 15 and sum to 180°.
This is a three-tile counterexample to the local inference. For
the fixed instance it is also visible in the [saved window](../certificates/heptagon-window.json).
In its integer units the first pose gives 13 = (−248,34), strictly inside
the side from (−300,−18) to (−200,82), the 10–11 side of P₃ at
pose (0,164,3,0). No global extension is inferred from this example.

**Repair checked.** If the straight sector instead comes from a side
running from 15 *past* 13, B must share the ray from 13 towards 3
with D. The two sides available to B are x ending at U and r ending
at A. Both stop before 1+s, contradicting fullness of U and A for
t ≠ 75°. This excludes overhang only in the required direction.
All comparisons in §§5 and 7 using a side from C need just this
fact or fullness of F. None now requires a full D at 13. Section 8
argues separately and permits DZ in place of DB.

## Ordinary and exceptional meetings outside 75°

The fixed instance has 2 cos(2t) = −22/13. The monic recurrence
in §4 rules out rational t/180. The coefficient argument for the
ordinary sums is sound, including the zero-constant D and F which
can only increase the coefficient. I independently checked all
ordered lists of actual corners against both targets, recovering
exactly the table of §7. I checked the following attempts to use
the additional meetings, without assumptions on cyclic order.

* C can occur outside AAC only in BCR, CCR, BCC, CCD or BCU.
  In the first two R must send its unit side against a shorter
  side from B or C that cannot end short. At 84° F requires BBF,
  and towards C an x side ending in U cannot match even if x = r,
  since C cannot meet U. This forces A and rules out BCC.
  At 80° CCD forces D at 14 and s = r. Each C facing D must
  lead to D since E with F leaves only 40°. Their shared ray
  then brings F to F, also leaving 40°.
* In BCU the B–C length is r, leaving numerical length x on
  B's other side even if x = r. Neither B nor C can end short,
  so U must present b,b. A b shorter than x would require an
  R followed by R. The second side cannot fit since 2b > x
  and 1 > x. A longer b passes a full endpoint. But b = x
  implies b > r at 80°. Indeed π√3/36 < c <
  (2√3−3)/3 by strict convexity of tangent, giving
  0.15 < c < 0.155 and r < 0.88 < (1/2+c)/(√3−1).
  Thus the other b passes C's endpoint, impossible.
* In AAC, using b towards C forces b = r. Mixed choices end in
  the excluded pair BU. Two b choices give U at F, possible only
  at 70° or 80°, and U at D₁₃. Here x = √3r−1/2−c decreases
  with c and exceeds √3−1. Thus s < 1+s−r < min(x,r).
  The full lists containing D and U at these two angles are DEU,
  ADDU at 70°, and DFU or DDDU at 80°. U already faces 15.
  An E facing 1+s can stop only at D₁₄. A B would have to
  fit the residual 1 or 1+s−r exactly, impossible. An F stops
  too soon at a full endpoint. An A can stop only at B, but a D
  cannot complete 1+s−r. A D facing 1+s must match it, so its
  remaining side reaches C and meets the last sector, A or D.
  Length equality is forced by b = r for A and full far corners
  for D. This brings U, B, C or E to C, contradicting AAC.
  These tests exhaust both orders in each four-sector case.
* The forced copies P₁ and P₄ put B at each D₁₃ and F. The
  only F meeting left is BBF. For A with U this removes AFU,
  leaving ADDU at 70°. Both D must be at 14. Adjacent D corners
  would bring E to E by full endpoints, leaving 20°. Otherwise
  A faces D on each side. Its side to B cannot match since B
  with E leaves 80°, absent at this parameter and too small
  for two corners. A shorter D side would stop at full E.
  A shorter r side requires a D side of length s−r, less
  than either s or r. Thus A and U never meet.

In the ordinary proof F already requires BBF. At C the A facing F
cannot use b even if b = r, since that puts U at F. The other A
cannot make the opposite choice because BU is absent. This yields
the same P₄ and P₁. In both arguments the second B at F must
use x along P₄'s x side, since an r side would either mismatch
full endpoints or put A with U. This fixes P₃. At 8 the forced
R cannot place its unit side against b because both far corners
are U and b ≠ 1. Its unit side therefore supplies the straight
sector at 14 and ends at 7. The B at 14 cannot use r toward 7,
again by the full A and U endpoints and the absence of AU. This
fixes P₂. The four forced placements exhaust C, E and F. Every
D now meets B. Inspection of §7 shows that no extra meeting for
t ≠ 75° survives these facts.

## Equal angles and branch coverage at 75°

Merging A and B as Z and C and F as K gives precisely the two
lists of §8. The only possible K triples are ZZK and RUK, and
E occurs only in DUE or RZE. Z with U is absent. I kept physical
sides separate when their lengths agree. Here x < b < 1 and
r > 4/5.

* For b ≠ r, R touching F cannot match either r side, since
  all three possible far angles U, C and E require fullness.
  Thus F has two Z sectors. Along 16–8 a non-AB side could
  work only for x = r. That would give U at 8, forcing D
  against a unit side ending at R. The shorter D sides end at
  full points and the long one would leave at most s = 1−r
  for a further R, less than b. Therefore an AB side reaches 8.
  A B at 8 faces R with x ending in U, too short. This fixes
  P₃. The forced R uses b against b and spans 8–14–7.
  At 14 a Z must put its x side toward 7. An AB side would
  pass U, put Z at U, or, for r < x, send the longer b or x
  past full E at 4. This fixes P₂.
* For b = r, s = √3(1−r) lies strictly between 1−r and
  2/5, and x > 3/5. A Z cannot face a unit side ending
  full, since b,x end too soon at U and the AB side requires
  a D continuation of length at least s. At 4 in DUE the
  D cannot face the unit to 3 by full endpoints. Toward 14,
  s stops early at E and 1+s would leave at most 1+s−r < x
  for Z. Matching r from D₁₃ puts K with D, and matching
  from D₁₄ leaves s against a U side of length at least x.
  Thus 4 has RZE. R must match the unit side, and Z must
  give its b side to R since x stops at U and AB puts Z
  with U. This fixes P₂.
* With that P₂ present, a D in DUE at 8 cannot match
  8–16. It would bring C or E to F. Along 8–14, length s
  brings E to D and B, leaving just 15°. A longer D side
  ends full and must match the entire 8–14–7 distance of
  one, impossible. In RZE, R cannot face F with b since
  this leaves its unit side with full U endpoint against Z.
  R therefore faces 14 and must match the whole distance to
  7. Its b side forces A as at 4. This fixes P₃.
* In either branch the other Z at F must send x against
  P₃'s x side. The same three alternatives for r as at 14
  fail, now using full C. This fixes P₄. At C a remaining
  Z facing P₄'s b side cannot use x ending at U. An AB
  side works neither for r ≥ b by the U endpoint, nor
  for r < b. In the latter case with x ≤ r, the required
  D continuation has minimum length min(s,r) > b−r.
  With x > r the remaining b or x side goes past D₁₃ and
  ends at U, leaving at most b−r < r for Z. Thus b faces
  b, fixing P₁.

## From forced neighborhoods to an entire tiling

The four joins use the AB edge of each assigned P against a
whole side of Q. The ordered physical side and half-plane uniquely
specify a placement, including the hand. Two whole neighbors cannot
occupy the same side of an edge, so a P cannot be assigned twice.
For t ≠ 75°, every A must occur at C or E, where all A positions
are filled. At 75° the filled ZZK and RZE positions leave only
DZ beside a straight sector or DDZZ and DRRZ at full points with Z.
Their Z and D counts agree pointwise. Each D already has a distinct
assigned B there, so all Z positions belong to assigned copies.
This finite count needs no density or exhaustion limit. It excludes
an all-P tiling, and the forced neighborhoods exclude an all-Q one.

Grouping covers the plane. An interior overlap of parents would
contain a point off their finitely many child boundaries, contradicting
the tiling hypothesis. Translation preserves Q's intrinsic indexing
and the four assigned pieces. It would preserve the entire parent
tiling by the same vector, even along a putative fault line.
This proves the claimed implication without restricting tilings
to a chosen substitution class.

## Literature boundary and remaining uncertainty

I obtained [Bayly's October PDF](https://zenodo.org/api/records/23845916/files/Two_Convex_Polygons.pdf/content)
directly and checked the file against the [literature record](../literature/zweistein-2026-12-20.md).
The 886294 bytes have the recorded SHA-256 digest. Theorem 1 on p. 2
assumes Proposition 4 for one point. Sections 6–7 give numerical
evidence and ask about uniformity. The §2 cuts are identical throughout
the present region. Relabel the fourteen parent positions starting at
10 and counting the midpoint after 2. At 11 the bisector has heading
−60°. Reflection in that line takes 8 to 15. Reflection in the line
0–15 of heading −30° takes 16 to 13. The checker verifies these
affine identities, including the cut distances x from 7 and 11.
Thus Bayly's P,Q,R,S are 14,16,15,13, with x = d/a and b = b′/a.
His point has c = (240√3−715/2)/299 between 0.19 and 0.20,
hence 75° < t < 80° by the bounds above and cot 75° = 2−√3.
It satisfies all hypotheses. [Sugimoto §2.2](https://arxiv.org/pdf/2404.00534#page=14)
uses two pentagon types, one heptagon type and a restriction on
reflection, as explained on pp. 3–4.

I checked the [December announcement](https://github.com/andrewbayly/aperiodic_convex_polygons/commit/7a24d7de5b2f8d5eaf55b8be5bfc354637f38df3),
the [Zenodo versions](https://zenodo.org/api/records/23845916/versions)
and OpenAlex queries `cites:W7224993934` and
`author.id:A5099304336,from_publication_date:2026-10-28`.
Web queries included the exact title with `Bayly` and `hand proof`,
the exact title on arXiv, `"Andrew Bayly" convex aperiodic set tiling "proof" december 2026`
and `"Bayly" "heptagon" "pentagon" "aperiodic" tiling convex 2026`.
The only version listed by Zenodo was the October text. These checks
support the comparison with that text. They establish no priority
for the construction, affirmative answer, hand proof or family theorem.
The December revision's scope remains unknown. The uniform region
extends the theorem actually stated in the October source. It does
not prove equal counts for the finite enumerations in that source.

## Replay and verdict

I ran these commands from the repository root with the locked
Python 3.12.16 and Sage 10.9, with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-entire.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/switch-heptagon.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-attack.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/heptagon-angles.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-family.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-75.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/heptagon-window.py

All completed. The additional checker uses Python integers and
fractions, with no solver, seed, time limit or outside data. For
each of 65 nonadjacent pairs it tests for a separating normal
among the 14 nonzero elements of {−1,0,1} × {−3,−1,0,1,3}.
It derives formal angles from the headings and tries all
271,440 ordered lists of two through five corners from the
twelve indexed corners, allowing repetitions. Each sum is tested
for 180° and 360° as an affine function on 60° < t < 90°.
Labels and order are merged only when comparing successful lists
with the printed table, including the mergers at 75°. The independent
Sage checks also passed, including all 22 interior parameter cuts
and 23 intervening intervals at 75°. The finite window has 1,156
parents and 5,780 children. These checks support the stated finite
steps. The argument for the entire plane is the mathematical one
above.

**Final verdict — valid.** The updated proof passes this audit
given the published Hat theorems, which I checked for applicability
and did not reprove. The directional repair was proposed in this
audit, so §8.2 also calls for another independent check of that
change. The literature caveat concerns priority only.
