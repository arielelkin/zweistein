# Independent audit of monochromatic paths

18 December 2026. **Verdict valid** for
[the three-edge implication](../lemmas/closed-side-three-edge-paths.md)
and [the short-path tests](../lemmas/closed-side-short-path-tests.md).
No defects requiring repair. This is a direct proof audit.

I assumed the stated trivalent whole-edge honeycomb limit with two
equal-spread colors, a fixed native partition for each species, hand
reversal accompanied by color exchange, one monochromatic corner per
star, and neither species tiling alone. The conclusion reviewed is
existence of a periodic metric alternative and opposite species orders
when every path has length three, including the reduction by excluding
both shorter lengths. The cited collapse and flat development results
serve as dependencies.

## Paths, multiplicities and limits

Both colors occur at each vertex, one twice. Nontrivial monochromatic
components are paths since the collapse gives bounded trees. The sector
bookkeeping can be checked by listing what remains in the retained
triangle. At a deleted double run 0,1 the adjacent surviving sides are
5,2, opposite B′. At a deleted single 3 they are 2,4, opposite A′.
The undeleted double 4,5 gives the angle opposite C′. Reflection or
exchange yields the other cases. Each bend consumes two incidences and
each endpoint has one additional undeleted double corner. The two
remaining path-side incidences are singles, even for one edge.
Summing original interiors, each deleted side costs π from each bank.
The surviving gaps are strictly below π by nondegenerate closure.
This verifies the angle equation without assuming the collapsed sectors
are from different tiles.

The count of paths differs from half the vertex count by O(R) and the
sum of lengths from three halves of that count by O(R), counting whole
paths by any endpoint convention selecting one endpoint. Boundary errors
are controlled by packing in a fixed-width strip thanks to the uniform
bound. If lengths are at least three, total positive excess is O(R).
For any fixed disk size, a separated grid of quadratically many candidate
centers therefore contains one missing all exceptional paths. A diagonal
limit of rooted indexed neighborhoods preserves stars, seams, labels and
length-three components, all local tests. The absence of singleton
tilings still applies on development.

## Possible failures of the square grid

At a star, the two changing tiles touch along the odd-color edge. The
line through their radial segments divides the incident runs by color.
Sectors inside a tile are separated by these segments and their interiors
join precisely along original edges of their run. For three edges, the
first two and last two each have a double on one bank. The banks must
differ or a triple results. A repeated nonconsecutive tile would contain
both endpoints of the middle edge, hence that edge too by convexity and
the planar tiling, or give the forbidden short cycle in the honeycomb.
There are four distinct run nodes. In path order the banks are
(double,single) and (single,double). Traversing the second backwards
gives cyclic alternation. Boundary arcs visit successively a bend, an
endpoint, the other bend and the other endpoint. This verifies disk faces
without a quotient identification. Four squares meet at each node and
the complex is the whole plane. With unit metrics local charts extend
uniformly, for example use radius 1/8 near a vertex within 1/4 of it
and radius 1/16 elsewhere, where at most one seam is crossed. Thus
development cannot omit a finite-distance endpoint. Simple connectivity
and completeness give the square grid.

An east arrow gives double sectors NE, SE. At the eastern neighbor the
two western sectors are single, forcing east. At the northern neighbor
SE becomes single and SW double, forcing west. The other directions
follow by symmetry. Face color alternates, and one choice of opposite
edges as endpoints fixes the neighboring face choices because the
shared edge switches status. Both fields repeat after two steps in
each coordinate. The two endpoints each have one double and one single
sector. Along each double's oriented arc from its endpoint to its
run change, the intermediate bend is the other run change on the
opposite bank. Pairing first with the endpoint single and then with
the opposite double recovers all three original seams. At each bend
the unchanging tile is precisely the double spanning that bend. This
recovers cyclic incidence as well as abstract adjacency.

## Orders and handedness

For word 001011, corners 0,3 are transitions 10 and corners 2,4
are 01. The complementary order reverses all transitions. A grid
edge joins opposite directed transitions since the odd edge is shared
with opposite boundary traversals. Its ends are either 0,3 or both
from 2,4, forcing opposite species orders and a checkerboard of
species. The arrow determines slot 0. A two-step grid translation
preserves the reconstructed cyclic incidence. Any such automorphism
acts on the regular honeycomb by an isometry, determined by one face
and one directed edge, then by adjacency. An orientation-preserving
rotation has finite order there, incompatible with the infinite-order
grid shift. Thus the two independent shifts give a translation lattice.

Length equalities are binary map equalities. Three allowed entries force
four by transitivity, so a proper nonempty table pins or links bits.
One such seam at a star leaves at most two free bits, and the turn
sum then separates even for linked bits. With three full tables each
involved slot is invariant across both hands. The only possible
three-bit issue is the 2,4 transition family. Both species occur there,
so the monochromatic tile shares its species with a transition.
Its invariances A=A′, B=B′ combine with B=B′, C=C′ from that
transition. Congruence fixes the double angle and removes the third
bit. In the 0,3 family the transitions are already hand-invariant.
All reductions may be made identically on lattice translates.
The binary lemma applies even with pins since a closed walk of zero
translation cannot flip parity in a solvable system, and passing to a
finite-index lattice killing the remaining parity characters preserves
pin consistency by lifting paths. The cited development theorem now
applies to actual lengths and angles. No periodicity of the initial
hands was assumed.

## Short-path attempts

For length two both edges opposite the bend's double must be singles,
since neither far endpoint bends and the bend has only one double.
For length one the two runs are singles. A fixed indexed C in a fixed
color determines hand, so like indices traverse oppositely with the
s end facing r or t. The other seams have lengths C′ and B′.
Their transition turns sum to the gap across the deleted C, namely
π−α′. The third tile's interior angle equals that gap. Its triangle
cannot be the primed triangle since α′+γ′ < π. Opposite included
cosines cancel when adding the two cosine laws, yielding the claimed
squared-length identity even for repeated lengths. For unlike indices
one can only infer the stated s-end necessities by this argument.
If C cannot meet any double then it meets a single. At both ends
the two incident tiles change color, forcing isolation, so the partner
C′ must meet a double. Both species occur, as required for the final
per-species test.

No unresolved defect under these hypotheses. These tests do not show
that a passing short path extends, or cover all opposite-order tilings
when shorter paths persist.
