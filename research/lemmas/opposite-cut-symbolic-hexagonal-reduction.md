# A finite symbolic reduction of the full opposite-cut pair classification

18 December 2026. The [independent review](../reviews/opposite-cut-symbolic-hexagonal-reduction.md)
confirmed the reduction and singleton certificate.

Consider two strictly opposite-cut rectangle hexagons as in the
[axis-swap theorem](opposite-cut-axis-swap.md). The following reduction
uses all whole-side contact types and starts from unrestricted plane
tilings. It does not settle the periodic-model question for its finite
collection of symbolic rules.

## Data

Pool the twelve native sides and partition their indices by equality
of actual lengths. Each native cut has two corners at its ends, and
their exterior angles sum to 90 degrees. Partition the eight obtuse
corner indices by equality of the tangents of their exterior angles.
The involution exchanging the two ends of each cut then induces
reciprocal tangent classes. This description includes self-pairs
at exterior angle 45 degrees. Two of the acute exterior angles
sum to 90 degrees exactly when their classes are exchanged by the
involution. Both partitions range over finite sets. They may be
enumerated even without solving metric realizability. Unrealizable
patterns may be discarded, but need not be discarded to prove a
sufficient uniform periodicity criterion.

Use the regular combinatorial hexagon grid. Every cell may take either
species, and any of the twelve bijections of its cyclic vertices to
that species native vertices that preserve or reverse cyclic order. Its
assigned polygon edges and corners inherit the corresponding classes.
Accept a labeling if each edge pairs two equal length classes, and each
grid vertex has one right corner and two complementary obtuse corners.
Then:

1. The input pair admits a plane tiling exactly when this symbolic
   system has a labeling of the whole grid.
2. The input pair admits a tiling with nonzero translation exactly
   when this symbolic system has a labeling with nonzero grid
   translation. The same holds for two independent translations.

## Proof

From an unrestricted tiling the defect argument gives arbitrarily
large trivalent whole-edge patches containing only one-right-corner
vertices, as in the [mixed-contact filter](opposite-cut-mixed-contact-filter.md).
Taking a recentered limit gives a whole-edge trivalent plane tiling
having the same property. Replacing each hexagonal tile by a unit
regular hexagon and gluing along its indexed edges produces a surface
homeomorphic to the plane. Each vertex meets three hexagons, so the
surface is locally Euclidean. It is complete by the finite-model
argument below. Development onto the plane identifies its cells with
the regular hexagon tiling. The original tile data then give the
desired labeling. If we start with a translation-periodic tiling,
this forward proof can retain its translations when taking limits:
the recentering is by translations, and the same period vectors act
on every recentered tiling and on the limit. The regularized actions
are orientation-preserving fixed-point-free isometries, hence
translations.

Conversely, from an accepted labeling glue the assigned physical
hexagons by matching endpoints and arclength along common edges.
Angles close identically at every vertex because the vertex rule
requires one right angle and a complementary pair of exterior angles
at the other two corners. This gives a locally Euclidean surface.
Each face is a polygonal disk and the complex is homeomorphic to the
hexagon grid plane, by extending its boundary parametrizations over
each disk. To see completeness, enclose any face in the union of
all closed faces incident to at least one of its vertices. The
boundary of that union has positive intrinsic distance from the
original face, since both are disjoint compact sets in each finite
patch model. There are finitely many possible geometric models for
this neighborhood. A sufficiently short path starting in a face
therefore stays in its finite compact neighborhood, with a bound
uniform over the surface. The Cauchy criterion gives completeness.
Development is an isometry onto the Euclidean plane by simple
connectivity and completeness. The images of tiles give the
claimed physical tiling.

An indexed period induces an oriented fixed-point-free isometry
of the glued surface. Its developed action must be a nonzero
translation. In both directions independent indexed translations
remain independent: the image action is faithful and acts properly
discontinuously, so two independent generators cannot develop into
a nondiscrete group on one line. If two translations on one line
generate a discrete group, they have an integer relation, contradicting
faithfulness.

## Remaining finite family

The one-right-corner rule and side equality suffice for realization,
even with mixed contacts. Thus deciding the opposite-cut family
reduces to finding periodic models or excluding all models for
finitely many explicitly specified 24-state grid systems. The
mixed-contact filter is a necessary local test, and the axis-swap
enumeration decides the same-role branch. No completed argument
bounds the periods for the remaining symbolic systems or proves
that every satisfiable one has a periodic model. This reduction
introduces no concrete new metric pair or tiling.

## A seven-cell wheel replay

[The rational filter](../searches/opposite-cut-wheel-filter.py) enumerates
the full wheel of a central grid cell and its six neighbors. It tests
the six spokes and six rim contacts and the six vertex stars of the
central tile. Then it deletes a wheel if any adjacent wheel has no
matching assignment on their common four cells, repeatedly to
stability. Each iteration requires another graph layer, so emptiness
excludes global labelings. If no surviving wheel has a mixed spoke,
all contacts in every labeling are same-role, and the axis-swap theorem
applies.

For edge e in counterclockwise order, neighbor e is across that edge.
The two neighbors of the center at vertex e are e−1 and e. Their
edges e+1 and e+4 meet each other and their vertices e+2 and e+4
represent the central vertex. Indices are modulo six. This gives
the rim and vertex checks using only exact lengths and tangents.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-wheel-filter.py 8 9 3 4 5 6 7 9 3 4 3 2
```

This returns `[(24, 12)]`: of 24 valid ordered wheels, 12 have a
mixed spoke, and all 24 pass the neighbor-overlap test. Neither
prototile in this fixture is centrally symmetric. The first species
has no compatible centered wheel. The second species nevertheless has
a same-role doubly periodic singleton tiling. In coordinates, write
P for the polygon with (W,H,u,v,s,t)=(7,9,3,4,3,2). The motif
contains P and its half-turn (x,y)↦(14−x,7−y), with basis
(3,−9), (14,−6). The unit cell area is 108, twice the area of P.
The [exact drawing certificate](../certificates/opposite-cut-singleton-wheel.json)
has stable atlas ID `opposite-cut-singleton-wheel`. The prototype
has no normalized pairwise-distance spectrum match within 10⁻⁶ among
six-sided faces in the atlas catalog and the research files ending
in -atlas.json.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -c 'import json; from research.discovery.smith_period import verify_witness; d=json.load(open("research/certificates/opposite-cut-singleton-wheel.json")); print(verify_witness(d["candidate"],d["witness"],{1}))'
```

The exact check verifies congruence, determinant area and every
potentially overlapping translate. This fixture demonstrates that
retaining mixed wheels does not imply a need for mixed contacts
in an actual plane tiling.
