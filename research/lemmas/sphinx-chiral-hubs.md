# Two face registrations with a reflected label alphabet

18 December 2026. **Status — computer-assisted proof**, checked by a second implementation by the same author. [Independent project review](../reviews/sphinx-slots-independent.md#signed-one-hub-and-mixed-hub-proofs) passed. This extends [the unsigned two-template lemma](sphinx-dual-registration.md).

## Claim

In the [triangular signal model](sphinx-sector-subsets.md#motivation-and-statement), allow any involution C on letters. Suppose one hub word q is used up to rotation and conjugate reversal, and at most two face words t,s up to even cyclic shifts and conjugate reversal. Any plane assignment admits a doubly periodic alternative with at most **eight grid sites** per period cell. For the physical implementation by a pentagonal gap with one collapsed side per face, at most **four grid sites** suffice.

Here each directed edge bears one letter. A hub reads its outgoing labels in cyclic order. A counterclockwise face uvw reads uv,uw,vw,vu,wu,wv with each ordered pair indicating a directed edge. An off-axis physical seam end can be encoded as v + (w−v)z with C acting by complex conjugation on z. When the letters are the actual offsets, identify labels with equal values and include conjugates, even if not used. Assume that the patches filling the allowed words have the common interfaces specified in [the geometric application](sphinx-sector-subsets.md#geometric-application). Its boundary-winding argument then gives a periodic tiling. The four-site special bound concerns a positive-area pentagon per gap whose two endpoints coincide along exactly one edge of the triangle and whose other two exposed edges are positive. One such assembly suffices to rule out shape-only aperiodicity of the resulting pair.

The theorem requires neither a hierarchy nor a locality assumption on the derivation of the labels from a source. It does assume a single hub orbit, even for shapes with several possible placements.

## Finite reduction

The unsigned case is [covered separately](sphinx-dual-registration.md). If there is a one-face solution, the [single-template bound](sphinx-sector-subsets.md) gives at most four sites. Otherwise the two face words occur with positive lower density, since arbitrarily large translated balls missing one word would give a single-template assignment by diagonal extraction. Take a subsequence of growing squares on which the proportion p of faces of type s converges, so 0 < p < 1.

A **wedge** here identifies the ordered pair (a,b) with (Cb,Ca). These are the correct alternatives under reflection even when (b,a) is inequivalent. Let E(q) count the six cyclic adjacent pairs in q by wedge class. Let F(t) count its three consecutive blocks of length two by wedge class, and use the same definition for F(s). Each hub wedge belongs to one face. Counting in growing squares gives the exact incidence equation

    E(q) = 2(1−p) F(t) + 2p F(s).

Boundary errors are linear in the square width. Every corner of a face therefore uses a wedge of q.

Normalize each involution orbit in order of first use. Orbit i, starting at 1, has either the fixed letter 2i or the pair ±(2i+1) with first occurrence positive. The 763 normalized hub representatives with a paired letter are obtained by taking the smallest normalized image among all twelve poses. For each q form t,s from all triples of directed wedges and identify their six poses, respecting the same letters in all words. Use unordered pairs of distinct face orbits. No separate quotient by residual relabelings of the hub is taken.

The incidence equation is tested by checking whether E lies in the open segment between 2F(t) and 2F(s), including their common value for equal endpoints. A hub can be put in the specific pose q at the origin by an isometry of the whole assignment. At each of its six corners choose a permitted face pose, checking that the return label on each spoke is the same on its two sides. This deletes cases with no closed ring of face sectors.

| Outcome | Instances |
|---|---:|
| Incidence equation satisfied | 233,750 |
| No closed ring of face sectors | 218,076 |
| Enclosed faces and hubs of the radius-one ball fail | 1,012 |
| Radius two fails | 132 |
| Positive array, index 1 | 846 |
| Positive array, index 2 | 6,457 |
| Positive array, index 3 | 4 |
| Positive array, index 4 | 7,219 |
| Positive array, index 8 | 4 |

For the surviving 15,674 instances, use one variable from the twelve or fewer hub poses per site. The three corners of a face specify an allowed table constraint. Propagate supports, then search each value of a smallest nonsingleton domain. On a period quotient, equality of repeated variables in a face constraint is required. On a ball, the central hub may be pinned to q. A periodic witness proves existence and ball failure rules out a plane assignment. The sweep tries all Hermite forms of each index successively, checking radii 1 and 2 after indices 2 and 3. All cases finish by index 8. This upper bound does not require the indices to be minimal.

## Geometry at index eight

The four exceptional arrays cannot be needed in an actual pentagonal-gap assembly. In each row below, take letters c,d from different paired orbits, write a bar for conjugation and let a be real. The columns give one of the two required triangle templates and its obstruction. The three unordered endpoint pairs of a word are its slots (0,3), (2,5), (4,1). A side collapses exactly if these two offsets add to 1.

| Certificate labels | A required face word | Reason it fails |
|---|---|---|
| a = 2, c = 5 | (−5,−5,2,2,2,5) | Every pair contains one real and one nonreal letter. |
| c = 3 | (−3,−3,3,3,3,−3) | All three pairs are conjugate pairs from the same orbit. |
| c = 3 | (−3,−3,−3,3,3,3) | The same three conjugate pairs occur. |
| c = 3, d = 5 | (−5,3,−3,−3,5,−5) | Each pair is {−5,−3} or {5,3}. |

In the last three rows all three sides collapse together or none does. No row has exactly one collapse. A one-face solution already had the four-site bound. Hence in the physical case the remaining certificates use at most four sites, or twelve atoms when there is one convex atom per cell. This uses actual offset values as labels and allows arbitrary real coordinates. No existence of any particular two-polygon tiling follows.

## Record and replay

The [producer](../searches/sphinx_chiral_hubs.py) writes [a certificate](../certificates/sphinx-chiral-hubs.json) with rows [q,t,s,result] for each incidence-compatible case passing the spoke test. Integer 1 or 2 denotes the failed graph-ball radius. A positive entry [w,h,b,array] uses periods (w,0),(b,h), with the horizontal coordinate varying fastest. The [separate checker](../searches/verify_sphinx_chiral_hubs.py) reconstructs the hub alphabet by six-position partitions and relative signs. For each hub it selects multisets of three wedge classes. Trying all p = j/d with 1 ≤ j < d ≤ 6 is sufficient since a differing coordinate in the doubled face counts determines such a fraction. Equal endpoints permit p = 1/2. All orderings and orientations of both triples are then admitted up to the face symmetries. The checker enumerates spoke cycles directly, checks each array in all six directions at every site and imposes direct tables on directed edges of balls using CP-SAT without pinning a center. Both runs completed with matching counts. Negative cases rely on two independent implementations without SAT proof traces.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_hubs.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_chiral_hubs.py
~~~

Python 3.12.16 and OR-Tools 9.15.6755, single solver worker, seed zero, no time limits. No external classification theorem and no novelty claim. This argument alone gives no classification with two hub registrations and two face registrations together.
