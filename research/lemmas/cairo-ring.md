# Periodic alternatives for the six residual Cairo targets

18 December 2026. The [independent review](../reviews/cairo-rings.md)
confirmed the six periodic constructions.

## Statement

Two convex Cairo pentagons whose four native arm lengths are distinct
within each species and whose arm sets share exactly two lengths cannot
be aperiodic. Contacts may be partial, both hands are allowed and one
species may be omitted. This uses the [reviewed six-target reduction](partial-contact-cairo-mixed-quotient-six-stratum-reduction.md).
I supply explicit periodic alternatives for every one of its remaining
targets. The conclusion says nothing about arbitrary pentagon pairs or
about the periodicity of every tiling of any metric.

## Native metrics and domain coverage

Set w=√3 positive. The Cairo word (a,b,c,d,e) gives lengths on successive
directions 0,90,150,240,300 degrees from the origin. The first four
are the arms. The polygon closes if b−c=w(d−a) and e=wc+d−2a.
Positive lengths then give a strictly convex pentagon since relative to
each edge the successive height increments first have positive sign
then negative sign, returning to zero. The initial vertex has angle
120° and the other four in order are 90,120,90,120°.

Use the original arm_forms and e_forms in the
[residual records](../certificates/partial-contact-cairo-remaining-eighteen-residual-colors.json).
Take Pa=1 by common scaling. For 575 and 759 substitute the parameter
vector (1) directly. For the other records take (1,b). Explicitly the
words P and Q, in that order, are

    575
    (1,(21w+14)/23,(12w+8)/23,(2w+32)/23,(10w+22)/23)
    ((3w+2)/23,1,(12w+8)/23,(8w−10)/23,(10w+22)/23)

    759
    (1,2−w,(w+1)/2,(w−1)/2,w−1)
    (1,2w−1,w+2,2−w,w+3)

    239, w/4 < b < w/3
    (1,b,(3w+b)/4,(1+wb)/4,(1+wb)/2)
    (4b−w,1,3wb−2,b,2b)

    46, w/3 < b < w
    (1,b,(3w−b)/2,(wb−1)/2,2)
    (1,3w−2b,(3w−b)/2,(5−wb)/2,5−wb)

    49, 0 < b < w
    (1,b,(3w+b)/4,(1+wb)/4,(1+wb)/2)
    (1,(3w−b)/2,(3w+b)/4,(7−wb)/4,2)

The fixed ray 906 equals 239 at b=(21w+16)/97, strictly between
w/4 and w/3. Equality of all ten entries is checked directly.
The two separated domains 46 and 49 in the reduction extend beyond
the displayed intervals. For all real b the pair 46 at b equals 49 at
u=3w−2b with species exchanged. This follows by substitution or by the
checker. Positivity on 46 requires b>w/3 and u>0. Positivity on 49
likewise implies positivity on its 46 image. Therefore either b<w
or u<w unless b=u=w. The latter is excluded because P of 46 has
equal arms b and c. This covers the full two separated domains,
without any genericity assumption within either interval. High 239
is already handled in the preceding reduction.

## Construction and proof

Each of the five certificates
[239](../certificates/cairo-ring-239.json),
[575](../certificates/cairo-ring-575.json),
[759](../certificates/cairo-ring-759.json),
[46](../certificates/cairo-ring-46.json) and
[49](../certificates/cairo-ring-49.json)
is a list of polygon records. Indices start at zero. Kind 0 is P,
1 is Q. Angles start at the initial vertex of each oriented edge.
Each length is a coefficient vector dotted into the indicated parameter
vector. An angle of 180° simply subdivides an original side. Starting
with the first nonstraight corner and adding the parts up to the next
such corner gives the native word for a direct copy and (d,c,b,a,e)
for a reflected one. Both traverse the placed polygon counterclockwise.

Write N for cyclic successor on each face and M for the table mates,
each target a face and an edge index. The checker verifies the native
word and angles, closure identities, and strict positivity of all pieces.
For an open interval this uses nonnegativity at both endpoints and
strict positivity at one interior point, sufficient by linearity.
It verifies M is an involution pairing equal length forms exactly.
Self-pairings may occur here. The following finite lift removes them.

