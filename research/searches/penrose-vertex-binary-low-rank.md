# Binary angle spaces below dimension three

18 December 2026. Exact run complete. All twelve binary pairs are excluded in the stated expansion. The scope is the
[reviewed binary rank setting](../reviews/penrose-vertex-binary-rank.md):
the 430-face whole-side expansion, one gain per tile, genuine
pentagons, exactly two lengths and no periodic singleton. It uses
the twelve allowed binary word pairs conditional on the
[two-length length-incidence result](penrose-vertex-two.md).

## Finite angular cover

Take every surviving thick split kernel and every possible isolated
thin corona. A root represents thick angles and a straight angle in
that rational kernel, with the five thin angles defined by the
corona. Impose the thin angle sum by the same pivot elimination as
the binary rank argument. Earlier basis vectors have straight
coordinate zero, the last has positive straight coordinate, and
each restriction preserves that invariant or else forces straight
coordinate zero. Identity exclusions from the rank argument remain
valid in every dimension. An affine line after normalizing the
straight angle gets an exact rational open-interval test for the
strict angle bounds. At a one-dimensional homogeneous space the
primitive integer point is checked directly for those bounds and
both mixed triple types.

Each length-word automorphism sends corner i to shift + step i
and side i to shift + step i when step is +1, or shift − i − 1
when step is −1. Everything is taken modulo five. These
transformations only relabel corners of one species and preserve
the available placements, all length checks and the angular
exclusions. First keep one thick kernel in each orbit by comparing
rational row spans. For each kept thick kernel subsequently require
only the least thin corona under thin automorphisms. A thick
relabeling may change the corona, which is covered because every
valid corona remains in the domain prior to the independent thin
reduction.

For each remaining subspace apply one of the following steps:

1. Either mixed triple type with no identity in the subspace
   requires one of its length-compatible angle equalities. Branch
   on each distinct nonconstant equality for the type with fewer
   available branches. A nonzero multiple of the straight
   coordinate cannot vanish.
2. If both mixed triple types have an identity, first test the
   compulsory ring. To evaluate identities exactly use the integer
   basis combination with radix `1 + 7 M`, where `M` is the maximum
   absolute basis entry. The coefficients in each region equation
   in that radix have magnitude at most `7 M`. Successive reduction
   modulo the radix proves that the projection has precisely the
   region equalities that are identities in the subspace.
   A failed ring requires at least one nonidentity among the
   all-thick triangle, all-thick quadrilateral and one-thin
   two-thick triple signatures. Branch on every such equation.
3. Otherwise retain the generic projected representative, which
   covers all realizations using only identities in these region
   tables. A realization using any additional equation belongs to a
   restriction by one of the length-compatible signatures of
   [the complete small-link inventory](penrose-vertex-lines.md).
   Branch on all distinct nonconstant equations in that inventory.

Each restriction strictly lowers dimension, and no subset of the
signatures is assumed exhaustive beyond the board links of size at
most five used in propagation. A final ring batch and propagation
check process all emitted representatives. An empty
support proves absence of the angular configuration covered by that
representative. A surviving vector only passes the necessary tests.

## Arbitrary-integer ring and line checks

The proof replay uses Python arbitrary integers throughout the
arithmetic in the ring filter. In its packed integer, one lane per
projection holds the angle values shifted by M, where M bounds all
absolute projected coordinates. The straight coordinate has a lane
value `2*(M-H)`. For d angles, the lane total S equals its target
`T=(d+2)*M` exactly when the region angle sum is 2H. Choose each
lane guard bit G above 14M. The lane values of `S+G-T` and
`G+T-S` are nonnegative and below 2G, with no carry or borrow
between lanes. The first expression has its guard set precisely
when S is at least T, the second when S is at most T. Taking both
guard bits gives equality, and ring intersections and unions use
only these guard positions.

On a homogeneous line with vectors u for the nonzero straight
coordinate and t for the zero straight coordinate, represent an
event by normalized values a on u and b on t with b positive. The
event angle representative is `b*u-a*t`. For each of the mixed
triple groups, an identity allows all parameters. Otherwise the
group allows its finite set of events. Intersect the two group
results before testing isolated points. The all-parameter case
falls through to the generic ring and signature steps.

## Metric gate for isolated vectors

If the two pentagon sums and every region signature satisfied by a
surviving vector have a one-dimensional homogeneous kernel, the
vector cannot be a generic projection of dimension two or higher.
Those generic representatives preserve exactly the identities of
their generating space, so that space would lie in this kernel.
Thus every actual realization covered by this surviving vector
has the listed rational angles up to scale.

