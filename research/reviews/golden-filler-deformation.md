# Nonregular deformations of the golden filler cells

18 December 2026. The [independent review](golden-filler-gate.md)
confirmed both periodic examples and the fixed-registration count. The examples have IDs `golden-filler-deformed-2` and
`golden-filler-deformed-3`. Both use a nonregular equiangular pentagon
and a 2,3,4⁵ heptagon (angles in units of 36°).

## Exact parameter domain

The calculation fixes the six-face motif, oriented edge directions,
original edge pairings and associated integer period offsets of
[each original cell](golden-filler-realization.md). It retains both
interior edge subdivisions of the heptagons. Coordinates are x and
y/sin(36°) so all linear coefficients lie in Q(√5), with the positive
embedding. The 45 variables are seven lengths of a common heptagon,
20 lengths of four initially independent pentagons, the two coordinates
of each initial vertex, both period vectors and the two distances to
the interior splits along the heptagons. Polygon closure and matched
endpoints give homogeneous linear equations. Pairings are rederived
from the exact cells and must be unique.

To impose pentagon congruence, fix the traversal registration on
the first pentagon and try all ten choices (five rotations times
two directions) for each other pentagon. Equality of corresponding
edge lengths suffices because the pentagons are equiangular.
For each origin, the free rank is 38 on 45 variables. Among the
1000 registrations, the congruent kernels have dimensions 3, 4
or 5, and 64 registrations allow nonregular directions. This
counts registrations, including duplicates under symmetries.
It gives no classification of all resulting metrics up to
congruence or of other incidences and parent motifs.

Every kernel contains the original realization. Near it the lengths,
the splits and the oriented period determinant retain their strict
inequalities. The directed seam pairing then gives constant covering
multiplicity away from edges. It stays one near the original cell:
at a point in an original tile interior outside all boundaries, the
finite local placements vary continuously. Every sufficiently small
perturbation in a retained kernel therefore gives a periodic tiling.

The saved representatives use the first retained registration and
add 1/1000 of the first kernel basis row that changes the ratios of
pentagon sides. Their 45 exact parameters and drawing geometry are in
the [certificate](../certificates/golden-filler-deformed.json).
The verifier checks both samples by exact finite separation tests and
area equality. Coverage follows by the torus area argument in the
original review.

## Catalog comparison

With the shortest pentagon side normalized to one, the longest
heptagon sides are √5+1/1000 and 2+1/1000, respectively. Therefore
the two pairs are inequivalent to each other. Their pentagons are
nonregular, which distinguishes them from the two original cells.
Among 50 catalog records with native face sizes exactly {5,7},
I compared the sorted side lengths of each prototile under this
normalization. The nearest maximum coordinate differences were
above 0.48 for both samples. This numerical screening addresses
prototile similarity.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/golden-filler-deformation.py > research/certificates/golden-filler-deformed.json
```
