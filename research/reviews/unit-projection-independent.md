# Audit of the small projection and four equilateral pairs

18 December 2026. **Verdict valid** for the three claims of the
[projection lemma](../lemmas/unit-projection.md). I checked the producer
and terminal routines and replayed all three. I also rederived the
example checks and the crown ranks in [separate code](unit_projection_audit.py).
The exhaustive magnitude and signed multiset generation relies on
the audited producer. There is no independent second generation of
those two lists here.

## Projection

For ranks 8 and 9 the original two-plane needs no relation to the
span of actual deviations. Fix independent coordinate zeros until
two dimensions remain. Repeating equal coordinate forms and restoring
the identically zero coordinates lifts any scalar solution on the
reduced labels into that two-plane. This verifies the nullity argument
even for coinciding forms or repeated entries in a star. Nonzero classes
span two dimensions. Independent rescaling on each line preserves all
collinear constraints, including any pairs with a zero, so at least
J−2 distinct noncollinear triples are necessary. Given one line,
the two exterior endpoints determine the third vector, ruling out
parallel graph edges. Opposite nonzero projection signs rule out odd
cycles. Consequently the first three distinct edges always give three
independent absolute-value identifications. Assuming fewer than four
labels lost in each projection bounds the degree count by 3J−k,
strictly below 3(J−2) for k≥7. For k≤6 the one deleted label leaves
at most five magnitudes, sufficient even at rank eight.

A projected column with all prescribed zeros and the extra anchor zero
lies on a single line. Both signed-magnitude substitutions and actual
signed-label substitutions preserve those zeros, provided the latter
fix the zero label to zero. This proves the two respective minimum
ranks m−1 and s−2, including at the lower inventory ranks. I checked
the exception omitting 000. A sole zero slot must be in the nonzero
anchor class, so its triple cannot annihilate the original two-plane.
In the difference direction case with no nonzero vector killed, the
two actual zero slots make this omission inapplicable. Equating the
two different original vectors cuts the true kernel down to one
dimension and is preserved by signed-magnitude substitution.

The integer elimination in `unit_projection.py` normalizes pivots to
positive values during gap generation. An all-one-sign nonzero
equation excludes strictly positive gaps. The rank m−1 case has one
free gap, and multiplying by the pivot product clears every denominator.
The final candidate loop bound includes the last possible independent
subset. Descending bit thresholds cannot use the same relation twice.
The first one-sided sign reduction is valid even if all magnitudes
have both signs. The added slots enumerate multisets on the signed
support with repetitions, and the absolute sum cutoff is necessary.
In the balance test I checked negative pivots as well as forced zeros.
The tests involve signs of both sides of each transformed equation,
and deleting a forced-zero variable is safe even if other constraints
would eventually exclude more. Only inclusion of true rows is needed.
The replay reproduced the maxima 16, 24 and 40.

## Lifting and shape tests

The deviation span contains one by the pentagon sum and has dimension
two by the [rational exclusion](../lemmas/rational-equilateral-heptagons.md).
Hence the rank-ten kernel really is the two-dimensional space used
for the lifts. Without a split the zero label must represent a nonzero
deviation. Normalizing there and at a maximal label gives two
independent conditions. The fast branch selecting a single basis when
the surviving rank is s−2 is safe since the true subset must span the
same rows. With one split, the original difference is a nonzero
multiple of the kernel direction. The chosen values 0 at the maximal
first part and 1 for the difference uniquely normalize the second
coordinate even if the maximal label itself splits. The collapsed
stars annihilate only multiples of the first component. Therefore
selecting at most one copy of each collapsed row suffices for the
coefficient rank, while every copy is tried as a possible constant.
This last reasoning does require a single split. In back-substitution
the rescaling includes the constant coordinate. Multiplicities are
attached to their transformed vectors during canonicalization. Equal
canonical outputs give rationally equivalent lists by inverting
the two nonsingular basis changes. The replay matched the stored
digest for 4,744 systems.