For such a vector, let H be its positive straight coordinate and
let z be the canonical primitive `2H`-th root of unity. Orient side
zero in direction 1. To obtain the direction for side i from the
preceding direction, multiply by `z^(H − angle[i])`. Sum the unit
directions for the two side labels to obtain A and B. The closure
equation after setting length 0 to one is `A + r B = 0` for one
common positive real ratio r across both tiles. For B nonzero, the
ratio is therefore forced. The metric checker handles the
zero-coefficient cases separately and compares realness and equality
exactly in a cyclotomic field. Sign uses the canonical algebraic
embedding. A ratio forced to one also contradicts the two-length
hypothesis. At an isolated point, dihedral agreement of every
angle and side label forces the two polygons to be congruent if
they both close, which excludes that point.

For `00001/00001` there is an additional congruence test, including
positive-dimensional signature families. If the signature kernel
identifies the two corner angles adjacent to the unique side
across species, up to interchanging endpoints, align those sides
so both polygon interiors lie in the same half-plane. The adjacent
unit sides are fixed by these two angles. The remaining apex
must lie on two unit circles whose centres are the other two
fixed vertices. Strict convexity puts the apex on the opposite
side of their chord from the common side, which selects at most
one intersection. Hence any two realizations are congruent. The
kernel computation tests the endpoint equalities on every basis
vector of the pentagon sums and generic signature identities.
For remaining lines of homogeneous dimension two, apply the
Laurent-polynomial closure test below.

## Closure on a rational angle line

For a signature kernel of homogeneous dimension two, normalize
the straight angle to one. Choose a varying native angle t as the
affine coordinate. Each angle is then a rational affine function
of t. The intersection of all strict convexity intervals gives
rational endpoints `L,R` with `0 <= L < R <= 1`. Let D clear all
denominators in the ten affine angle functions, let
`zeta = exp(i*pi/D)`, and set `x = exp(i*pi*t/D)`. The directed unit
side vectors are Laurent monomials in x with coefficients powers
of zeta, by adding the successive exterior turns. Sum the
vectors by species and length label to obtain the four Laurent
polynomials A, B, C, E.

Any common real ratio r must satisfy `A+rB=0` and `C+rE=0`.
Consequently `A*conj(B)-conj(A)*B`,
`C*conj(E)-conj(C)*E`, and `A*E-C*B` all vanish. On the unit
circle, conjugation conjugates each coefficient and inverts x.
Clear the least exponent in each nonzero Laurent polynomial.
Since x is nonzero, a nonzero constant gcd in the cyclotomic
coefficient field excludes the line. If all three polynomials
vanish identically, this test leaves the line open.

Otherwise isolate all roots of the gcd in Sage's exact complex
algebraic field using the embedding that sends zeta to
`exp(i*pi/D)`. Keep only unit-circle roots on the open arc from
`exp(i*pi*L/D)` to `exp(i*pi*R/D)`. Its width is at most pi, so
the strict signs of the imaginary parts after division by the
left and right endpoints test precisely this arc. The endpoints
are exact roots of unity. Drop any point where an excluded
supplementary equation holds, detected by the same exponential
at its rational parameter. Test the original two vector closure
equations at every remaining root, including the zero-coefficient
cases, requiring one common positive ratio distinct from one.
A remaining root is reported as open under this gate.

## Batched line and restart options

The optional NumPy `--fast` reconnaissance path handles the common case of an original
three-dimensional thick kernel whose extended thin sum cuts out
a two-dimensional homogeneous space. If the thin sum has no
variable component, it either discards the root or sends it to the
general routine. Otherwise eliminate the first nonzero variable
component. In the resulting line let u be the vector with positive
or negative nonzero straight coordinate and t the straight-zero
direction. If both mixed triple types have identities use the
general routine. Otherwise select a mixed type without identities,
and for each of its equations with values a on u and b on t, take
the unique homogeneous point `b*u-a*t` when b is nonzero. Normalize
its straight coordinate to be positive, test all angle bounds and
the other mixed triple type, and apply the same singleton
exclusions. This covers the same points as recursive restriction
using either mixed type with no identities.

The thick inputs have coefficients bounded by 125. The extension
has bound 625 and the thin-sum evaluations have bound 3500.
Elimination therefore yields coordinates of magnitude at most
4,375,000. A signature has coefficient one-norm at most seven.
An event coordinate has magnitude at most
`14 * 4375000^2`, and the final vectorized signature evaluations
remain below `98 * 4375000^2`, within signed 64-bit arithmetic.

