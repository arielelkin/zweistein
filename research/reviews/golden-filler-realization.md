# Independent review of the golden filler cells

18 December 2026. **Verdict — valid for both six-face realizations.** The
two pairs in [the construction](golden-filler-partial.md#exact-six-face-cells-for-both-exceptions)
admit plane tilings with the stated two independent translations. This review
covers the realizations and their drawing geometry.

The [independent verifier](golden-filler-realization.py) reconstructs the
motifs over the exact real algebraic numbers using sine and cosine of
multiples of π/5. It checks polygon closure, strict convexity, each required
pentagon attachment, positive period determinant, and equality of the total
signed face area and the period area. It checks disjoint interiors directly
with the separating axis criterion on the face edge normals. A separating
axis exists exactly when the interiors are disjoint, allowing equality on the
projected interval endpoints. For completeness, in lattice coordinates each
motif lies between its extreme vertex coordinates. A translate can meet the
motif only if both integer shift components are bounded by the floor of the
corresponding coordinate span. Each floor is one in both examples, giving
318 face-pair tests per example, including all potential partial contacts.

On the period torus the images of the faces therefore have disjoint
interiors and total area equal to the torus area. Their union is closed, so
any complement would be open and have positive area. Lifting the resulting
cover gives the claimed tiling. Projection to the torus and the finite
translation tests also cover intersections of a face with copies of itself.
This proof uses no edge matching or whole-edge assumptions.

The saved drawing agrees with rederived geometry within 10⁻¹² in each
Cartesian coordinate. The distinct longest heptagon edges, √5 and 2 at
regular pentagon side one, distinguish the two examples. The earlier atlas
comparison reports no equivalent normalized prototile metric. The stable
IDs are `golden-filler-2` and `golden-filler-3`.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/golden-filler-realization.py
```
