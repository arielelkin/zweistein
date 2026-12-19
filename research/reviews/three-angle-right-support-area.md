# Independent review of the first-support area calculation

18 December 2026. **Valid at the stated diagnostic scope.** The
reviewed claim is that the bank-area relaxation finds no exclusion
among the first feasible supports tested. The conclusion about the
seven four-dimensional supports is an exact-solver replay.

I checked the closure construction by successively rotating the first
unit side. In particular the third headings of 01022 and 01202 are
respectively `(-d,a)` and `(-c,s)`, and the last two headings of
either word are `(-s,-c)` and `(0,-1)`. The rational substitutions
have denominators dividing powers of `1+t²`, which is positive on
the entire chart. Selecting independent columns and independent
rows of the same matrix yields an invertible intersection minor
over the rational function field. Every larger minor is identically
zero there and stays zero under admissible specialization. Thus all
dimension increases occur among the real roots tested in the
script, and specialization computes the actual rank even when the
chosen minor vanishes spuriously.

I attempted to invalidate the inverse-form calculation by shifting
turn indices, reversing the density ratio, and allowing a negative
clearing factor. A turn at vertex i lies between indexed sides
i−1 and i, exactly the two coordinates used in the code. Its four
inverse-form entries follow by solving the two tangent-line
intersections alongside the sides. The isolated species factors
before positive clearing are 1/r and 1, so multiplying by r
produces the code's factors 1 and r. The sine product d·s is
strictly positive on the whole chart. Rank six of the combined
rows leaves a two-dimensional annihilator after the four closure
annihilators are quotiented out. The turn matrices kill those
four closure rows, so dropping them from the principal-minor test
has no effect. Every two-dimensional spanning pair of remaining
rows is covered by the code. Its diagonals and determinant suffice
for negative semidefiniteness, including a zero diagonal.

The count reconciles as 36 selected supports with dimension at
most three, plus seven dimension-four supports with no chart rank
drops. A valid metric has positive signed area for both species, so
the common positive-length vector supplies the positive direction for
every positive ratio on the smaller spaces. The separately isolated
support likewise has dimension one at its feasible angle.

The prescribed full replay matched the retained output byte for
byte in the pinned environment:

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-support-area.py --area

Two scope points merit emphasis if the result is reused. First, the
seven SAT checks establish that each tested support admits *some*
metric and ratio passing the test. They do not establish that all
realizations pass or that the ratio agrees with the density implied
by a specific feasible flow. Second, the support rows are selected
by a solver model and are not independently serialized in the area
certificate, so a replay with a different solver build can select a
different support. The stable claim concerns the retained replay and
its pinned solver environment. No repairs to the mathematical test
were necessary. This review is of the support calculation and does
not independently reprove the area-signature scaling theorem.
