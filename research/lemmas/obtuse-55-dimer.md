# A periodic alternative in binary row 55

18 December 2026. **Internal proof awaiting independent review.**

**Theorem.** Let P be a unit-sided pentagon and Q a heptagon with successive lengths 1,1,t,1,t,1,t for t positive and different from one. Both convex polygons have all angles strictly between 90° and 180°. If the pair tiles the plane under the unrestricted definitions, it admits a tiling with a nonzero translation. Only one period is asserted, since the strip alternative need not supply two.

Assume otherwise. Use the [zigzag reduction](obtuse-55-zigzag.md) to work with a tiling of PP dimers where all unit sides of Q touch P. All PP endpoints use Q corner 1. Take simultaneous limiting frequencies in growing squares per P for the finitely many local types below, indexing every copy in a fixed native frame. Every zero frequency deletion used here is covered by the [formal contact theorem](obtuse-formal-contact.md). In particular no nonempty proper symmetry-invariant subset of P sides may be used exclusively for PP, with all other sides used for PQ, in positive support. Such a subset would disconnect the unit graph.

## Which dimers must occur?

By the [equilateral order](obtuse-three-completion.md) we may write P angles in order as (a,d,c,b,e) with a≤b≤c≤d≤e. The [regular case](regular-multiple.md) already admits a periodic alternative. Write L=b−a, M=c−b, N=d−c, R=e−d. Recall L<N or both vanish, and R<M or both vanish. The adjacent sums in weakly increasing order are

    b+c, a+d, a+e, b+e, c+d.

The absolute endpoint differences on sides 0 through 4 are

    L+M+N, N, M, M+N+R, L+M+N+R.

The two P sides on a PP seam must have equal absolute differences because both endpoints use the same sum S=360°−q₁. Two sides with the same unordered angle pair can only contribute S equal to their adjacent sum. This follows by matching opposite ends if the angles differ, and holds trivially if they agree.

If L=N=0 then a=b<c=d<e. If M=R=0 then a<b=c<d=e. In either case equal absolute differences occur only on sides with the same unordered angle pair, by the list. The value S then selects just one unordered angle pair by the ordered sums (ties have identical pairs). The sides of that type are symmetry-invariant and form a nonempty proper subset used exclusively for PP, impossible.

Suppose now all four gaps are positive. All adjacent sums are distinct. If L=R then **N>M**. Indeed the transverse balances of the equilateral order proof at i=3 and i=4 give, respectively,

    sin((N−L)/2) = 2 sin((c+d−180°)/2) sin(L/2),
    sin((M−R)/2) = 2 sin((c+b−180°)/2) sin(R/2).

These follow by adding the two outer headings about the intervening edge as in that proof. Since d>b and all sine arguments are in the first quadrant the inequality follows.

Thus there is at most one pair of distinct PP side indices with equal absolute differences. If all positive seams pair the same index to itself, S selects a unique side, impossible by disconnection. If all positive seams pair different indices, the two selected sides similarly disconnect the graph. Here P has no symmetry since its angles are distinct. Both kinds must therefore occur.

For M=N the different-index seam would pair sides 1 and 2, forcing S=b+d=2c. This lies strictly between a+d and b+e and can agree with an adjacent sum only if a+e=b+d, i.e. L=R, already incompatible. Therefore L=R, N>M. The different-index seam pairs sides 3 and 0, with S=a+e=b+d. The same-index seam uses side 4. Both have positive frequency.

## Counting three consecutive PQQ corners

Read each P in increasing native order starting immediately after its PP side. The two outer unit neighbors attach by a Q double run, the two inner neighbors by isolated Q units. The three consecutive PQQ angles along this path are as follows.

| Kind | PP side | P angles | Partner kind |
|---|---:|---|---:|
| 0 | 3 | a,d,c | 1 |
| 1 | 0 | c,b,e | 0 |
| 2 | 4 | d,c,b | 2 |

Use local slots 0 through 5 for Q corners in the order (0,2,3,4,6,5). Slots 0,1 come from the double run. Slots 2,3 are the two ends of isolated side 3 and 4,5 those of isolated side 5. Flipping the low bit interchanges ends of either isolated unit, and also exchanges the two outer ends of the double run.

For each kind take the 64 possibilities (u,v,r,t') with u,v in {0,1} and r,t' in {2,3,4,5}. The Q pairs at the three successive PQQ vertices are

    (u,r), (r XOR 1,t' XOR 1), (v,t').

Give each path a nonnegative real frequency. When positive, each of these three pairs must sum with its P angle to 360°. Retain these further constraints.

* After summing over r,t', the frequency at (kind,u,v) equals that at (partner kind,1−v,1−u). Indeed the PP sides traverse in opposite native directions, since the endpoint matches are (b,d) and (e,a) on sides 3 and 0, or (e,a) and (a,e) on sides 4 and 4. At each endpoint the same Q double run presents its complementary slot to the mate.
* Each isolated side occurs once per Q, so total uses of slots 2,3 among r,t' equal those of 4,5.
* On an incident nonunit side the far corner permutation in slot order is (4,2,1,5,0,3) in image notation. The total frequency of each unordered Q pair across all three positions equals that of its image by this permutation on both entries. Every such vertex is counted once, and crossing to the other endpoint is an involution. An absent pair has frequency zero.

All counts are valid for either hand, with only bounded-width boundary errors before taking limits.

## Exact finite exclusion

The [standalone checker](../searches/obtuse_55_dimer.py) contains six explicit oriented gluings, two with four faces and four with eight. The signs list P faces then Q faces in positive or reversed hand starting at native corner zero. The base64 bytes give the zero-based partner involution of sides in concatenated traversal order. The checker verifies equal length labels, involution without fixed points, connectedness and trivalent links by crossing a seam then taking the next side. Thus when all the resulting triples have sum 360°, the compact connected oriented flat surface develops on its universal cover to a lattice tiling by the [flat quotient argument](obtuse-three.md).

The exact linear real arithmetic query uses 192 path variables, the two angle sums, S=a+e, strict ordering, L=R, N>M and the frequency requirements above including positivity of totals of kinds 0 and 2. Absolute angle bounds, further endpoint requirements and metric closure are unnecessary. This relaxation is SAT. For each of the six verified codes require at least one of its triples to fail its angle sum. The combined result is UNSAT. Thus some code works for the actual polygons, a contradiction.

Replay with assertions in the locked environment (Z3 4.16.0, single default QF_LRA solver, no randomized input, no resource cap, completed).

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_55_dimer.py

The checker itself rederives every link from the codes. The exclusion relies on the solver. No exhaustive enumeration of gluings is required. The codes are conditional on the angles of the input shapes. No new realized metric or atlas example is claimed.
