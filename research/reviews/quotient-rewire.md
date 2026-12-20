# Independent audit of the heptagon reassembly

19 December 2026. **Verdict valid.** The [theorem](../lemmas/quotient-rewire.md)
assumes two genuine convex polygons, one a heptagon B, neither tileable
alone, with all angles strictly above π/4. It needs one plane tiling
whose mixed total for A at every mixed point is a multiple of π/2.
Under these hypotheses the pair admits a doubly periodic tiling with
at most eight B copies per period cell. The conclusion concerns the
existence of an alternative tiling.

## From sparse defects to actual fillings

I checked the inputs against [lone corners](species-lone-corners.md),
[interface turns](species-interface-turns.md) and
[uniform density](species-angle-intersection.md). Angles here use π units.
The strict lower bound prevents splitting the smaller sector at an
unequal bend. Every branch therefore splits a total of 1 on each
side into at least two positive runs. No branch disappears under
suppression of straight passages. A straight B alone cannot participate
in a bend, so every exceptional bend or branch costs an exceptional B
corner. Straight passages involving changes of A neighbors need no
control.

A possible failure would be a few faces of macroscopic perimeter carrying
a positive fraction of ordinary turns. Put d = 3m−p. On faces with
holes or exceptional incidences, the signed turn estimate gives
p−m ≤ 6j, so d ≥ −6j and p+m ≤ d+12j. On clean disk faces, absence
of pinches follows from degree two and planarity. The rectangle and
one-notch cases would give a singleton tiling. For m ≥ 3 the ratio
(p+m)/d = (m+2)/(m−2) is at most 5. Thus the sum of positive d is
o(R²) by the frequency identity and the negative-part bound. This
controls even long boundary walks. Only disks with m=2 can carry a
positive density of bends.

I also tried exceptional straight continuations on the boundary of a
good octagon. Start at an ordinary bend in a clean collar. Following
a mixed B side reaches another bend within one B diameter, since
a straight continuation at the far B corner is exceptional. Eight
steps suffice, so the diameter estimate needs cleanliness only in
a fixed enlargement of the collar. Each contact graph step similarly
costs at most two diameters. Removing any fixed enlargement of the
exceptional incidences excludes only o(R²) possible roots by packing.
One can therefore take arbitrarily large graph balls with complete
incident octagons. Each octagon in such a ball has a filling by whole
A copies, even if a side is subdivided.

An identification of two slots in a limit face does not require
assuming the limit graph is the planar honeycomb. In the rotation
system, each directed edge belongs to one six-step face walk and
each vertex has a circular link with three corners. These are local
tests. Gluing regular hexagons gives a complete flat surface since a
uniform neighborhood fits in finitely many closed incident cells and
their vertex neighbors. Its simply connected complete flat cover
is Euclidean. Regular hexagons continue uniquely across edges there.
Each lifted word projects to one finite face walk realized in the
original balls. This argument transfers the availability of individual
fillings without taking a geometric limit of contacts.

## Hands, seams and the metric quotient

Reversing the directed side after gap 0 gives the side after reversed
gap 1. The full reversal permutation in state order is (4,5,3,2,0,1).
A seam following x and preceding y pairs the start of the first side
with the end of the second, so the complementary angles are reversed.
Counting both directions on every matched seam gives equal mate class
sizes even if the physical hands have unequal densities. Crossing
that seam in the face graph gives the preceding gap of y then the
following gap of x. Three successive advances at a vertex visit all
three gaps in a single hand. Repeated neighbors and loops in an index
quotient preserve these incidences on the cover.

Closure alone could accept a nonsimple island. Restriction to the
keys actually present on the cover prevents this. A key fixes every
step length and signed turn up to reflection and choice of start.
All words with that key can reuse a congruent filled polygon, including
its original boundary subdivisions. Coincidences between lengths
in different pairs need no extra identification. Matching the metric
disks on the subdivided torus preserves its topology. Seam endpoints
have total angle 1/2+3/2, double gaps 3/2+1/2, and all other joins
are straight on both sides. The compact orientable flat torus develops
on its universal cover to the plane. Its free orientation-preserving
deck group consists of translations and compactness forces rank two.
The incidence identity 3V=6F gives V≤8 for F≤4.

## Independent finite verification

Both replays completed in the locked arisearch environment, with
assertions enabled, no seed or time limit. The [independent checker](quotient-rewire-check.py)
uses Python 3.12.16 standard-library integers and no solver or imports
from the [original](../searches/quotient-rewire.py).

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/quotient-rewire.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/quotient-rewire-check.py

* I enumerated all 4096 symmetric mate relations invariant under
  simultaneous reversal, one bit per orbit. Nonempty rows must be
  equal or disjoint and adjacent rows must have equal cardinality.
  Conversely equal rows define the tag classes, since by symmetry
  each row is the entire class of any of its members. This gives
  108 relations.
* For each equality setting I formed all 15,360 words and minimized
  the expanded length vectors over all starts and both directions.
  I generated all intersections of closure spaces, discarding infeasible
  intersections by integer pivoting and strict Fourier–Motzkin
  elimination. Every actual pattern occurs on the intersection of its
  true equations. On any feasible intersection its relatively open
  positive region avoids all remaining proper subspaces simultaneously
  at some point, including a=b when forbidden. Thus the implied equations
  give precisely the attainable patterns.
* I checked support at each actual opposite side, exhausted all
  nonempty subsets of surviving keys and repeated the pruning.
  Deleting an unsupported word cannot delete a word used in a plane
  assignment. For quotients I used every generating pair of each
  cyclic group of order 1 through 4 and of the Klein four group.
  These exhaust the possible groups and give 1, 3, 4 and 7 distinct
  boards. Direct assignment in board order checks all edges in three
  positive directions when their endpoints have been assigned. The
  reverse tests follow by involution. If no quotient works the same
  recursion tests the open 3 by 3 box.

Both runs gave the following counts. Each row counts distinct nonempty
word sets separately by smallest quotient or failure of the open box.

| a=b | p=q | Patterns | 1 | 2 | 3 | 4 | Open failure |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| no | no | 8 | 180 | 65 | 1 | 0 | 3 |
| no | yes | 1 | 10 | 4 | 0 | 0 | 0 |
| yes | no | 2 | 95 | 16 | 7 | 1 | 4 |
| yes | yes | 1 | 18 | 4 | 0 | 0 | 0 |

No set remained undecided. The proof uses the open box only to
exclude assignments, with a positive quotient in every remaining
case. It requires no extension theorem for arbitrary open boxes.

**Defects and scope.** The initial wording about angle groups was
ambiguous. The text now explicitly applies that implication to mixed
totals. The lower bound on individual angles is a separate assumption.
No mathematical repair was needed. No unresolved objection remains
within the stated hypotheses. This audit establishes neither metric
realizability of any particular abstract case nor optimality of the
bound of eight, and makes no priority claim.
