# The three-hexagon assembly forces a periodic escape

20 December 2026. [Independently reviewed](../reviews/switch-review.md).
No priority claim. Companion to [the five-piece dissection](switch-hat.md).
The [finite calculation](../searches/switch-fit.py) tests angle and
length consequences. The remaining argument is geometric.

## Statement

Take three congruent genuine convex hexagons in the orders

    Q₁     7   8   9  16   5   6
    Q₂    11  12  15  16   9  10
    Q₃     5  16  15  14   3   4.

Each row runs counterclockwise. Repeated numbers indicate the same
vertex, including both endpoints of each shared side. The three
angles at 16 sum to 360°. Allow arbitrary lengths and angles subject
to the following outer boundary data.

* The angles at 7 and 11 agree, say α. The **sums** at 5 and 9
  each equal 360° − α.
* The angles at 4, 6, 8 and 10 are all 120°.
* The four lengths 7–8, 8–9, 11–12, 4–5 agree.
* The four lengths 5–6, 6–7, 9–10, 10–11 agree.

Then the hexagon admits a periodic monohedral tiling. This covers
every change in ratio of the two outer lengths, any interior site
positions and the free angular drift in
[the separate-hand parents](newparent.md), using the 14-step
numbering of the [dissection](switch-hat.md). It even allows point
3 to move along the double step. No pentagon or other filler is
assumed. It does require the listed whole seams between the three
hexagons and the four equalities in each length group. An altered
contact or altered incidence order may evade it.

## Linear test

Give each row slots 0 through 5 in the order written, with the
outgoing side carrying the same slot number. Write the angles and
lengths of Q₁ as aᵢ and lᵢ. The length groups give l₀=l₁ and l₄=l₅.
The angles a₁ and a₅ are 120°. We show that also a₃=120° and l₂=l₃.

Normalize the first row as the indexing of the congruence class.
For each of the other two rows independently, choose a registration
j=0,…,5 and h=±1. Its corner i maps to j+hi and its side i maps to
j+hi for h positive, j+hi−1 for h negative, modulo six. This includes
every isometry since a convex polygon isometry preserves or reverses
cyclic order. For each of the 144 choices, substitute these indices
in the conditions of the statement and add the angle sum 720° and
the equal lengths of the three internal seams. Use rational row
elimination separately on the angles and lengths. The checker reduces
each claimed equation by the same pivot rows and requires the zero
row. The following cases, taken in order, exhaust the list.

| Count | Consequence |
| ---: | --- |
| 128 | a₃=120° and l₂=l₃ |
| 11 | All lengths except possibly l₂ agree, all angles except possibly a₂ and a₃ are 120° |
| 4 | All lengths except possibly l₃ agree, all angles except possibly a₃ and a₄ are 120° |
| 1 | a₃=120°, a₂=a₄ and all lengths except possibly l₂ agree |

For the middle two cases, the five known sides form a chain of five
successive sides of a regular hexagon. Closing it gives the remaining
side and angles of that regular hexagon.

In the last case let uᵢ be the outgoing unit vectors. Reflection in
the bisector at slot 0 sends uᵢ to −u₅₋ᵢ. This holds initially for
u₀ and u₅ and propagates by the equal angles at slots 1 and 5, then
2 and 4. Reflect the vector closure equation and add it to the
original. The result is (l₂−l₃)(u₂−u₃)=0. The unit vectors differ
by strict convexity, giving the desired equality.

## Direct periodic construction

These are the classical Reinhardt H3 relations. Here is a direct
argument for sufficiency. Write the hexagon as ABCDEF in cyclic
order starting at slot 0. Rotation by 120° about B carries C to A,
rotation about D carries E to C and rotation about F carries A to E.
Write R for the linear part, with R²+R+I=0, and put B at zero.
Composing these rotations with the one about F applied first gives
a translation fixing A, hence the identity. Expanding the translations
gives RD+R²F=0, so F=−R²D and F−D=RD.

Use the three images by I,R,R² and repeat by the lattice with basis
(I−R)D, R(I−R)D. The lattice is R-invariant. Rotations about D
and F also belong to this group since their translation parts are
(I−R)D and (I−R)F. Every directed edge therefore has its reverse
in the periodic family. For instance rotating the directed BC about
B gives BA. Applying each group element transports the same pair.
This pairs the edge occurrences with multiplicity.

The area check is short. Use [X,Y] for the determinant in ordinary
orthonormal coordinates. Triangle BDF has doubled area
[D,F]=√3 |D|²/2. For the other three triangles BCD, DEF and FAB,
use A=RC and E−D=R²(C−D). Their doubled areas sum to

    [C,D] + [C−D,R²D] + [C,RD] = −[D,R²D] = √3 |D|²/2.

Thus the hexagon has area √3 |D|²/2. The lattice cell has three
times that area because |(I−R)D|²=3|D|². As in the
[direct repeat check](switch-hat.md), reversed edges give constant
multiplicity off edges and the area gives multiplicity one. This
proves the periodic escape for any realization of the three rows.

## Replay

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/switch-fit.py

Python standard library in the locked environment. No solver, sampling,
timeout or real-number search is used. Early probes retaining both
pentagons and the discovery search over bent profiles are discarded.
The result does not exclude other cuts or any class of general
two-polygon tilings outside this local assembly.
