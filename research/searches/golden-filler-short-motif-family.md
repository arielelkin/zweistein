# Metric locus of the six-face short-side torus

18 December 2026. **Exact conditional classification of a contact pattern.
Fresh independent review pending.**

The short-side witness can be studied without fixing the pentagon or
choosing a metric line through a known control. Fix the two oriented
shapes, lattice-neighbor indices and complete contact pattern of the
atlas witness [golden-filler-short-side-3](../certificates/golden-filler-short-side-3.json).
Over the full twelve-variable metric space, the exact linear locus of
this pattern has dimension two with scale, hence one after normalization.

The [computation](golden-filler-short-motif-family.py) normalizes the
first face origin to zero. Write r = √5 and φ = (1+r)/2. The projection
onto metrics in slot order p0 through p4, then q0 through q6, is spanned
over the reals by

    (1,1,0,φ,0; −φ,φ,1,−r,1,1,0)
    (0,0,1,1−φ,1; 1+φ,1−φ,0,r,0,0,1).

In particular, writing a=p0 and b=p2, the positive cone of this span
has a>0 and a<b<φ² a. The lower bound is q3>0 and the upper bound is
q1>0. Each of the remaining entries is positive within those bounds.
The two basis vectors determine unique pose lifts in the normalized
coordinates. The pentagon has p0=p1 and p2=p4. For fixed labeled P,
there is at most one metric Q with this contact pattern.

The affine equalities are necessary for the prescribed contacts.
A face vertex on an edge either agrees with an endpoint or lies in
the edge interior. Preserve a coincident endpoint by imposing its
two coordinate equalities and an interior vertex by imposing the
one supporting-line equality. Exact edge vectors are native lengths
times fixed headings. For each of the 36 directed face contacts,
the script checks every vertex against every segment and imposes all
132 resulting incidences, plus polygon closures. Arbitrary real
solutions are given by the same rank computation over Q(√5).

The **entire positive cone** realizes this torus. Split every face
side of the known torus at all vertices of other faces in its relative
interior. Coincident copies of a split point are equated by the
vertex-to-vertex constraints. The 36 oriented subsegments are strictly
ordered at the witness. The displacement of each consecutive pair,
projected onto its fixed edge direction, is linear in (a,b). The script
checks that the displacement is nonnegative on both extreme rays and
positive on at least one, proving strict ordering everywhere inside.
The same subsegments therefore glue isometrically everywhere in the
cone. The six convex faces glued with these pairs give a surface with
the original torus topology. Its angle at every vertex is 2π because
it is a sum of the same native and straight angles.

In a neighborhood of the witness the lattice determinant is positive
by continuity. The face placements give a local homeomorphism to
the deformed lattice torus. Identifying that torus with the original
by reciprocal coordinates gives a continuous deformation from the
original degree-one map. Thus the local homeomorphism has one sheet,
and motif area equals the lattice determinant near the witness. Both
sides of this identity are quadratic polynomials in (a,b), so they
agree on the entire parameter space. In the positive cone the polygons
have positive area, hence the determinant stays positive. The same
local-homeomorphism and degree argument now covers the entire positive
cone, which is connected.

This classifies realizations conditional on the short-side motif
contact pattern. Unrestricted clean coronas could have other contact
patterns yielding further metric components.

Replay with

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden-filler-short-motif-family.py
