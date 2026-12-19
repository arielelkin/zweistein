# A compulsory transverse equality from the alpha-host length deficit

18 December 2026. **Proved internally. Independent review requested.**

Consider a tiling by one or two genuine convex pentagons of words
`(0,1,0,2,2)` or `(0,1,2,0,2)`, where label 0 is right and labels 1 and
2 denote distinct obtuse angles α and β with α + 2β = 360°. Suppose its
vertex stars are the persistent full triple (1,2,2) and the right-angle
half-fan (0,0) against a flat angle. Index native slots separately for
the two species. Then the tiling uses transverse whole-side matches
between distinct indexed slots. Indeed these matches must occur in every
disk of some uniformly bounded radius, and their number in a disk of
radius R is bounded below by a positive constant times R² for all
sufficiently large R, uniformly over the center.

In particular the persistent witness is impossible when the eight
right-incident slots have pairwise distinct lengths. The result applies
to the continuous profiles whenever [purification](three-angle-pentagon-bounded-banks.md)
supplies a persistent-star witness. This is a necessary metric and
occurrence constraint. The remaining transverse equality domains still
need classification.

## Alpha flanks and host sides

Call a native α–right side an alpha flank. Cut the contact banks at
simultaneous endpoints as in the [bounded bank lemma](three-angle-pentagon-bounded-banks.md).
Each bank has at most two sides. At a T junction call the whole-side
pairing perpendicular to the supporting line a transverse match. It
runs from the T junction to a full triple, by the
[perpendicular pairing lemma](three-angle-right-bank-transverse-equations.md).
Call a match exceptional if the two slots have different indices,
including the species index.

Take an alpha flank. At its right endpoint it is either one of the
matched transverse sides or a side in the two-side bank, because the
only star with a right corner is a T junction. In the first case its
match must be exceptional. Otherwise the other copy of the slot also
ends at α and the full triple would have two α corners.

In the second case, if the transverse match at the internal bank join is
exceptional, charge the flank to that match. If it is same-index, the
two right corners are reflections across their matched side. In
particular the two contiguous bank sides are copies of one alpha flank
and have equal lengths. The opposite bank cannot be two sides with a
same-index transverse match of its own. Its two sides would also have
equal length and its internal join would coincide with the midpoint,
contrary to cutting at every simultaneous endpoint. If the opposite
bank does have two sides, charge the flank to its exceptional
transverse match. In the remaining case the opposite bank is a single
native side. Its two corners are β because the bank ends are both
full triples with exactly one α. Call this side the host. The host
has precisely the combined length of the two alpha flanks it serves.
A native side serves at most one such pair, by the bounded bank lemma.

Each exceptional match accepts at most six charges. It is the
transverse match for at most two flanks that themselves are transverse
sides, for at most two flanks that form its own two-side bank, and for
at most two flanks that form the opposite bank. Each charge lies
within 3D of the T junction, for D the maximum tile diameter, since
each bank lists at most two native sides.

## The strict deficit

Write b = π − β and a = π − α. Thus a + 2b = π and 0 < b < π/2.
Only the word (0,1,0,2,2) has a ββ side. In that word write
x and y for the two alpha flank lengths, t and u for the other two
right-incident lengths, and L for the ββ length. Index the corners
from zero in the displayed order and rotate so that slot 3, from
corner 3 to corner 4, points in direction zero. The directions
of slots 4, 0, 1, 2 in that order are
b, b + π/2, b + π/2 + a, and 2π − b. Horizontal closure gives
`L = sin(b)(x + y) − cos(b)(t + u) < x + y`.
For the word (0,1,2,0,2) the unique alpha flank has positive length
and there is no ββ side. In either case the total length of a tile's
alpha flanks exceeds its possible host length by a uniformly positive
amount δ, the minimum over the available species.

To count in a disk of radius R, fix one interior reference point
per prototile and count tiles with reference points in the disk.
The number is Ω(R²) because those tiles cover the concentric disk
of radius R − D. All hosts serving flanks from the counted tiles
have reference points at most 3D beyond its boundary. The total
possible host length in that boundary annulus is O(R), since tiles
have bounded diameter, positive minimum area and disjoint interiors.
Sum the alpha flank lengths over the counted tiles. The host-served
portion is at most the host capacity of counted tiles plus O(R).
If M is the maximum native side length, the portion charged to
exceptional matches is at most 6M times the number of such matches
in the concentric disk of radius R + 3D, by the charge bound.
Consequently 6M times that number is at least δ times the tile count
minus O(R). All constants are uniform in the center. Renaming the
outer radius proves the stated occurrence and density conclusions.

No finite computation or new tiling is used.
