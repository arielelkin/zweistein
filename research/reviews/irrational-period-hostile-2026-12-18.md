# Hostile review of the irrational-turn periodic cells

18 December 2026. **Verdict: valid.** The [four-placement construction](../searches/irrational-period.md)
gives a doubly periodic tiling for each real `s > 0`. All three
stored witnesses are scaled copies of that construction.

The independent program evaluated the oriented-side pair equalities
at two values of `s`, which suffices since the endpoints and period
vectors are affine in `s`. It checked that each of the 24 directed
sides occurs exactly once. It recovered the area and determinant
identities at three values, which suffice for quadratics. It also
verified strict convexity by expressing the determinant of each
directed side against each nonincident vertex as a polynomial of
degree at most two with nonnegative coefficients and a positive
value at `s=1`. Every such determinant is therefore positive on
the entire claimed parameter domain.

The nonzero translations are independent by their determinant,
and their translates of the four polygons form a locally finite
family. For a generic point, the multiplicity jumps at an oriented
side by one unit with sign dictated by its orientation. The
oppositely directed coincident pairs cancel these jumps even when
additional paired sides are coincident. Generic paths can avoid
vertices and transverse crossings in bounded regions.
The mean multiplicity follows by integrating the sum of all
translated indicators over a lattice fundamental domain. A constant
multiplicity of one off the sides rules out interior overlaps and
local finiteness makes the union closed. The sides therefore permit
neither an overlap nor a gap. The unit phase has infinite order
since a root of unity plus its inverse would make `6/5` a rational
algebraic integer.

The audit matched both prototypes and all four placements in order,
allowing cyclic starting-vertex changes in each recorded polygon.
The original producer replay gave a byte-identical certificate. No
proof changes were needed. The verdict does not rely on the solver
domain or infer quotient minimality.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_december_source_examples.py
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.irrational_period /tmp/arisearch-source-review-rotor.json
mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/arisearch-source-review-rotor.json research/certificates/irrational-period.json
```
