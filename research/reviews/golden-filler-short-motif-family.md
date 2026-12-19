# Independent review of the short-side metric cone

18 December 2026. **Verdict: valid for the prescribed contact pattern.**

I replayed both the exact certificate check and the contact kernel with
assertions enabled. The witness has 36 directed contacts and 132 counted
incidences. The metric projection has rank two and the normalized pose
kernel has dimension two, so the projection is injective. Positive
lengths give precisely the strict bounds \(a>0, a<b<\varphi^2a\).
For example \(p_3\) falls to zero at the upper bound, since
\((\varphi-1)\varphi^2=\varphi\), and \(q_0\) is already positive
at the lower bound. Boundary collapses are excluded.

I checked specifically for a missing equality at a subdivision, a
metric-dependent change of convexity or cyclic order, a zero lattice
determinant, and multiple sheets in the purported realization.
Two representatives of a subdivision within a native side are native
vertices of faces meeting at the witness point. If they are on different
faces their exact translated contact is in the enumeration, including
vertex-only contacts. An endpoint incidence imposes both coordinate
equalities. Thus the dictionary deduplication at a subdivision cannot
lose an equality. Each elementary seam has the same two endpoint
positions from both sides throughout the cone. The extreme-ray test
retains strict order, and positive closed edges with the original
positive turns of total \(2\pi\) give strictly convex faces.

For clarity, the topological gluing is the abstract cellular quotient of
the original lattice-periodic subdivision, keeping even self-seams and
all translation labels. Interiors of paired seams map to opposite sides
because face orientation and oriented edge headings are retained.
At a glued vertex the incident sectors retain their original bounding
rays and cyclic order and cover a neighborhood exactly once. This gives
a local homeomorphism whenever the deformed lattice basis is invertible.
Near the control its degree is one by the stated continuous deformation
in reciprocal coordinates. The sum of doubled motif areas therefore
agrees with twice the lattice determinant there. Both are homogeneous
quadratic polynomials and the witness belongs to the interior of the
positive cone. Agreement on that open neighborhood is a polynomial
identity. Strictly positive areas then give a nonzero determinant
throughout the cone. Connectedness and compactness give one sheet
throughout, so extra unintended intersections cannot be introduced.

The rank computation chooses a fixed registration of the native slots
on each oriented face. This is part of the labeled pattern being
classified, and the rank statement does not classify arbitrary
registrations, other contact patterns or every allowed clean tiling.
The topology argument resolves existence even at interior metric aliases.
No repair to the result was needed.

Replay from the repository root with

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden-filler-short-motif-family.py
