# Two gap registrations with any number of hub registrations on a small reflected alphabet

18 December 2026. **Status — computer-assisted proof**. [Independent project review](../reviews/sphinx-slots-independent.md#signed-one-hub-and-mixed-hub-proofs) passed. This is a geometric result for a restricted construction model. It includes a [physical six-pentagon example](../counterexamples/sphinx-sliding-slot.md) in which neither pentagon tiles alone.

## Claim and hypotheses

Use the [triangular contact model](sphinx-sector-subsets.md#geometric-application). Relative to a directed edge vw, its endpoint is v + (w−v)z with a complex offset z. The labels are the actual values, identified under equality, with conjugation C permitted under reflection. In addition to the radial results [for hexagonal hubs](sphinx-dual-registration.md) and [pentagonal hubs](sphinx-flat-hubs.md), the following holds for offsets of either of these forms.

* One real number and one nonreal number with its conjugate.
* Two conjugate pairs of nonreal numbers.

Subsets are allowed. There is no numerical bound on the sizes of the offsets. At each lattice vertex take the six outgoing contacts in cyclic order for the hub. These form one convex hexagon shape with six genuine vertices or one convex pentagon shape with one flat contact. Every elementary triangle has one collapsed grid side and two positive exposed segments. Its contacts give one convex pentagon shape, with exactly five genuine vertices. All boundaries are straight chords and given in counterclockwise order. All congruences may reverse orientation.

Assume that **at most two face words** occur up to cyclic shifts by two slots and conjugate reversal. There is **no restriction on the number of hub words**. Every such plane assembly admits a periodic alternative by the same two polygons, with at most **four lattice sites**, hence twelve polygons, per repeat. In fact if two inequivalent face words occur then there is just one hub word up to rotations and conjugate reversal.

The proof below neither infers that a source hierarchy produces a plane nor requires that all tilings by the same shapes respect the grid. A single compatible plane implies a periodic escape. Larger alphabets, extra gap registrations or a different definition of the physical interfaces may evade these hypotheses.

## Direct geometric sweep

Use the two labeled alphabets (2,3,−3) and (3,−3,5,−5). The real offset corresponds to 2, and the conjugate of an odd letter is its negative. Each face has six letters (a,b,c,d,e,f) in the order uv,uw,vw,vu,wu,wv for counterclockwise triangle uvw. Opposite endpoints along a grid edge therefore use slots (0,3), (2,5) or (4,1). A collapse occurs precisely when their sum as complex numbers is 1.

The relation of being complementary is symmetric, single-valued wherever defined and invariant under conjugation. With the first alphabet it can contain {2,2}, {3,−3} or both. With the second it can contain one or both self-conjugate pairs {3,−3}, {5,−5}, or be a matching of the two orbits, either pairing 3 with 5 or pairing 3 with −5, together with the conjugate pair. These exhaust nonempty possibilities. A nonreal number cannot complement itself. Enumerate unordered pairs of distinct face orbits t,s admitting exactly one collapse apiece under some common relation.

Assume both face types occur. All of these tests are necessary.

1. For a face pose, its first and fourth slots give the ordered pair of labels on the first boundary edge. Across that edge the neighbor must admit the reversed pair. This must hold for every posed side. Indeed the poses of an occurring face can be obtained by a grid symmetry of the entire assembly. Some side of t must match a side of s because the edge-adjacency graph of triangular faces is connected.
2. Quotient by all common renamings commuting with conjugation. For each pose (a,b,c,d,e,f) take the arc (a,d) → (b,e). When six such sectors close around a vertex, successive spokes agree on both labels. The six first components give a possible hub word. Compute all such words up to rotation and conjugate reversal. Fewer than two words already gives the desired restriction. Every wedge of t,s, meaning an ordered corner pair (a,b) identified with (Cb,Ca), must occur on some candidate hub.
3. For each remaining face pair, try **every** possible complement relation giving exactly one collapse on each face. Use real variables for all coordinates. In coordinates (x,y) denoting x + i√3 y, the norm squared is x²+3y² and rotation by 60° sends (x,y) to ((x−3y)/2,(x+y)/2). Use ω = exp(iπ/3). The six points of a face at 0,1,ω in order are

       a, 1−d, 1+ω²c, ω−ω²f, ω−ωe, ωb.

   Delete the second endpoint of the collapsed pair. The hub points are ωⁱ qᵢ. Impose pairwise distinct values for the alphabet, conjugation and exactly the tested complement relation. The signed doubled coordinate area is the sum of determinants of successive coordinate pairs. In these units one fundamental parallelogram has area 1, so if G is a gap and H a hub,

       area(H) + 2 area(G) = 1.

   Indeed take growing lattice parallelograms. They contain asymptotically two triangles per vertex, and the finitely many offsets give a bounded boundary discrepancy in width. Total areas differ from those of the corresponding cells by at most a constant times the perimeter. The area equation follows on division by the number of sites. It requires no limiting frequencies of the different poses because all polygons in each role are congruent.

4. Require the two gap areas equal and strictly between 0 and 1/2, and all their successive turn determinants strictly positive. For congruence require equal sums of squared edge lengths, equal sums of squared diagonal lengths, and all pairwise squared distances equal after some dihedral reindexing. The first two equalities are redundant speedups.
5. For each possible hub word require the area equation, positive side lengths and nonnegative turn determinants, with at most one zero turn. Keep a hub if the resulting system still has a solution. Different surviving hubs might require different offset values. If at least two survive and every wedge is supported, check each pair simultaneously with the same offsets. Require congruence of the six points up to dihedral reindexing **or** a flat contact on both hubs. The latter is an intentionally weaker necessary condition because two identical pentagons can place the flat contact differently. Removing a case does not rely on treating their flat contacts as genuine vertices.

The [direct geometry script](../searches/sphinx_multihub_metric.py) uses the explicit complement enumeration, face permutations and closed walks of the separate symbolic checkers. All coordinates remain real variables in exact polynomial constraints, with complement substitutions performed before solving in Z3 QF_NRA. The following table counts face-word pairs before the complement loop and systems after the loop.

| Result | Real plus one pair | Two conjugate pairs |
|---|---:|---:|
| Face pairs reaching geometry | 200 | 457 |
| Distinct complement tests | 339 | 815 |
| Fail the gap areas or turns or the alphabet constraints | 290 | 693 |
| Additionally fail gap congruence | 46 | 119 |
| Fewer than two individual hub candidates | 2 | 3 |
| No pair possible simultaneously | 1 | 0 |
| Surviving mixed cases | 0 | 0 |

Consequently an assembly with two distinct face words uses a single hub orbit. The [signed single-hub result](sphinx-chiral-hubs.md) then gives four sites.

If just one face orbit occurs, start from the [one-template certificate](../certificates/sphinx-sector-subsets.json). Among all retained positive masks admitting the two alphabets here, every array with more than four sites uses exactly two hub orbits. This is checked directly by [the second metric script](../searches/sphinx_chiral_metric.py). There are seven such masks. Test the two hub words of each together with its one face word. Use the same polynomial conditions, including all possible complement choices. Each case is excluded. Thus every physically available one-face support admitting a plane also admits a repeated array of at most four sites. It suffices to check only the retained positive masks since every admitted support contains one of them.

In both branches the [boundary cancellation proof](sphinx-sector-subsets.md#geometric-application) converts the repeated words to a plane tiling. The conclusions concern a repeating alternative. A given assembly need not have this period.

## Separate two-hub combinatorial sweep

A second calculation tests the more specific symbolic design with two inequivalent face words and two inequivalent hub words. It uses the two alphabets and the one-collapse incidence relation above. It does not impose metric realizability. Independent code checks the full symbolic domain and the arrays, including rejections by finite contradictions.

Suppose that no support using a single face or a single hub orbit already works. Each of the four orbits must occur at positive lower density. Otherwise arbitrarily large translated balls missing one yield a plane on a smaller support by diagonal extraction. As in [the one hub argument](sphinx-chiral-hubs.md#finite-reduction), count wedges up to conjugate reversal and take a subsequence of growing squares with convergent frequencies. Let E(q) count wedges in a hub and F(t) count the three corner wedges of a face. For both hub types q,p and face types t,s, the relative interiors of the following two segments must intersect.

    E(q) to E(p)
    2F(t) to 2F(s)

A degenerate segment contributes its singleton. The exact test solves a linear system in two variables in (0,1) by 2 × 2 determinants. For rank one an open range test and proportionality of the equations suffice. The zero system is also admitted. All faces, all hub pairs from their closed walks, and all mixed solutions of this incidence test are considered without quotienting by alphabet automorphisms.

For each balanced support, search finite lattice quotients for a witness and finite graph balls for a contradiction. This uses [the one-hub implementation](../searches/sphinx_chiral_hubs.py) with the union of two hub orbits and **no pinning** of the center. A quotient is accepted only from a full assignment. Infeasibility on a ball excludes a plane. The independent implementation uses directed edge variables and allowed face and hub tables directly in CP-SAT.

| Symbolic sweep | Real plus one pair | Two conjugate pairs |
|---|---:|---:|
| Face pairs | 9,453 | 258,840 |
| Compatible collapse relation | 2,986 | 123,050 |
| Pairs of six-spoke hub words over these | 8,823 | 34,946 |
| Balanced supports | 956 | 4,710 |
| Impossible on radius 1 | 56 | 148 |
| Impossible on radius 2 | 205 | 492 |
| Impossible on radius 3 | 8 | 32 |
| Witness of index 1 | 168 | 312 |
| Index 2 | 322 | 2,634 |
| Index 3 | 69 | 138 |
| Index 4 | 94 | 748 |
| Index 5 | 1 | 0 |
| Index 6 | 10 | 0 |
| Index 8 | 17 | 202 |
| Index 9 | 4 | 0 |
| Index 12 | 2 | 4 |

The [certificate](../certificates/sphinx-chiral-hub-pairs.json) stores rows [alphabet,q,p,t,s,result] in the [producer](../searches/sphinx_chiral_hub_pairs.py) order. Integer results are failed radii. Positive entries give [width,height,shift,rows] with lattice periods (width,0),(shift,height), horizontal coordinate varying fastest. The [separate verifier](../searches/verify_sphinx_chiral_hub_pairs.py) rebuilds the faces from explicit complement choices, unlike the producer which infers complement consistency from choosing one collapsed pair per face.

As a cross-check on physical feasibility, [the second metric script](../searches/sphinx_chiral_metric.py) takes every positive mixed support in this calculation, together with the seven one-face masks above. It canonicalizes by alphabet relabeling and independent poses. Across both groups 1,080 representatives and 1,843 compatible choices of complement relation remain. It tries the simultaneous area and turn constraints without substitutions, then full face congruence, then the relaxed hub test. The respective counts rejected are 1,697, 141 and 5. All 1,843 return infeasible. These metric runs share the distance and rotation code and Z3, so their agreement does not replace independent review.

## Replay and status

Python 3.12.16, Z3 4.16.0 and OR-Tools 9.15.6755, pinned environment. The CP-SAT worker count is one and seed zero. The retained checks use no time limits or random search. All completed and no unclassified outcomes are counted as infeasible. Pilot runs with cutoffs, a version permitting quadrilateral hubs and an interrupted exploratory pass were discarded. No claim relies on them. The algebraic rejections use Z3's exact decision procedure without stored proof traces. No priority claim is made.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_hub_pairs.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_chiral_hub_pairs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_metric.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_multihub_metric.py
~~~

The [six-pentagon control](../counterexamples/sphinx-sliding-slot.md) illustrates the key distinction. The unmarked hub admits two local flat-slot positions and neither atom tiles alone. The six-polygon repeated construction uses a single face orbit and a single hub orbit. For a new attempt on this grid, at least three face orbits or a larger alphabet with multiple hub orbits would avoid the present argument.
