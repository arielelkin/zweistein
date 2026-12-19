# Zero-perimeter assignments and the equality case of sign variation

18 December 2026. **Draft for hostile review.** Analytic, no computation.

Assume two genuine convex polygons tile the plane under the unrestricted
rules and neither tiles alone. Fix a tiling with prototype labels and
isometries. Use the real space W of rational-linear assignments on their
lengths closing both lists of side vectors, as in the
[periodic area pencil](periodic-area-pencil.md). Put d = dim W. Let U
be its subspace requiring the sum of assigned values on each prototype
to vanish. For slot i let v_i in U* evaluate its assigned length.
The species spaces are the spans of their respective slot evaluations.

## Rank and variation

For each assignment in U, every prototype on which it is nonzero has
exactly four cyclic changes of sign after zeros are deleted. Both
species spaces have dimension at most two. In particular if d ≥ 5
then U has dimension three or four, each species space has positive
dimension, and there are nonzero assignments supported on each species
separately.

Indeed, list the distinct side directions of a prototype as angles θ_i
in cyclic order. The assigned values annihilate the three columns
1, cos θ, sin θ. If the nonzero signs have 2k changes for k ≤ 1,
place a point α_j in each sign transition arc, strictly between the
two successive nonzero directions. Then

    ± Π_j sin((θ−α_j)/2)

is a real trigonometric polynomial of degree at most k (expand the
even number of factors in complex exponentials). Choose its overall
sign to agree with every nonzero value. This contradicts annihilation.
Hence at least four changes occur. By
[block sign variation](block-sign-variation.md), more than four on
either active species is impossible, since each has uniformly positive
lower quadratic count by compactness, and finite blocks automatically
balance. If the restriction to one prototype had rank at least three,
some assignment still nonzero there would also annihilate cos 2θ and
sin 2θ there. The same separation for k ≤ 2 gives a contradiction.
The dimension assertions follow since dim U ≥ d−2, and all slots
together span U*.

On a pentagon with rank two, every pair of slots is independent.
Indeed any two vanishing at a nonzero restriction would leave at most
three nonzero slots. Further, each of its five gaps can be the unique
unchanged gap for a generic assignment. Make one slot zero, so the
other four alternate, and perturb it to either sign, keeping the others
fixed in sign.

## Uniform exceptional sets

Assume d ≥ 5. In squares of side R ≥ 1 use the plane graph of
[block sign variation](block-sign-variation.md), selecting exactly the
slots with v_i nonzero among tiles whose centroids lie in the square.
Fix any admissible drawing there. All but O(R) walks satisfy the
following simultaneously.

* Their tile gap turn sum Δ is π or 2π. For **every** u in U avoiding
  all the nonzero slot kernels, the number of unchanged gaps after
  bank multiplication is exactly 2−Δ/π.
* Their incidence evaluations span at most two dimensions. At Δ=2π
  they span only one. At Δ=π the tile gaps and block gaps at which
  agreement is possible for some such u have mutually disjoint sets
  of such u.

The total number of incidences on the exceptional walks is O(R).
Also, except at O(R) blocks, the block is finite and complete on its
nonzero slots, has exactly two changes for every such u, and its
incidence evaluations span at most two dimensions. There is **no**
claim that the exceptional blocks have O(R) incidences.

To prove this choose one representative per realized generic sign
pattern on the finite slot list. For each representative, the graph
is identical and every tile contributes four changes. In the notation
of the cited graph proof, let E be the number of exceptional blocks
there (unbounded or incomplete), and h the number of components.
Then the sum of all walk excesses over 2−Δ/π, all complete finite
block change excesses over two, all exceptional block changes and 4h
is 2E. These quantities are nonnegative integers. Since E = O(R),
discarding all positive-excess walks and blocks over the finite list
gives the claimed simultaneous counts. The total Δ on discarded walks
is O(R) since Δ/π is bounded by two plus that walk's excess for any
one representative. Every tile gap costs at least a fixed positive
turn and the walks alternate between tile and block gaps.

On a retained walk, three independent evaluations could be prescribed
signs forcing at least two unchanged gaps. Indeed order their three
occurrences along the walk, fix the first sign, then choose the second
so that all gaps changing on the intervening segment is impossible
(the required sign would be uniquely determined by the bank factors).
Do likewise for the third starting at the second, and perturb to
generic values. The same argument for two independent evaluations
rules them out at Δ=2π. Disjointness follows from the count.

At a retained block list its signed evaluations w_i in cyclic order,
multiplying each by the bank factor. They sum to zero. Form partial
sums starting at zero. If the w_i span dimension at least three,
so do these partial sums and four of them are affinely independent.
In cyclic order prescribe alternating values +1,−1,+1,−1 by an
affine functional on U*. Its linear part, perturbed to generic if
needed, gives alternating signs of the four successive differences,
including the wraparound. Each difference is the sum of the w_i
on its arc, so this gives at least four block changes, impossible.

## Immediate mixed-face obstruction

If A is a rank-two pentagon, a retained walk with an A gap spans
exactly its species plane. Every B incidence on it must therefore
lie in the intersection of species spaces, of dimension at most one.
Any B gap there joins two opposite multiples on this line. Otherwise
that B gap would agree for every generic assignment while the A gap
can also agree. Thus mixed walks require a common line and consecutive
nonzero B evaluations on it after zeros are omitted.

The argument does not bound the area of exceptional faces, nor exclude
mixed blocks where opposite banks never meet in retained walks. It
does not yet imply d ≤ 4.
