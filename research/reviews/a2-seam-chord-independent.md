# Independent audit of A2 seam exchange and complementary chord contacts

18 December 2026. **Verdict valid** for the three scoped claims of
[seam exchange](../lemmas/a2-seam-exchange.md) and the patch, omission and
plane obstructions of [chord contacts](../lemmas/a2-chord-contacts.md).
Neither paper proves that any convex pair here tiles the plane. No repair
to either claim is required. The additional side argument below is a
separate cross-check.

## Source and seams

I checked [Akiyama, pp. 1 and 3 of the preprint](https://math.tsukuba.ac.jp/~akiyama/papers/SpiralFibonacci_revise2.pdf)
via the web query “A Note on Aperiodic Ammann Tiles” Akiyama golden bee A2 pdf
markings on 18 December 2026. The 10 and 8 intervals match the two lists
exactly using \(g^4=g^2+1\). Its contact condition includes the subdivisions.
Erasing the marks does not import the paper's matching rule. I have not
independently audited the whole source theorem, which the three finite
obstructions do not need.

I regenerated patches recursively as actual vertices, filtering by the
interior of the inflated L instead of counting singly incident edges.
The order-six positions and 56 interior stars agree. The 20 angle sums
have the stated minor 256 and the displayed unique solution. Reflection
preserves the angle data with intrinsic indexing. The unmarked outcome has
one reflex turn and five convex right turns. Aligning the two outer axes
and using closure gives the stated L, since all six side lengths are
positive. For \(m>n>0\), the x displacement of the proposed lattice
is \((m-n)W+ns>W\). For \(n>m>0\) the analogous y inequality holds.
With opposite signs the offsets reinforce in absolute value. Equal
positive coefficients translate into the upper-right empty rectangle
where boxes intersect. The determinant \(Wt+Hs-st\) gives coverage.
Arbitrary dissections can be repeated this way because the problem allows
partial contacts. The already catalogued example uses the correct
dimensions. No catalog uniqueness claim was needed.

In the variable cut test I specifically tried to leave B6 and B7 uncut.
Both opposite A marks would then require consecutive cuts, forbidden
even with a three-ray junction by boundary interval counts. B's four
intervals on each side must all survive as native sides, so B1 cannot
instead be flattened when B2 or B3 receives the opposite cut. The
five two-face incidences agree independently.

For mobile cuts I recomputed the counterclockwise order at each of the
169 interior faces and matched common arcs by their physical endpoints.
Signs change bank and reverse order. The plus-to-plus distances are 4 or
5 including the initial plus and excluding the final one. Extra isolated
solutions near the boundary would have no implications for the plane.
At three-way junctions with the assumed bounds equality forces all
120°, and at four-way junctions all 90°. The inventory argument survives
independent reflection and arbitrary chord endpoint angles. In particular
the two Qs of 8 cannot put both right corners on a single outer path,
even with a received end strictly inside that arc. The necessary sent
end requires an unused right corner of 18, and 18 has spent all three.

## Full versus partial contacts

For the isolated-right-angle hypothesis a T can have only two 90°
corners on its split bank. The distal endpoints on the perpendicular are
nonright, forcing equal perpendicular lengths. I tried a cascade of new
T vertices on the opposite bank. Its two endpoints opposite nonright
corners cannot be splits in an edge interior. Two interior vertices on
that opposite bank would put two right angles consecutively on the
same edge, and no interior vertex would require a length at least 2.
Thus bank comparisons need only two terms. At a vertex without a
straight sector an unequal initial pair must start at the outer endpoint
of such a two-by-two comparison. Both distal corners must therefore be
right. A pair of equal lengths with a nonright distal corner ends at
another star without a straight sector. The reversed far pair in the
producer preserves both hands, as it should.

For the specified four-piece motifs the 21 totals are distinct. The only
possible leg exchange is a,b across a common perpendicular a. At its
endpoint the required 120° corner incident to c and either d or 1
does not occur. With contacts full, comparing both possible alignments
of the shortest side gives exactly the table. I verified squared distances,
turns, strict convexity, disjointness and flank incidences of all three
recorded packings. They are separate examples. The edge c contradiction
uses the full-contact conclusion, and cannot be transferred blindly to
special parameter values.

## A shorter independent check of failure for every parameter

Projecting closure onto length equivalence classes reproduces the 1,152
templates, nullity counts, two intervals, and 16 internal events for
each. Reversing P in the second gives the first geometry. In that
indexing, among the six values a,b,c,d,D,1 the only extra coincidences
are a=c or b=D, never both. This follows by the affine comparison in
the checker, including equality events with a common summand.

The side D of Q has two 120° endpoints, Q3 and Q4. It must meet a
single full equal side. Neither endpoint can be at a T. An intermediate
split opposite D would require at least two lengths spanning D, too long.
If matched to D, a half turn needs 120° between d,b and reflection
needs 120° between d,d at Q3. The d flank goes to Q2 and the b flank to
Q5, both nonright, so neither flank can mismatch. Neither required corner
exists even at the extra coincidences. If D=b, matching P's b leaves
150° at P1, requiring Q5 with its unit side against a nonunit.
Matching Q's other b leaves 90° at Q5 next to a unit, which no right
angle has. The unit always matches fully by its two nonright endpoints
and minimality. Thus every metric excludes Q altogether. This check is
independent of fixed-point pruning. It does not decide extension of the
P-only lists at a=c.

## Replay

SageMath 10.9, Python 3.12.16 and the original OR-Tools configuration.
All completed without a new cap or randomization. The independent
[checker](a2_recheck.py) does not import either producer.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_seam_exchange.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_chord_metrics.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/a2_recheck.py
~~~
