# A higher modular test for complementary pentagons

18 December 2026. Analytic draft for independent review. No priority claim
or new tiling. Depends on the [transported sign count](pentagon-corner-parity.md)
and [finite angular signatures](finite-angular-signatures.md).

Take the same genuine pentagons P=AXBCD, Q=XCABD with five distinct common
lengths, no consecutive supplementary angles, and only permutation length
equalities through 2500 combined slots, repetitions allowed. Use any
reflections, contacts and omissions. The following additional test suffices
for the same finite signature reduction of plane tileability and existence
of a nonzero translation. No decision for the resulting samples is implied.

Choose an integer n≥1. Give each indexed side a potential b in Z/(2n),
allowing distinct values for occurrences of the same label. Record the
difference b(previous side)−b(next side) at each corner in the indicated
native word order. Require that every full and half native star in the
purified angular signature sum to zero in these differences. One may
choose the displayed word orders as reference orientations independently
by reflecting a model. After independent additive constants require

* on X,B,C,D the P potentials belong to {0,n},
* on X,B,C,D the Q potentials minus the corresponding P potentials are
  (0,n,n,0) in that order.

There is no restriction on the A potentials beyond the star test. One can
try any omitted label in place of A by cyclic relabeling of P. For n=1 this
is included in weight-two parity. For n=2 both A potentials may be odd,
so the ordinary bit reductions of these potentials can have zero
discrepancy. This does not assert existence of a new realizable stratum.

## Proof

In a purified tiling integrate heights on the tiles with increments fixed
by the requirement that

    H = h_T + ε_T b(side)

agree across each positive contact. Here ε_T is +1 for direct and −1 for
reflected placements relative to the chosen models. Around a vertex the
successive required changes telescope to the prescribed corner sum up to
an overall sign. Reflection reverses both the traversal and ε_T. A flat
sector contributes zero. The dual plane cellulation has these face circuits,
hence every finite closed walk has zero increment by summing enclosed
faces. Thus h exists, as in [angular spin](angular-spin-budget.md).
The value H is constant on a block since successive positive overlaps
connect all its sides.

Set f on Z/(2n) equal to zero on representatives 0 through n−1 and one
elsewhere. Then f(t+n)=1−f(t). Give label A bit zero on both tests.
On X,B,C,D use the test

    f(H−b_P(label)) + c(label)   modulo two,    c=(0,1,0,1),

and its bitwise opposite on these four labels as the second test.
Block comparisons depend only on the label and the common block value.
Consequently permutation blocks pay at least two changes per test after
bank multiplication. On a P tile the first test is c plus the common bit
f(h_T) on those four labels, since negating zero or n has no effect.
On Q it is instead c+(0,1,1,0) plus that common bit. In Q order starting
after A this reads 0101 on B,D,X,C up to complement. Thus on each species
the four non-A slots alternate in each test. The tests each have four
changes and their two unique agreements are at the two different corners
incident to A.

Use good stars, ordinary permutation blocks and free joins on both tests
as in the [weight-two proof](pentagon-corner-parity.md). Interior bank
slots, changing at both ends on both tests, are P's B,C and Q's D,X.
Their outer flanks respectively have labels X,D,B,C with far corners
agreeing on one test. At a free join the transverse bits agree on both
tests. For an ordinary transverse block the two-per-test budget forces
each bank constant on each test, since an interior change would occur on
both banks in addition to the starting change. Unequal labels would
therefore put a bank agreement at a T at each far end. This is impossible
for a good far star of an outer flank. Two outer flanks cannot join,
since a whole match would repeat the same agreeing corner. In this last
step both copies must agree on the **same test**. Indeed their matched
outer sides carry identical bits, and their other incident sides are A
with bit zero.

Each closed walk on the eight directed interior states with ordinary
transverse rays and good far stars uses one outer flank per join by
counting. The forced matches directed from outer to inner are

    P B → Q D → P C → Q X → P B.

Each state has one outer and one inner flank, so the walk follows this
cycle or its reverse. Its counts are multiples of w=X+B+C+D. Closure of
P makes the physical length of w exceed A.

All estimates now coincide with the weight-two proof. For b complete
nonpermutation blocks the two-test budget gives at most 48b+O(R) free
paths after cutting at transverse failures. Deleting their end slots and
erasing simple cycles leaves at most 480b+O(R) residual slots. If h
remain on one block, the two residual lists differ in total length by
an integer multiple of the length of w with multiplier at most h in
absolute value. Restoring those copies gives a nonpermutation equality
with at most 5h slots combined, forcing h>500. Hence b=O(R). The cited
rooted graph and strip transfers require no periodicity of the heights.

## Effectivity

The test need not search unbounded n. On the ten indexed side symbols
take the finitely generated abelian group modulo the angular difference
relations and the constraints that the zero positions vanish and all n
positions equal a distinguished generator z with 2z=0. In particular
the second bullet uses differences of side symbols, and one may try
the sixteen choices in the first bullet. A homomorphism to a cyclic
group of order 2n carrying z to n exists for some n exactly when z is
nonzero in this quotient. Indeed a nonzero element killed by two has
a nonzero projection to some even cyclic factor in Smith normal form,
where it is the unique element of order two. Thus this condition uses
only finite angular data. Projection to the power-of-two part suffices
as well. The argument does not require the potential to lift to an
integer angular deformation.
