# Two periodic binary-length pentagon–heptagon constructions

18 December 2026. Rows 7 and 45 of the [binary index](obtuse-binary-axis.md)
each admit a strictly obtuse pair with a sixteen-face translation cell.
These are existence results for specified metrics. The question of
periodic alternatives for every tileable metric of either palette stays open.

| Row | Pentagon word | Heptagon word | Side-involution prefix | Atlas ID |
|---|---|---|---|---|
| 7 | 00101 | 0010111 | LTIpNwc5 | obtuse-binary-00101-0010111 |
| 45 | 00001 | 0001011 | LDM4BkM9 | obtuse-binary-00001-0001011 |

The full quotient codes are in the [axis record](../certificates/obtuse-binary-axis.jsonl).
The [verifier](../searches/obtuse_binary_closure.py) decodes both codes
directly. The side involutions match length labels, reverse the oriented
boundary traversal, and have three-corner vertex links. The quotient is
connected in each case.

## Exact coordinates

Write xᵢ=(αᵢ−90°)/90° for the excess at corner i. The twelve corner indices
are the pentagon indices 0 through 4 followed by heptagon indices 5 through
11. Side k leaves corner k in native order. For each triple in the
quotient impose sum xᵢ=1, with multiplicities. Impose sums 1 and 3 on the
pentagon and heptagon respectively. On row 45 additionally set
x₈=0.5214589329344661 exactly. Rational elimination gives twelve affine
forms in x₉, x₁₀ and x₁₁.

Write λ for the length of label 1 and 1−λ for the length of label 0.
For each prototype make the heading of native side zero horizontal and
increase the heading at each subsequent corner i by π(1−xᵢ)/2.
Let F(x₉,x₁₀,x₁₁,λ) be the two components of the sum of the directed
side vectors for each polygon in succession. Use the unique zero of F
in the closed coordinate box of radius 10⁻¹⁰ around the corresponding
rational centre.

| Row | x₉ | x₁₀ | x₁₁ | λ |
|---|---|---|---|---|
| 7 | 0.4683693824300554 | 0.3377400034440946 | 0.4989163118008066 | 0.5163483625730265 |
| 45 | 0.2687103570636353 | 0.5084283239973502 | 0.3172618843842728 | 0.5251709548824921 |

Start each polygon at the origin and use the successive partial sums of
these directed side vectors as its vertices. This definition also gives
algebraic coordinates. Let D clear denominators in the affine forms.
Substituting zⱼ=exp(iπxⱼ/(2D)) for the three free excesses expresses all
headings as Laurent monomials in zⱼ with coefficients in the cyclotomic
field of the 4D-th roots of unity. Use three unit-circle equations
and restrict each zⱼ to the arc corresponding to the specified excess
interval. The arc endpoints are roots of unity since the bounds are
rational. Within this arc the map from the excess interval to the circle
is one-to-one. The closure equations and arc restrictions give a
semialgebraic singleton over the real algebraic numbers. Its coordinates
are real algebraic by quantifier elimination over real closed fields.
The polygon vertices are algebraic expressions in this singleton.

## Closure and extension

For each box X with centre c and radius r, the verifier uses outward-rounded
intervals at 128 bits to bound F(c) and the Jacobian on X. It takes an exact
rational matrix A, the inverse of the rational matrix obtained from the
midpoints of the intervals for the derivatives at c. If q bounds the
operator sup norm of I−A·DF on X and d bounds the sup norm of A·F(c),
the replay checks q<1 and d+qr<r. Thus y ↦ y−A·F(y) is a contraction from
the closed box into itself. Its unique fixed point gives the unique zero.
The upper bounds on q are 1.90×10⁻⁸ and 8.04×10⁻⁸, and those on d are
2.40×10⁻¹⁶ and 1.08×10⁻¹⁵, respectively. All lengths are positive and distinct,
and every excess lies strictly between 0 and 1. Each closed walk with
positive side lengths and strictly positive turns less than π summing to
2π is the boundary of a strictly convex polygon. In particular, relative
to any oriented side, the subsequent edges first have positive cross
product with that side and then negative cross product. The signed
distance of the walk from the side therefore increases and then decreases
to zero, leaving all other vertices strictly to its left.

The edge identifications of the closed polygons give a compact oriented
flat surface. In an edge interior the incident half discs join to a disc.
At each vertex link the three sector angles sum to 360°, giving another
Euclidean disc. The complete simply connected flat universal cover
develops isometrically onto the plane. The orientation-preserving deck
group acts freely on it. Each nonidentity element is a translation, as
a rotation would have a fixed point. Compactness makes the translation
group a rank-two lattice. The lifts of the faces are the claimed tiling.

The [drawing data](../certificates/obtuse-binary-closure-drawings.json) are
generated using development across a spanning tree of the quotient and
identifying a pair of seam offsets whose determinant divided by the
covolume lies between 1/2 and 3/2. Every seam offset is a deck translation,
so this integer index is 1.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/obtuse_binary_closure.py
```

## Row 45 forces the sixteen-face tiling

The row 45 replay also tests every signed length-compatible corner triple.
An interval angle sum that misses 360° excludes the triple. Each remaining
sum is an exact affine identity on the chosen angle space. In every tiling
by these strictly obtuse tiles, three corners meet at each vertex and
edges meet along their entire lengths by the
[whole-edge argument](unrestricted-obtuse.md). Thus the signed stars and
reciprocal-crown filter of the [four-length enumeration](obtuse-four.md)
apply to every admitted tiling. They retain exactly two crowns for each
species. On each side of each crown exactly one crown on the neighbor is
reciprocal, with the neighbor hand specified by the side record.

There are eight states consisting of a crown and a hand. All appear in the
connected sixteen-face quotient. Aligning one tile of any plane tiling
with the same state in the quotient forces its neighbor placements and
crowns, then all tiles by adjacency connectivity. Both polygons have
pairwise distinct native angles within each species, so their native
frames are unique and a translation must preserve species, crown and
hand. In the exhibited quotient each state occurs twice. The replay
propagates directions as rational affine forms in units of π/2 and finds
that the two occurrences of every state differ in orientation by π.
A translation of the tiling must therefore send any chosen tile to
another lift of the same quotient face. Such a translation is already a
deck period. Hence this metric has a unique tiling up to isometry and the
primitive translation cell has sixteen faces.
