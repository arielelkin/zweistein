# Three registrations of one pentagonal gap

18 December 2026. **Computer-assisted argument. [Independent project review](../reviews/sphinx-gap-cliques-independent.md) passed.** This is a restricted physical extension of [the two-registration result](../lemmas/sphinx-multihub-metric.md). No plane tiling outside the prior constructions is asserted.

## One real offset and one conjugate pair

Adopt the exact [physical hypotheses](../lemmas/sphinx-multihub-metric.md#claim-and-hypotheses) on the unit triangular lattice. Let the offsets be drawn from one real number L and one nonreal number z and its conjugate, with no bound on size. Every hub is the same convex hexagon, or the same pentagon with one flat slot. Every gap is the same convex pentagon obtained by a single collapse, and both other exposed sides have positive length. One can choose any hub or gap registrations satisfying these hypotheses.

**Result.** In any such plane assembly at most two inequivalent gap registrations occur. Hence the earlier theorem gives a periodic alternative with at most four lattice sites. Local congruence alone really does allow three.

### Boundary convention and exact triples

Here the word records boundary order (a,d,c,f,e,b), corresponding to the directed edges uv, vu, vw, wv, wu, uw of a positively oriented triangle uvw at 0,1,ω where ω = exp(iπ/3). Write 2 for L, 3 for z, −3 for its conjugate. A word starts at the collapsed edge, forcing a+d=1 in offset values. The five vertices are

    a, 1+ω²c, ω−ω²f, ω−ωe, ωb.

The only reindexing after fixing this edge is the reflection (Cd,Ca,Cb,Ce,Cf,Cc), where C denotes conjugation. Thus the lexicographically least image uniquely represents a registration.

For L=1/2, z=(2−ω)/6 the words

    (2,2,−3,−3,−3,3)   (2,2,−3,2,2,−3)   (2,2,−3,2,3,2)

give the same pentagon. For L=0, z=(3+2ω)/8 the words

    (−3,3,2,−3,−3,2)   (−3,3,2,3,2,−3)   (3,−3,−3,2,−3,2)

do too. The latter gap is even equilateral. The [integer check](sphinx_slot_integers.py) multiplies the coordinates by 6 or 8, checks every strict supporting line, and identifies the full squared-distance matrices by cyclic reindexing or reversal. In the equilateral case the five squared side lengths after scaling are 19 and the diagonal squares in cyclic order up to reversal are 19,64,49,27,75. The possible contact at the grid site itself was retained.

### Exhaustive geometric test

The [calculation](sphinx_gap_cliques.py) forms a graph on all such gap words for each possible nonempty complementary relation. Only the real self-pair and the conjugate pair can collapse. Each unordered pair of words is tested using real variables for all offsets, requiring distinct values, the specified complement relation exactly, all strict supporting determinants and equal squared distances under one of ten dihedral bijections. Compute in triangular coordinates with quadratic form x²+xy+y². The sum of successive determinants is area in units of the elementary grid triangle. A necessary restriction on the gap is area below one, since a hub and two gaps have total area two in these units. The usual boundary displacement estimate for a growing parallelogram applies since there are finitely many offsets and congruent shapes in each role.

| Complementary pairs | Words | Word pairs | Congruent pairs | Three-cliques | Four-cliques |
|---|---:|---:|---:|---:|---:|
| Real only | 36 | 630 | 22 | 4 | 0 |
| Conjugate only | 56 | 1,540 | 14 | 2 | 0 |
| Both | 63 | 1,953 | 0 | 0 | 0 |

An edge in the graph allows its own offsets. Thus a set of simultaneous registrations must be a clique. In each ordered triangle t<s<v of the graph, intersect the sets of neighbors greater than each vertex. The intersection is always empty, ruling out all larger cliques. Each of the six triples separately passes the joint test with common offsets.

For a proposed support take all poses of all its words. Each boundary segment uses a directed pair of labels. Its reverse must be available across the edge. For each pose take the arc from (a,d) to (b,e). All six neighbors around a vertex require a six-step closed walk, and the first coordinates give a possible hub word up to rotations and conjugate reversal. For the four triples with a real collapse the spoke and edge tests return no hubs. For each of the other triples there are five hub words. For each word take the points ωⁱ qᵢ with qᵢ the i-th offset, and impose nonnegative turns with at most one zero. Impose also the common area equation with both gap terms. There is no solution for any of the ten tests. This excludes every three-word plane assembly without assuming positive density of any registration.

## Enlarging the offset alphabet

The other test uses exactly two distinct gap registrations. It includes a comparison against the earlier four-letter result with two conjugate pairs and a new trial with two real values L,M and one conjugate pair. The hull and gap assumptions are unchanged.

For two independent conjugate pairs, up to renaming, a nonempty complement relation can have one orbit self-complementary, both orbits self-complementary, or the two orbits complementary to each other. For L,M and one conjugate pair there are five choices. The real relation is empty, one fixed point, or an exchange. The nonreal relation is absent or conjugate exchange. Exclude both empty. The search imposes all complements exactly, allowing any real coordinates for the letters. It keeps one representative per pair of words under common letter permutations preserving conjugation and the chosen complement relation. The three-letter graph above uses no such relabeling.

In a mixed assembly the faces must have the edge reversals and six-spoke walks described above. Some side of the first word must face a side of the second, by connectedness of face adjacency. Every wedge between consecutive outgoing labels at a face corner must belong to one of the possible hub words. These tests are valid without assumptions about density, since they use actual occurrences. With at most one hub orbit the [signed one-hub theorem](../lemmas/sphinx-chiral-hubs.md) already applies. Thus the four-letter runs test only pairs passing these conditions with at least two possible hubs.

To speed up rejection, replace each quadratic monomial by a common new real variable indexed by the unordered pair of original variable names. Every geometric solution gives a solution of these linear constraints by setting each replacement to the actual product. Hence an infeasible relaxation excludes the geometric system. A feasible one alone never proves a solution. In particular this relaxation respects disjunctions over the possible congruence permutations.

The comparison run uses this relaxation on gap constraints only and then tests their exact feasibility. For a surviving gap pair each individual hub is tested against those constraints, the common area equation and nonnegative turns with at most one zero. Each pair of surviving hubs is then tested with the same offsets, requiring either exact congruence of the six contact points in cyclic or reverse order, or a zero turn in both hubs. The last alternative may admit spurious cases, since it discards all shape information about the pentagonal hubs.

| Two conjugate pairs | Gap words | Word pairs tested | Linear gap survivors | Actual gap survivors | With at least one candidate hub | Joint hub pairs |
|---|---:|---:|---:|---:|---:|---:|
| One self-complementary | 210 | 214 | 10 | 2 | 1 | 0 |
| Both self-complementary | 312 | 179 | 0 | 0 | 0 | 0 |
| Crossed orbits | 288 | 397 | 1 | 1 | 0 | 0 |

For L,M and one conjugate pair the same relaxation is applied first to the gap pair, then to each individual possible hub, then to each surviving hub pair using the same simultaneous conditions. If the set of individually surviving hubs fails the wedge test the support is discarded. Every surviving joint system goes back to the original real polynomial constraints.

| Real complement | Conjugate exchange | Gap words | Word pairs tested | Linear gap survivors | Pairs supporting two possible hubs and all wedges | Joint systems passed to nonlinear test | Surviving mixed systems |
|---|---|---:|---:|---:|---:|---:|---:|
| Fixed | Yes | 273 | 922 | 3 | 0 | 0 | 0 |
| Exchange | Yes | 300 | 637 | 6 | 2 | 1 | 0 |
| Exchange | No | 196 | 490 | 68 | 45 | 104 | 0 |
| Fixed | No | 120 | 477 | 33 | 14 | 39 | 0 |
| None | Yes | 210 | 384 | 24 | 6 | 30 | 0 |

Thus the two-real-plus-pair trial also forces a single hub orbit whenever two gap orbits occur. The signed result gives a repeat with at most four lattice sites in that case.

For a single gap orbit the [one-template certificate](../certificates/sphinx-sector-subsets.json) suffices. Every plane support contains a positive mask. One may discard masks with at most four sites since they already give the required repeat. When the alphabet has at most one real label, the [earlier audit](../reviews/sphinx-slots-independent.md#independent-one-face-check) applies. When two real labels and one nonreal orbit occur, the only longer mask is mask 6 on template (2,2,4,7,7,4) in the original face convention. Its two hubs are a regular constant word and (−7,4,−7,4,7,4). The regular hub forces the second to be regular as well, and the three 4 contacts determine the center. This would force identical labels.

It matters that the allowed alphabet can be used only in part. With two real labels alone the longer masks are on templates (2,2,2,4,4,4) and (2,2,4,2,4,4). The first has three identical endpoint pairs, violating the collapse count. On the second the longer masks are 97,134,165, each containing both a constant word and a nonconstant word. A congruent nonconstant hub would have to be a genuine regular hexagon. At least three of its six contacts carry one common real label. Its value cannot be zero as the vertices are distinct, and the three points determine the circumcenter at the origin. Successive 60° rotations then force all labels identical. These mask checks are included in [the integer script](sphinx_slot_integers.py).

**Consequence.** In this model, two real values and one conjugate pair with at most two gap registrations and arbitrarily many hub registrations give a periodic alternative with at most four sites. The conclusion needs the existing geometric replacement argument by cancellation of directed boundaries. Three or more gap words on four letters, or larger alphabets with several possible registrations of both cells, are outside the calculation. The examples of congruent triples are finite alternative placements of a gap. Neither example yields an assembly by three such placements.

## Replay and status

Python 3.12.16 and Z3 4.16.0, pinned environment. The retained checks use exact integers, linear real arithmetic and polynomial real arithmetic with assertions on solver answers. No seeds, resource caps or random enumeration. In the linear stage a product not expanded into a scalar and two variables may also be assigned its own free variable, again a relaxation. All stated domains completed, with the five rows of the enlarged-alphabet calculation also runnable separately via the script's run function. Preliminary direct nonlinear searches were interrupted for performance, a timeout diagnostic was discarded and an intermediate linearizer rejected incompletely expanded products. No inference uses those passes. There are no archived solver proof traces. No priority claim is made.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_slot_integers.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_gap_cliques.py three
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_gap_cliques.py four
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_gap_cliques.py extra
~~~