The optional `--metric-first` path tags every angular representative
generated at an exact isolated point. If a vector also occurs as
a generic projection, the generic status takes precedence. For
the exact vectors, the same cyclotomic metric gate may run after
the ring check and before propagation. Rejection counts then
include closure outcomes directly. `--checkpoint-dir` writes
atomic complete logs every 8192 roots and skips existing completed
shards on restart. The main process reports each completed endpoint.
Without that option, redirect the output for each complete shard
to the corresponding certificate log file.

## Replay

The pinned arisearch software, including Sage for the optional metric
check, uses no random seed or search solver. The proof replay
omits `--fast`. Arithmetic then uses Python integers and fractions,
SymPy rational kernels, and Sage exact metric checks.
The [exact archive](../certificates/penrose-vertex-binary-low-rank-exact.zip)
contains this replay's output. The
[reconnaissance archive](../certificates/penrose-vertex-binary-low-rank-recon.zip)
contains output from the original NumPy ring filter or the NumPy
batched path. Angular replay is deterministic.
Check every half-open interval of root indices for every retained
word pair. The default root order has both symmetry reductions.
The third and fourth command arguments are start and stop.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_low_rank.py 00011 11100 0 8192 --metric-first
```

Per-pair root totals after symmetry reduction are

| Thick | Thin | Roots |
| --- | --- | ---: |
| 00001 | 00000 | 1331568 |
| 00001 | 00001 | 2685060 |
| 00001 | 00011 | 1113840 |
| 00001 | 00101 | 1072512 |
| 00011 | 00001 | 375232 |
| 00011 | 00011 | 211640 |
| 00011 | 00101 | 222976 |
| 00011 | 11100 | 113568 |
| 00011 | 11010 | 124800 |
| 00101 | 00001 | 286948 |
| 00101 | 00011 | 346886 |
| 00101 | 11100 | 340400 |

A shard has exhausted its enumerated angular domain only upon
printing its final `complete` line. The metrics replay accepts
only complete disjoint shards and prints their coverage per pair.
An earlier prototype checked the first 10,000 unsymmetrized roots
of 00101/11100 and rejected all three ring-and-triple survivors in
propagation. It is superseded by the symmetry-reduced run.

## Archive verification

The exact archive manifest lists every shard with its pair, root
range, total, and SHA-256. The verifier reconstructs all twelve
root totals and requires a contiguous exhaustive interval for
each pair. A fresh replay recomputes the shards with the exact
ring and the inline Sage metric gate, then compares every log
byte for byte to the archive. Run the separate metric reader to
check the angular survivors and require all twelve exclusions.
The reconnaissance archive retains its original incomplete
intervals and is outside this proof chain.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_archives.py verify research/certificates/penrose-vertex-binary-low-rank-exact.zip
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_archives.py replay research/certificates/penrose-vertex-binary-low-rank-exact.zip /tmp/zweistein-binary-exact-replay --workers 4
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_binary_metrics.py research/certificates/penrose-vertex-binary-low-rank-exact.zip --assert-excluded
~~~

## Result

The exact archive covers all **8,225,430 roots**. The
[metric and coverage report](../certificates/penrose-vertex-binary-low-rank-metrics.txt)
confirms all twelve exclusions. The inline metric gate counts
70,858 rejections across the shards, including repeated
representatives across shards. The remaining 70 unique
representatives are excluded by 43 congruence checks, 24
line-root checks, and 3 constant closure gcds.

The [independent audit](../reviews/penrose-binary-pure.md) checks
the packed arithmetic, event intersections, closure and
congruence predicates. The manifest checker verified every
archived shard against the original, reconstructed the exact
orbit totals, and found no missing or overlapping root range.
The [independent archive review](../reviews/penrose-binary-archive.md)
reproduced all 1,009 shard logs byte for byte, checked all twelve
coverage totals and independently rejected the last 70 representatives.
Earlier [partial metric reports](../certificates/penrose-vertex-binary-low-rank-exact/)
and [reconnaissance reports](../certificates/penrose-vertex-binary-low-rank/)
are superseded by the full report above.

Within the 430-face whole-side one-gain Penrose expansion, exactly
two side lengths cannot give two distinct genuine convex
pentagons with no periodic singleton tiling, conditional on the
existing CP-SAT incidence exclusions. This is a restricted
construction obstruction. The unrestricted two-convex-tile
problem remains unresolved.
