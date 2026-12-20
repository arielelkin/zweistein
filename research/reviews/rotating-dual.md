# Hostile review of the rotating patch dual

19 December 2026. **Verdict valid** for the [finite obstruction](../lemmas/rotating-dual.md)
and both [degree witnesses](../certificates/rotating-dual.txt).

## Claim and assumptions

I checked the depth-four patch after deleting paired hypotenuses, retaining
T vertices, and dissecting each merged cell by noncrossing chords. Require
common dissections up to isometry within each of the two one-T classes.
With at most two complete degrees, each at least five, both 5 and 6 must
occur. The one-T rectangle uses a chord from the straight vertex to the
opposite long side. The one-T kite uses two chords including the shortcut
across the straight vertex, precluding a straight dissection. Uniformity
on two-T kites is impossible. The number of incident nontriangles varies
by at least two at each degree. For the metric implication I require the
specified whole-edge meetings and cyclic orders, with native corners
strictly below π and either hand permitted. An aperiodic pair realizing
this pattern must contain an acute corner.

## Independent tests and attempted counterexamples

I reran the [checker](../searches/rotating-dual-check.py) and
[producer](../searches/rotating-dual-find.py). The last two producer
lines match the certificate byte for byte. The [review script](rotating-dual.py)
independently constructs the triangles with ordered right, long and short
vertices on a grid scaled by 625. It groups identical hypotenuses, scans
every source endpoint on the remaining legs, and orders the boundary by
rays from the centroid. A closed fan balances incoming and outgoing
neighbors. Sorting its outgoing rays gives the same order up to rotation.
This reproduced all 300 cells and 372 fans. Diagonal lengths after
removing straight vertices distinguish rectangles from kites.

To challenge the chord encoding I selected the face containing a fixed
boundary side and recursed on its complementary sectors. This gives
3, 11 and 45 dissections for sizes 4, 5 and 6, respectively. All face
sets match. At each corner the ordered faces chain from the outgoing to
the incoming ray, even when a chord is an abstract arc. I compared the
degree keys with full distance matrices carrying the chord indicators
under every dihedral order. No isometric choices in a constrained class
are separated. For the surviving keys I checked the actual chords in
every canonical order. The abstract witness uses isometric diagrams
within each one-T class. The independent straight witness has positive
triangle determinants everywhere. Their respective degree counts are
265 pentagons and 107 hexagons, then 197 pentagons and 175 heptagons.
Face counts agree with the lemma.

An extension of the triangle patch could add new T vertices along its
outer sides. Ignoring just the open fans would still allow a complete
fan to touch such a changed cell. I discarded every fan incident to
any of the 42 cells with a boundary segment on an outer side. On the
remaining 301 fans the reviewed propagation code gives exactly the
same exclusions, including both angle passes. Each retained fan sees
only cells whose boundary subdivisions are fixed by the patch itself.
This also checks the conclusion under that more permissive reading of
extension, provided the internal pairings and dissection rules persist.

## Audit of the exclusions

Every solution projects to surviving local supports at each deletion.
There are at most four contributions from each of at most four cells.
Excluding all degrees at least six forces a five. Testing 5 through 16
as the second degree covers the singleton case too. I verified the
77 pairs of vector choices are a relaxation of the common-dissection
condition. Adding the two-T kite vector removes every survivor. With
the sole surviving one-T vectors, failure of all intervals of width one
or less applies to each degree separately. Whatever the choice of
isometric indexing, the indicator sums on two extreme copies differ
by at least two, so at least two native indices change meeting type.

For nonacute tiles the higher meetings must all be quadruples of right
angles. At triples even two rights are impossible. Adjacent pentagon
rights give the cited half-turn hexagon and hence a periodic alternative.
This leaves exactly two separated pentagon rights. Four hexagon rights
would leave two angles totaling 360°, impossible. I checked all six
bracelets with two or three rights. The fan rows allow every cut of
either cyclic order into positive pieces. A support search fixes one
piece, tries every assignment at the other corners and restores its
per-face lists on return. Early success certifies each selected piece.
The outer loop also tries each still unsupported piece first. Excluding
incomplete cells relaxes the test.

The only surviving hexagon bracelet has three rights. Of the three
remaining angles totaling 450°, the two largest each exceed 135°, and
any two different indices sum to more than 270°. Even two copies of
one large index therefore cannot share a triple. Repetition of the
smallest index remains allowed, including when indices tie. All three
choices of the distinguished index fail. This argument assumes no
edge-length matching beyond the specified incidence model.

## Defects, repairs and limits

No change to the finite theorem or producer was needed. The boundary
test above supplies an extra safeguard for extensions. The review
reuses the audited propagation functions for exclusions. It independently
checks the inputs, the face orders and the positive certificates. No
metric realization, infinite extension or unrestricted impossibility
follows. In particular variable one-T choices or an acute corner are
outside the respective exclusions.

## Replay

Run from the root with assertions enabled in the locked environment.
The review uses Python 3.12.16 with no solver, seed or time limit. Its
only reduced domain deletes the exposed fans as described above. All
three checks completed.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/rotating-dual-check.py
    mise exec -- conda run --no-capture-output -n arisearch bash -o pipefail -c 'python -B research/searches/rotating-dual-find.py | tail -2 | cmp - research/certificates/rotating-dual.txt'
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/rotating-dual.py
