# A bounded normalized angular domain for unequal opposite cuts

18 December 2026. **Internal analytic reduction, awaiting independent review.**

Use the [unequal uncut-angle row setup](opposite-cut-unequal-marked-angles.md), allowing arbitrary changes of row type. Let δ=α₁−α₀ be nonzero. On the eight native labels (the row bit is ignored), write

    h[k] = (2 A[k] − (π−α(u(k))))/δ.

Then h[k XOR 2]=−h[k]. For any up triangle let a denote the cell contributing the mark, b the cell contributing the complementary unmarked angle, and c the remaining cell. The exact star rule is

    h[c] − h[b*] = u(b)+u(c)−2u(a).

Indeed the unnormalized rule is A[c]−A[b*]=α(u(b))−α(u(a)). Substitution and cancellation yields the displayed equation. Down triangles use half-turned poses. Hence all angular rules can be read from just the pairwise differences equal to −2, −1, 0, 1 or 2. In particular these tests allow arbitrary lengths and mixed rows, and they eliminate α₀ and δ from the symbolic search.

**Finite representative theorem.** Every actual angular signature equals that of a formal h array obtained from four independent numbers in the half-integer grid [−46,46] ∩ (1/2)Z and their four negatives. Conversely the formal signature is itself an actual angular signature in this cut-angle family if length requirements are set aside.

For the first assertion construct a graph on the eight slots, joining any two distinct slots whose h difference is an integer of absolute value at most two. The sign involution is an automorphism. In a component fixed by negation, each slot has a path of at most seven edges to its negative. Its value is therefore a half-integer of absolute value at most seven. Keep those values. Other components occur in disjoint pairs, with each component having at most four slots. For each of these pairs, translate one member so its minimum is 10j for a distinct j in {1,2,3,4}, and apply the opposite translation to its negative. Every translated value is integral because a connected component has integral differences. Each translated positive component lies in [10j,10j+6], since paths within it use at most three edges. Negative components lie in the reflected intervals. Distances between these intervals and any fixed component, or between two different translated intervals, exceed two. This move creates no new edges. Original differences are retained within components, as are all tests between the unchanged components. The sign involution is preserved. The resulting maximum absolute value is at most 46.

For the converse choose α₀ strictly between π/2 and π and a sufficiently small positive δ. All eight A[k]=(π−α(u(k))+δ h[k])/2 then lie strictly between zero and β of the corresponding species. A slant with either prescribed exterior angle strictly between zero and β can be obtained by a unique ray direction between the two relevant boundary directions, intersecting both axial sides incident to the removed corner. Scale each corner cut sufficiently small inside a parallelogram of angle α(u(k)), independently at the two removed corners. The reflected angles are their complementary values. No equality of slant or axial lengths is claimed by this realization argument.

This theorem gives a finite replacement for angular-signature enumeration, and it can be combined with the finite length partitions via the triangle rules. It establishes no periodic alternative for the mixed-row family. The 185⁴ raw grid values give a simple bound, but the exact affine arrangement yields a smaller census. The converse concerns angles alone, and joint exact realization remains a separate constraint.

## Exact census by affine restriction

For the eight signed entries there are 28 distinct slot pairs. Test each difference against the five integer targets −2 through 2. Carrying the four independent h entries as coordinates, divide the linear-plus-constant form of each equation by the gcd of its coefficients, with sign chosen to make its first nonzero coefficient positive. These length-five tuples identify proportional forms. There are exactly 80 different normalized hyperplanes. Tests with repeated slots are constant and need no hyperplane.

Starting with the entire four-dimensional coordinate space, visit each nonempty affine intersection of these hyperplanes. Maintain every form restricted to that intersection as a vector of integer coefficients in the still free coordinates and one constant. To impose a further form that is neither identically zero nor constant, eliminate a coordinate with nonzero coefficient using the chosen pivot equation. Multiplying by its pivot coefficient avoids fractions, and normalization avoids growth. An equation that restricts to a nonzero constant cannot define a nonempty child. Every visited intersection is uniquely determined by the set of equations vanishing identically on it, because those equations include its defining equations. Therefore the exact same zero mask need be processed only once. Conversely, imposing all the equations vanishing at a given point reaches a flat with exactly its zero mask. Generic points in every nonempty flat avoid all forms that do not vanish identically, since finitely many proper affine subspaces do not exhaust that flat. The exact census therefore counts every realizable difference signature once, including signatures with arbitrary real h.

The deterministic replay returns 80 hyperplanes and 40,564 signatures without a solver, timeout, or randomness.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-unequal-angular-flats.py

A direct product with length partitions may still be impractical. The common-mark edge search cannot be reused without modification, because the unequal-mark equation uses the species on all three cells of a triangle.
