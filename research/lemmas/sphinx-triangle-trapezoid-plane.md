# A nonperiodic plane tiling by a triangle and a trapezoid

**Status:** [Independently reviewed](../reviews/sphinx-plane-hostile-2026-12-18.md).
The pair admits periodic plane tilings.

Proposed atlas IDs are `sphinx-substitution-plane` and
`sphinx-triangle-trapezoid-plane`. The first displays the nonconvex source
and the second its convex two-shape refinement. Use the exact
[plane certificate](../certificates/sphinx-plane-examples-2026-12-18.json)
and this proof for the atlas entries. The certificate draws the same
nested order-4 supertile in the two presentations. If entries require two
convex shapes, use only the triangle–trapezoid refinement.

## Coordinates and existence

All ordered pairs are in the basis `(1,0), (1/2,sqrt(3)/2)`. Write
`R(x,y)=(-y,x+y)` for counterclockwise rotation by 60 degrees and
`F(x,y)=(y,x)` for the displayed reflection. Orientation `(m,k)` acts
as `R^k F^m`.

The Sphinx is the pentagon with consecutive vertices
`(0,0), (3,0), (2,1), (1,1), (0,2)`. The unique sides of lengths
3 and 2 meet at the origin, making that vertex an intrinsic anchor.
A symmetry must fix both sides and their common endpoint, hence fixes
three noncollinear vertices. The orientation in the set of twelve
lattice orientations is therefore intrinsic as well.
The four copies that partition twice this Sphinx have
(orientation, translation):

| Child | Orientation | Translation |
|---|---|---|
| 1 | (1,2) | (3,0) |
| 2 | (0,4) | (0,4) |
| 3 | (1,5) | (1,2) |
| 4 | (1,2) | (6,0) |

The independent checker verifies that these copies partition the 24 unit
lattice triangles in the inflated parent. Apply the same rule by isometry
to every oriented parent.

Let `G(z)=(R^4 z+(0,4))/2`. This is the child-2 embedding into the
original Sphinx. It fixes `c=(4/7,8/7)`, which lies inside the top
equilateral triangle of the Sphinx. Thus `G^(-n)(P)` exhaust the plane:
they are nested and the image of any disk about `c` inside `P` has
radius growing like `2^n`. The order-`n` subdivisions on these
supertiles agree because `G^(-(n-1))(P)` is child 2 of
`G^(-n)(P)`. This generates one complete plane tiling by Sphinxes,
together with its entire supertile hierarchy. The drawing data use
`G^(-1)(z)=2R^2z+(4,0)` to position the successive supertiles.

Cut each Sphinx by the segment `[(0,1),(1,1)]` in its native frame. The
resulting trapezoid A has vertices `(0,0),(3,0),(2,1),(0,1)`. The
equilateral triangle B has vertices `(0,1),(1,1),(0,2)`. At every pose of
a Sphinx, use the same cut transported by the pose. This gives a complete
tiling using both convex shapes.

## Recognition and periods

A unit face in either plane tiling has vertices in the triangular
lattice. Any translational period is therefore a lattice vector. At each
scale, the four-child affine rule implies that anchors of level-1
parents share a coset of the even sublattice. In fact, all descendants
of a fixed level-1 size from a single larger parent have this same
anchor residue, since their relative translations are multiples of
two. Nesting makes the coset common to the entire tiling. Translate the
coordinate origin so the coset is zero. This argument also applies after
viewing successive levels as unit tiles.

Consider all twelve orientations of an inflated parent with anchor 0.
Within each one, record each child's situated shape by taking its
lexicographically least vertex, recording that vertex modulo 2, and
translating the child to make that vertex 0. For the Sphinx source, the
children are the four Sphinxes. For the triangle–trapezoid tiling, the
children are the eight A and B faces obtained by cutting the four
Sphinxes. This gives a finite table of allowed states. Every allowed state
occurs in the plane tiling. Indeed all twelve parent orientations occur
among the descendants of any order-4 parent, as can be checked by the
successive orientation-set sizes 3, 7, 11, 12. The expansions and
refinements of those twelve parents supply all states.

A translation acts on the state table by shifting all recorded residues
by the same vector modulo 2. In both tables the only such stabilizer is
zero. Thus a period preserves the parent anchor coset.

At a fixed placed face and fixed even coset, the state table also
enumerates all possible parent assemblies containing that face. In fact,
given a parent orientation and a candidate child position in that
parent, matching the recorded least vertex determines the parent
translation. Translate all hypothetical parents by the same even
vector to obtain the retained finite test. Two distinct possible parents
for the same face clash if they require distinct children to cover the
same open unit triangle. The table for the source has 24 states and 24
pairs of distinct competing parents. Each pair clashes. The table for
the convex refinement has 20 states and 240 pairs of distinct competing
parents. Each pair clashes. The independent checker constructs the
placed unit triangles directly from inequalities for the three source
pieces and evaluates the intersection after removing exactly equal
children.

Since the displayed hierarchy gives at least one parent at each face,
the clash checks give unique parents in the prescribed coset. Thus a
period of the Sphinx tiling preserves the parent partition and gives a
period divided by 2 after passing to the normalized parent tiling.
The same reasoning applies to every level of the nested hierarchy, so
the period vector lies in `2^n Z^2` for every `n`. It must be zero.

For the convex refinement, a period preserves the first parent
partition into groups of eight. Each recognized parent comes with its
orientation and anchor, so it restores the four constituent Sphinxes
using the displayed rule. Such a period would also be a period of the
Sphinx tiling just proved nonperiodic.

## Other tilings by the same shapes

The A trapezoid joins to its image by the half-turn
`(x,y) -> (5-x,1-y)` to give the lattice parallelogram
`[0,5] × [0,1]`. Repeat it by `(5,0),(0,1)`. The B triangle joins
to its image by `(x,y) -> (1-x,3-y)` to give
`[0,1] × [1,2]`. Repeat it by `(1,0),(0,1)`. The certificate lists
both two-face fundamental cells. The nonperiodic plane arrangement
therefore provides no aperiodicity of the unmarked pair.

## Replay and provenance

From the repository root, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_plane_examples.py --check
```

The checker imports no search code or nonstandard libraries. It verifies
the affine rule, both parent tables, the contraction and singleton cells,
and compares exact order-4 drawing data against the certificate.

The classical substitution is the area-quadrupling Sphinx rule in
[Lee and Moody, Lattice Substitution Systems and Model Sets, §5](https://arxiv.org/abs/math/0002019).
Their proof that the Sphinx gives model sets and
[Goodman-Strauss's colored enforcement result](https://arxiv.org/abs/1608.07168)
cover distinct aspects of the source. The direct calculation above tests
the unmarked source and convex refinement actually given here. The
literature and atlas duplicate-check boundary is documented in the
[finite sweep](../searches/sphinx-fusion-sweep-2026-12-18.md). No priority
claim is made.