Give the first edge of the first face heading 0. Headings are taken
modulo 12 in units of 30°. Within a face the change at a corner of
angle A is (180−A)/30. Crossing an edge d to its mate M(d) puts that
mate at the opposite heading, determining a new initial heading for
the target face. Keep all reachable states (face, initial heading).
The union has at most twelve states per record and is connected by
construction. On these lifted faces mate transitions reverse one another
and no lifted edge is its own mate, since headings differ by six. Glue
each pair reversing endpoint order. From a lifted edge, the next dart
at its initial vertex is the successor on the mate face of its mate.
For each dart the checker follows this permutation until accumulated
angles reach 360°, verifying exact equality and return to the original
lifted dart. A premature return is impossible, since each step changes
the heading by minus the next corner angle modulo 360°. Thus the link
of every vertex is a circle of angle 360°. These checks use only the
angle and mate data, independent of parameters.

The result is a compact connected oriented locally Euclidean surface.
Each face carries a consistent parallel frame by the heading lift.
Its universal cover develops isometrically onto the plane by completeness
(the lifted metric is complete, hence a local isometry to the Euclidean
plane is a covering, and the plane is simply connected). Deck motions
preserve the parallel frame and so are translations. Compactness gives
a rank-two translation lattice. Lift the faces to obtain a plane tiling
with disjoint interiors and these periods. Straight subdivisions do not
alter the polygons. This argument never assumes injectivity of the face
boundaries after quotienting.

| Stable atlas ID | b when variable | P | Q |
|---|---:|---:|---:|
| cairo-ring-239 | 1/2 | 8 | 2 |
| cairo-ring-906 | (21w+16)/97 | 8 | 2 |
| cairo-ring-575 | fixed | 4 | 12 |
| cairo-ring-759 | fixed | 16 | 4 |
| cairo-ring-46 | 3/4 | 10 | 2 |
| cairo-ring-49 | 1/4 | 5 | 1 |

The [standalone checker](../searches/cairo_ring_check.py) develops each
listed example by placing the next face with reversed endpoints at a
paired edge. For a previously placed state it saves the displacement.
These are periods because both placements lift the same state, and
they generate the deck lattice by summing transitions along paths.
It finds two such displacements whose determinant equals the sum of
the face areas and checks all displacements are integer combinations.
Basis reduction preserves the lattice. Float conversion is confined to
the [drawing file](../certificates/cairo-ring-drawings.json). No minimality
of the cell as an unmarked tiling is needed.

## Discovery and replay

Locked Python, Z3 for discovery, Sage exact Q(√3) verification. No
seed, timeout or numerical tolerance. The certificate check alone
suffices for the theorem. Run it from the repository root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_ring_check.py

To regenerate the five candidate gluings from retained inputs before
checking, run the following on a disposable copy. Solver choices among
multiple witnesses need not be unique.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_ring_produce.py

[Producer](../searches/cairo_ring_produce.py) starts from the saved
[first-corona variant inventories](../searches/partial-contact-cairo-first-corona-geometry.md)
for those five targets only. [Ring propagation](../searches/cairo_ring.py)
uses both hands of each full subdivision, all equal-form opposite
atomic edges with compatible endpoints, and local cycles of neighbors
around each variant. Two successive neighbors must close a 360° star
with the center, optionally adding a fourth right corner. Remove any
pairing without cyclic support and repeat. Enumerate the surviving
cyclic neighbor lists. [Quotient search](../searches/cairo_links.py)
takes a nonempty subset of those lists, one copy apiece, and an
involutive matching of their darts consistent with neighbor identities,
allowing self matches. For each vertex, require return at 360°.
For 46 and 49 [additional propagation](../searches/cairo_ring_adjacent.py)
also enforces mutual third-neighbor agreement at each trivalent end.
[The separated search](../searches/cairo_ring_sep.py) uses these reduced
lists, rejecting incompatible vertex walks by blocking their selected
transitions. Its successive list caps are 4,8,12,16,24,32 with at most
100 models each. Both searches found witnesses by cap 8.
All five outcomes are positive. No claim relies on the completeness of
these heuristics, the old relaxed collar model or a negative search.
