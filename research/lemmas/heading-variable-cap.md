# The straight strips with different k midpoints

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [lifted turns and vectors](heading-exact-seam-turn.md), [shared cap](heading-identical-cap.md), [binary linear orbit](heading-aligned-transport.md) and [row cut](heading-species-row-shifts.md). No computation or particular plane tiling.

Suppose d_i=d_j differs from d_k, and the same-hand slots i,j have coincident directed headings and midpoints between models after alignment. **If the k midpoints differ there is a periodic alternative.** Together with the aligned transport theorem this leaves only simultaneous coincidence of all three midpoints in this angle case.

## Geometry of one interval

Use the straight lines of the shared-cap proof. Assume the closed i,j caps away from k differ, since identical caps have already been treated. Write centered signs x,z,x' above and y,w,y' below along one seam, as in aligned transport. Upper and lower bases are either both constant along the seam or both varying. Every varying seam has **opposite hands and y=−x** throughout. Indeed real turns give the stated complement for opposite hands. Equal hands at a change would require Δ(A−B)=0 by the displacement equation with ΔV=0, whereas Δ(A−B)=−2Δm_k≠0.

For any varying seam, in coordinates with the upper row line horizontal, the lower placements are reflected frames of the corresponding upper placements, with reflection axis parallel to the row. More precisely, the two frame maps at corresponding k bases differ by the reflection exchanging the two directed native k tangents in the upper frame. The unchanged order of upper and lower steps means that the two-step horizontal displacement is fixed by this reflection. Indeed with the i,j midpoints fixed, consecutive base tiles on a bank differ in chord positions by a common vector of length twice the chord, equal on both banks. That vector lies along the reflection axis. The axes of the two chord grids have no relative horizontal stagger. At a k match the projections of the two native k midpoints on this axis coincide by the opposite-hand displacement equation e·Δ(A−B)=0 at a change. Thus the matching chord positions correspond by reflection in the midline of the strip. Its width is the sum of the two species' distances from k midpoint to chord, independent of the seam. The same reflection relates the two intervening frames.

## Arc equation

On each of the six incident polygon copies take the boundary arc from one selected midpoint to the next around the face, traversed in the polygon's physical counterclockwise order, with no other selected side between. As oriented segment chains these six arcs sum to zero. Here subdivision and cancellation of reversed segments are allowed, equivalently one may use vector-valued length measures on the plane. To verify the assertion, use the simple circuit of centroid spokes in the exact-turn proof. The six tile sectors between the indicated spokes partition the bounded region. Indeed no other tile has centroid inside, since the unused spokes and the rest of the connected graph lie outside. No other tile interior can cross the circuit, which runs in these six interiors except at whole matches. In each of the six tiles only the sector facing the bounded region is inside. Adding the oriented sector boundaries gives the circuit, whose spoke terms are already the circuit itself. This proves cancellation, including partial contacts.

At fixed positions the arc on the intervening tile z is the i,j cap arc. Its chain is an affine function of z with nonzero vector coefficient P, because the two cap boundaries differ and each simple arc has the same endpoints. The same holds for w. On a constant seam all other contributions are constant from interval to interval after translation, even when the two chord grids are staggered. Hence either z,w are both constant or w=±z identically.

For varying seams traverse first in the direction making the upper order i then j. Translate successive intervals to one model position. The arc equation takes the form

    F + P z + Q w + B x + D x' = 0

in a real vector space of chains, since each single arc depends on just one sign and y=−x, y'=−x'. Its coefficients are identical for all varying seams up to a common isometry and possibly a common minus sign, by the preceding geometry and the choice of direction. Reflection across the midline interchanges both banks and reverses the orientation of all boundary arcs. Thus the same equation holds with z,w interchanged and x,x' negated. Adding and subtracting gives

    2F + (P+Q)(z+w) = 0,
    (P−Q)(z−w) + 2B x + 2D x' = 0.

If P+Q is nonzero then z+w is constant, giving w=−z or two constant sequences. On every seam the two sequences of a row then pass to the next up to individual signs, constants in place of constants, and the interchange (x,z)↦(z,Lx), where L denotes left shift. This gives finitely many rows up to common shift because the interchange squares to a common shift. Use the repeated-row cut.