Solving the pentagon sum leaves an irrational parameter in either
branch. The strict bounds in `pairs` have their directions reversed
correctly for negative slopes. The [equilateral order constraints](../lemmas/obtuse-three-completion.md#ordering-an-equilateral-pentagon)
allow both three-label tie patterns. Distinct affine labels cannot
cross at an irrational parameter. Keeping the closed ends after
ordering only enlarges the tested domain. The frame sums the exterior
turns before each side except the first. For the interpolation test,
π²/72 is less than 1/7, and rounding the error bound up after every
quarter step preserves it. The quadrant reduction for a rounded
heading h uses the remainder of 2h+3S/2 modulo 3S. Its centered
radian argument is (2r−3S)π/(12S), with the correct factor of two
for the doubled heading. Angular error is below 4/S. For the Taylor
recurrence a term error of 3/S propagates to at most
(3/2+1/2+1)/S including both roundings. The remainders at 0.8
are below 1/S since 0.8¹⁸/18! < 1/S. Even summing all term errors
separately on seven sides stays below 1,000/S. Testing the two
coordinate signs independently is valid since the chord remains
strictly on one side of zero when the endpoint test succeeds.
No unresolved interval is removed at maximum depth. The seven-side
permutations use cyclic and reversal equivalence independently on Q.
There were 1,894,352 Q tests and 15 terminal records.

## The four examples and the two different rank hypotheses

The endpoint deletion reverses both signed steps along a ray. Sorting
the three slots loses no choice since reversing cyclic order just
reverses the convention for selecting the signed steps. Identically
zero affine triples exhaust the legal stars at irrational parameter.
The seven empty endpoint systems therefore do exclude tilability.
I checked the factors in the terminal comparison for the inferred
α and β, including the factor two from the first β turn. The strict
turn bounds and monotonicity on the stated intervals make the
pentagon closure unique. A vanishing direction sum and a complete
positive circuit of turns below 90° imply strict convexity. The
positive and reflected faces have reversed boundary matching, and
the connected three-corner links give a closed oriented flat surface.
The simply connected complete development is a plane. Its deck group
acts freely and cocompactly by direct isometries, hence by translations.
The original checks of seam offsets and lattice areas also replayed.

The separate audit multiplies the direction sums by a monomial and
reduces modulo the full octic or quadratic. It checks the weighted
triples, native lifts and projections, unions the vertices at reverse
side endpoints, and enumerates crowns without the producer's oriented
star or endpoint mask code. A neighbor is represented by its native
corner and its signed step in the host direction. For the opposite
host, the middle side reverses and the flanking neighbors move one
step backward and forward respectively in exchanged order. Iterating
this necessary support condition gives the following table.

| Pair | Initial crowns | Stable crowns | Supported stars | Rank |
|---|---:|---:|---:|---:|
| α | 22,784 | 3,840 | 38 | 10 |
| β₄ | 6,160 | 240 | 19 | 8 |
| β₆ | 3,648 | 144 | 21 | 9 |
| β₈ | 4,920 | 40 | 9 | 6 |

Each of the four algebraic balanced sets has rank ten. The three
β examples cannot realize that rank in an actual tiling. For α,
the 34 mirror-expanded lattice stars have rank ten. Disjoint copies
of the finitely many requested vertex neighborhoods can be repeated
in a sufficiently large supercell. The available mirror relabelings
respect every tile there. This proves actual positive occurrence
under the stated numbering convention. No assertion about a minimum
period cell or about the rank with a different numbering convention
is implicit.

All commands completed in the locked environment with assertions
enabled, no randomness and no timeout. I found no defect requiring a
repair. The original classification excludes neither multiple merged
labels on every eligible direction nor arbitrary lower rank.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_run.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_verify.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_motif.py --catalog
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/unit_projection_audit.py
