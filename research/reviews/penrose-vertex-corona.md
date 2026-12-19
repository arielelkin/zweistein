# Hostile review of the three-length Penrose expansion reduction

18 December 2026. **Valid under the stated dependencies.** The rank-three
exclusion and all 37,928 all-real propagation cases were independently
replayed. The all-real covering proof was audited and its exact mask
generator was shared by both replays. The setting is the prescribed 430-face board, one
whole-side gain per face, one pentagon per species, no adjacent supplementary
angles, and length words AAABC and AABAC in either assignment. The reduction
to those words still relies on the separate palette solver answers.

## Coverage and orientations

The [independent checker](penrose_vertex_corona.py) constructs cyclic
seam-matching sector lists, then joins triplets and quadruplets across a
shared edge to enumerate thick split rows. The lists meet the same shared
edge in reverse cyclic order at its two vertices, but the native sense of
each individual face stays fixed. The thin-face calculation independently
selects the thick sides opposite the five thin sides, then tests direct or
one-corner joins between consecutive thick sides. It verifies 91 and 86
split rows and 428 and 712 isolation rows respectively.

The checker independently reconstructs complete links by following the
neighbor across each incoming rhombus edge. It checks the orientation of
each source face and the existence of both necessary mixed trivalent links.

At degrees 3, 4 and 5, every admissible dissection has zero or one chord.
If two disjoint chords did not cross, each would need an intervening
nonendpoint on its external arc. There is only one nonendpoint in a
pentagon. The verifier constructs the regions directly from the two
complementary arcs and compares every subdivision, including the first
and second native corner labels. It enumerates all 19 ordered species
sequences realized across the board's retained regions and independently
checks that the signature sets coincide, with 297 and 304 signatures
respectively. Both traversal senses are included for every sector.
All 40 tile placement bits are independently reconstructed by consuming
the native five corners in traversal order. At a gain, the region with
the next face in counterclockwise link order sees the incoming tile side
and the first native corner. This fixes the sign convention in the join.

## Exact projection and line coverage

The thick sum, split triangle and split quadrilateral either have rank
three, or the latter rows force a doubled complementary pair. The
computation checks that the pair is adjacent in every dependent split.
For three independent rows, the standard free-column basis made integral
by clearing denominators has coordinates bounded by 125. Each pivot
coordinate is a ratio of two three-by-three minors, so the common
denominator divides the pivot determinant. Hadamard gives the stated
bound, including the free coordinate. The most demanding excluded
comparison substitutes at most six thick angles and three copies of
the straight angle. Its evaluations on the integral basis have magnitude
at most 1125, well inside the radix 10000 bound. Thus cancellation in
the chosen projection cannot accidentally introduce an excluded equality.

Normalizing the straight angle fixes the last free coordinate. If the
last column is a pivot, its coordinate is zero on the kernel. Otherwise
the normalized plane is intersected with the thin sum equation. When
that equation is automatic, every realizable configuration either has
a region sum defining a proper line on the plane or has all retained
region sums identically true. A failing constant cannot occur in a realized
region. The latter case is covered by the rank-three projection even if
the actual point has smaller angle rank. No projected strict inequalities
are needed for that argument, only preservation of the actual equalities
and exclusion of false degeneracy or supplementarity equalities.

On a line, an equation is an identity, impossible everywhere, or true
at just one rational parameter. Grouping by normalized numerator and
denominator partitions all such special parameters exactly. The interval
test uses strict angle bounds. An adjacent supplementary equality either
holds identically or removes at most one point. If an identity mask is
represented by an arbitrary point off the feasible interval, all its
identities still hold there. Extra equalities can only weaken propagation.
Reusing a representative for the same mask or a supermask is therefore
sound. Both mixed triples must occur on the supplied complete board at
trivalent links, where no split is possible.

## Propagation and replay

Each local row must admit a current tile state at every incident face.
The region join enforces matching lengths and angle sums on both sides
of a cut, agrees on native signs, and locates the two corners at a gain
consecutively. Removing a state for lack of support preserves every
realization by induction. Ignoring source links of degree above five and
stopping at a nonempty fixed point would leave a relaxation. Empty support
is a contradiction.

The independent propagation implementation uses ordered native corner
tuples and sets of allowed placements, reconstructs the region tables
from length cycles, then sweeps the board until stable. It shares the
board and the rank-three candidate generator with the original code.
On 126 and 562 cases respectively, it found no survivors. The first
contradictory link sizes 3, 4 and 5 gave counts 64, 6, 56 and 216, 150,
196. These counts depend on sweep order.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_corona.py --propagate
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose_vertex_corona.py --all-real
~~~

Both search and verification use integer or rational arithmetic. The
`--propagate` invocation checks the rank-three cases. The `--all-real` invocation uses the original exact mask
generator and the independent propagator. It has independently completed
all 11,080 thick-AAABC masks, with empty supports at link sizes 3, 4, 5
in 4816, 460, 5804 cases, respectively. Thick AABAC generated 26,848
masks and all independently failed, with counts 10118, 4888, 11842
respectively. The [separate palette review](penrose-vertex-equal.md) covers the one-length
result and the remaining two-length incidence cases. A direct
proof or independently checkable UNSAT certificate for the palette
restriction would remove the key external solver dependency. A next
geometric target is the two-length branch, where equal lengths alone
provide weaker local tables and an additional forcing invariant may
be needed.

For a continuation, the two-length domain can be reduced to the three
thick necklaces 00001, 00011 and 00101 by global relabeling and dihedral
symmetry. Thin may use either constant word or any of the three necklaces
and their complements under the same global labels. For thick words 00001, 00011 and 00101, the split enumeration has
respectively one, zero and three dependent rows with a nonadjacent
complementary pair. For example, when thick is 00001 the split triple
is (0,2,4) and the quadruple is (1,1,3,3). Thus for such surviving
dependent rows the thick normalized space is initially three dimensional. The real-cover argument would need an extra independent
necessary equality or a higher-dimensional arrangement of region equations.