Otherwise P−Q≠0. Apply any common linear functional nonzero there, obtaining real constants a,b with

    w = z + a x + b x'.

In fixed left-to-right indexing these coefficients exchange positions exactly when the upper step order reverses.

## Binary cases

If all base sequences on seams are alternating or constant, so are both components of every row. Otherwise some varying seam contains both a change and a stationary step. Then a+b and a−b both belong to {−2,0,2}. If both vanish the preceding interchange argument works. If both are nonzero, one of a,b is zero and the other is ±2. Every varying seam therefore has z equal up to sign to x or Lx, and w=−z. In particular every row having one varying component has two, because a varying base at either boundary forces variation of the intervening signs as well. If there is any variation it propagates to all rows. Then all individual sequences agree up to shift and sign, and within any row the relative shift is zero or one in the lower-base indexing. This again gives finitely many rows up to shift.

It remains that a,b are each ±1. Work modulo additive constants as in aligned transport. When b=−a the left-to-right relation is

    (w,Ly) = (z+ε a(1−L)x, −Lx),

where ε records the upper order and changes sign at each varying seam. The exact sign normalization of the first linear reduction in aligned transport applies. Specifically replace the upper pair by (p x,q z) with pq=ε and take the next signs (q,−p) on varying seams. On constant seams x,y vanish in the quotient and w=±z there, so choose the next first sign to absorb this sign and the next second to restore the product constraint.

When b=a, first multiply **each sequence** by (−1)^m at index m. This changes 1+L to 1−L and −L to L. A constant sequence would then become alternating. To handle that case without dropping information, use the following observation on the original sequences. If a varying seam has a stationary step then at every such step z=−a x and w=a x, whereas at changes w=z. In particular the unmodified relation is exact on every varying seam. On constant seams it need not be exact. For this case use the quotient by **2-periodic** sequences instead of constants, both before and after the alternating sign change. Then every constant seam still gives (±z,0) in the quotient, and the staggered recurrence is S_a up to a common sign chosen successively to absorb the signs at constant seams. Here S_a(X,Z)=(Z+a(1−L)X,LX).

For clarity the use of this larger quotient needs a lift. If a component at two distinct exponents of the normalized S_a orbit is zero in this quotient, after conjugating to S_1 the same finite-orbit calculation as in aligned transport applies. In detail U=X+Z stays fixed and W=Z−LX advances by −L. At two zeros of X one has W=U twice, so W has finite orbit. Equality of the classes of U,W forces the difference of two X representatives to satisfy (1+L)δ 2-periodic. Then (1−L²)δ lies in the kernel of 1+L and is 2-periodic. Boundedness forces (1−L²)δ=0 by iteration. Thus there are finitely many binary representatives, since a difference of two sign sequences which is 2-periodic has only nine possible values as a sequence. The same reasoning applies to Z and to two zeros of Z by LX=Z_next.

Otherwise pass to an infinite ray of exponents with no zero components. There all transitions were varying seams and the staggered equations with the chosen signs are exact on the actual binary words, with no need for uniqueness of a lift. As in aligned transport first recenter horizontally by even shifts at a minimal row-zero word, retaining the chosen signs and seam types. If two zeros appear in the quotient in the limit the finite-orbit argument applies. Otherwise every step in the chosen ray remains exact. To ensure recurrence of the starting word on that ray one may instead recenter at its first row. If two zeros then appear apply the same finite-orbit argument, and otherwise the entire originally exact ray remains exact by passage to limits. The alternating interlacing argument for S_1 in aligned transport now gives a finite orbit up to common shifts in that ray. The quotient evolution is invertible, so the entire quotient orbit is finite up to shifts, and each binary pair of classes has finitely many lifts as above. The original staggered signs have only two phases under shifts. Thus there are finitely many original rows up to common shifts in the resulting array. The repeated-row cut proves the claim.

The identical-midpoint case with different caps is not settled by this argument.
