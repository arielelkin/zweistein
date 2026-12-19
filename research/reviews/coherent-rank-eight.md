# Independent review of the rank-eight periodic alternative

18 December 2026. **Verdict valid** for [the stated theorem](../lemmas/coherent-rank-eight.md)
and all three case arguments below, assuming the separately
[reviewed winding lemma](winding-and-blocks.md). No repair required.
I reviewed existence of a periodic alternative for a pair of genuine
convex polygons that tile together but neither alone, with joint length
rank eight, one a rank-five pentagon and the other of rank at least five.
The proof does not classify the initial tiling. No computational search,
novelty assessment or existence claim for specific lengths enters this review.

## Incidence and limits

I tried allowing extremely sparse copies, sliding offsets and zero-density
families of defects. Empty disks of unbounded radius for either species would
give a singleton tiling by centering those disks and extracting a local
placement limit. Indeed bounded diameters and disjoint interiors bound
the number meeting each fixed disk, and compactness of the rotation and
reflection group gives converging subsequences. Coverage and interior
disjointness survive. Thus every sufficiently large disk meets both species,
giving uniform quadratic counts by packing separated disks. Even inside
a newly selected tiling both species remain present with this bound.

In the chosen winding tiling all native sides in a block are uniformly
bounded in number, so moving a count from a side to a block or one of its
ends costs only boundary order in a square. Two equal starting lengths
force a simultaneous break and a trivial whole match. Both comparisons
of every nontrivial block differ, even at an end incident with a straight
sector on another line. A block with h internal T's has h+2 native sides,
since internal breaks on the two banks are disjoint. Each T is charged
once to the line of its straight sector. The indices on a finite list
of such blocks give finitely many offsets by prefix differences. Away
from any O(R) marked bounded features there are arbitrarily large clean
disks by area, and bounded enlargements of the marks still cost O(R).
Stabilization along paths in slightly enlarged disks as in winding preserves
all incidences. Equivalently, all successive saturations can be applied
with uniform boundary errors. No transition from limiting frequencies
to literal zero defects in the initial tiling is needed.

## [Pentagons](../lemmas/coherent-pentagon-pair.md)

**Valid**, including the more general two thresholds. A same-species
whole seam forces the same slot and exchanges its endpoints. Adjacent
such seams would give the central corner plus its two neighbors at the
same full star. A T already fails on one seam by the supplementary
pair escape, and the full star leaves a supplementary complementary
pair. The escape uses the half-turn union whose two seam endpoints
become flat, leaving a centrally symmetric hexagon. The count 3F/2
can even be replaced by F, by the one-such-comparison-per-star argument
in the text. Across species each comparison consumes one endpoint on
each species. In the two-shared rank-eight case there are exactly eight
distinct lengths, so a one-T block would contradict independence even
if the short sides coincided.

## [Higher partner](../lemmas/coherent-higher-partner.md)

**Valid** for the common count and both seven-sided cases. The three
distinguished slots are chosen once per prototype. Every one-T block
must charge another private B slot and different blocks charge different
side occurrences. Thus H+M−L ≤ 2H bounds unmatched A sides even when
the other slots repeat. Substitution gives A ≥ (n−6)B and
A ≤ (9−n)B, incompatible already at eight.

With four shared slots I checked the case of two doubled labels and
also a tripled label. For two distinct labels the capacity 2A forces
C=4B regardless of multiplicities. One distinct label fails C≥A+2B.
With three, the single repeated u is the only branching label in the
B cycle. A closed three-step walk must take the length-three return
between occurrences, since the two return lengths total seven and
neither can be one (independent neighboring evaluations in winding).
Even if the shorter return has length two it cannot concatenate to
three. In the length-three case a remaining u side has only one
endpoint on that path. The required 2B−A pure triples would consume
twice as many endpoints as this allows, up to boundary error. Once
C=4B a pure B triple cannot use any shared slot and the private labels
are unique. At least 4B matched triples then exhaust the AB endpoints.
For a private side adjacent to a shared side, its mate at the mixed
triple forces the other neighbor shared. At a direct shared step both
B sides pair across species, hence the intervening two A corners must
be connected by a same-index match. The reversed A paths have positive
lengths 1,1,1,2 summing to five, so they cannot revisit a shared
position before closure. This justifies applying the four-face ring.

With three shared slots the counts force no T's and full saturation.
The p and q triangles require B steps v→u and w→v, respectively.
The two B corners meeting the direct A step w→u enforce the repeated
X. The unused B corners have unique continuation through Y,Z, so form
the X,Y,Z circuit. I checked the within-face identification of the
two X slots explicitly. It joins the corners u→X and X→w, and separately
Z→X and X→Y. The transition sums mod two on the p, q, direct and
private circuits are respectively 1+1+0, 1+0+1, 0+0+0, 0+1+1.
No cone vertex or disconnected component results.

## [Hexagon](../lemmas/coherent-hexagon-partner.md)

**Valid**. A B-only triangle with one repeated label must be one
three-step return (no loops and no concatenation of returns of length
at least two). Its exterior turns sum to π, so the two equal opposite
sides are antiparallel. The cited singleton construction applies.
With two distinct shared labels a two-edge B path can switch occurrences
of its middle label, but if that label repeats, the endpoints are
unique and fix both edges. If an endpoint repeats, the other endpoint
and the intermediate slot fix the path. Thus D≤B survives nonconsecutive
B paths. Equality forces s=2 and L=B, excluding any repeat by rank.
For three labels the parity argument uses a single equal-sign step
on A, so all signs are simultaneous assignments on the eight-element
basis. With equal shared order a path via a private intermediate cannot
return directly, and with opposite order a path through the third
shared label cannot. In the latter case the two length-three gaps
must both reach capacity since D≥2B.

The equality M=F−D=H+L forces the stated star and block forms. A
one-versus-three relation cannot be twice a one-versus-two relation,
including cancellations, since the coefficient of the long slot
would be two. For a swap the physical words are reversed, so **both**
counterclockwise words are X,Y. A bank starting at X has a T path
X→Y, and the full path at its start goes from the other bank's Y
to its own X. At Y the two circuits may exchange tiles. They still
use the same directed simple cycle, so both incidences at that label
must be from the same species. At a one-T block the paths in order
run Y→Z→X→Y around the short-bank junction and the two ends. Removing
the saturated B paths leaves only the complementary B path and the
simple A cycle. A closed walk through that B path must use its unique
A return before it can repeat, and two cycles would cost at least ten
steps. A pure A circuit forces a supplementary consecutive pair at
its T. Thus every residual B corner counts exactly one circuit per
copy and all cuts are private.

For the short-bank pairing the three end indices are i, i+r, i+r+t,
and closure uses u=r+t. For the swap the two terminal Y indices are
r and 1+r. They must join the opposite X starts 1 and 0, precisely
t=1+r. The T's lie at distinct interior breakpoints in the swap
regardless of which side is longer. The straight sectors occur once
each and all native transitions have unique continuations, yielding
circular links. The shared seams with both bit changes connect the
four faces. In all constructions the compact orientable nonsingular
Euclidean surface develops globally on its complete simply connected
cover, so identifications in the quotient do not create overlaps of
lifted faces. Free orientation-preserving deck motions are translations.

## Boundary

No unresolved defect in this scope. The winding input does require
its two restriction ranks. A partner of length rank four can leave a
one-dimensional restriction in the joint moment kernel. The independent
neighbor and coherent-hand conclusions cannot simply be assumed there.
