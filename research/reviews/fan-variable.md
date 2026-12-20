# Independent audit of variable roles in pentagon fans

19 December 2026.

## Claim and hypotheses

I reviewed the [variable-role implication](../lemmas/fan-variable.md).
Take two distinct unmarked convex polygon species with at least five
genuine sides each. Suppose one plane assembly has the incidences and
cyclic orders of the triangular, square or honeycomb map, with simple
disks sharing entire sides made of polygonal paths. Each disk has one
interior hub, one polygon per corner, whole spokes and a native coarse
corner strictly inside each sector's outside path. A role is a species
with an ordered hub and corner assignment up to congruence. If at most
four roles occur in total, the pair has a periodic tiling. The periodic alternative
can omit a species, reflect pieces or use other assignments.

I used the [reviewed fixed-role argument](fan-wang.md) when both
species have only one role, and the [imported monohedral
result](../lemmas/pentagrid-pentagon-monohedral-filter.md) for a
single species. The latter uses the external classification for
arbitrary genuine convex pentagons. Its specific pentagrid angle
words play no part here.

## Geometric attacks

I tested for opposite hands used on different disks, a flat join
between arms, and a coarse side on which one disk has extra bends.
Each positive turn inside an arm needs a negative turn at the other
disk's unique spoke endpoint. Since the path is simple, the side
has at most one such positive turn. A sector with p sides contributes
p−4, so equality holds on every side of each disk, all used sectors
have five sides and all spoke endpoints are negative turns. Each
sector's one longer arm determines its neighbor's arm order. Reversing
the path and negating turns preserves this order across every side.

With the common positive turn first, the paths across a joint are
Cᵢ,Bᵢ,Tᵢ,Cⱼ and Cₖ,Bₖ,Tₖ,Cₗ, traversed oppositely. Thus Bᵢ=Tₖ=Rₗ
and Tᵢ=Rⱼ=Bₖ. This gives both triples and all three side comparisons,
as well as the two spoke comparisons within the disks. It also
gives i to l and k to j at the coarse vertices. Around a coarse
corner the incident convex sectors lie in consecutive disjoint
angular wedges and share full bounding edges. Their union is a disk.
Between the original hubs the dual path consists of a spoke,
the common base and a spoke. This checks that the dual does not
introduce a split spoke or any extra polygon. After reflection
the dual role is C,R,H,T,B. Swapping the ordered pair commutes
with every native symmetry, preserving the number of used roles.
This reduces honeycombs to triangles. A fixed base leaves a path
of three other native vertices with only one nonadjacent pair,
so at most two ordered roles per species result.

I checked the four family exclusions against the [six-length source
audit](pentagons-six-lengths.md). The length-count hypothesis of
that theorem is unnecessary for these exclusions. In a reversed
cycle, outgoing sides use the incoming native indices. In the
reflection test with vertices j,t,l,r,h, t and h lie on the same
side of line lr by convexity. Equal angles at l,r and equal lengths
lt,rh therefore take t to h by reflection across the perpendicular
bisector of lr. The point j lies on that axis by jt=jh. In the
opposite direction the bisector at j exchanges t,h and then l,r.

I tried the alternative triangle placements for two equal indexed
angles on pentagons with all corresponding sides equal. For adjacent
angles the three known edges leave one vertex across their chord.
For separated angles the two cut-off triangles determine the two
diagonals, hence the intervening triangle by its side lengths.
Strict convexity excludes collinear corners and fixes the side of
each diagonal for each ear. Both arguments force congruence, so the
checker can bound corresponding equal angles by one. For the special
equilateral case 3p29, with the lemma's notation, the sign of
|jl|²−1 is the sign of d−2 cos(π(C−(1−A)/2)) since d>0. As
d=2 cos(π(1−A)/2), monotonicity on triangle angles gives the sign
of A+C−1, while |jl|=2 sin(π B/2) gives the sign of 3B−1.
Equality would give an adjacent supplementary pair.

## Finite coverage and certificates

I wrote an [additional audit](fan-variable-audit.py) which expands
the keys into labeled ordered pairs of nonadjacent vertices. Each
species has ten such pairs. For both species present with three or
four roles, the raw count for each map is
2·45·10 + 2·120·10 + 45² = 5,325. I removed the orbit of each
listed key under independent dihedral relabelings, species exchange
and, only for squares, interchanging H and C in all roles
at once. The residual sets are empty.

| Map | Size 25 | Size 50 | Size 100 | Size 200 | Size 400 | Orbits |
|---|---|---|---|---|---|---|
| Triangular | 5 | 10 | 17 | 15 | 0 | 47 |
| Square | 1 | 4 | 9 | 13 | 4 | 31 |

Square keys 460 and 470 repeat the orbits of 440 and 430. If native
symmetry identifies poses, one representative per used role suffices
since all angle and length equations are preserved. For each of the
80 keys I reconstructed native vertex orders from the unique common
neighbor of H,C. I compared the resulting roles and every ordered
joint's triple and side requirements with the checker.

The audit independently formed each conditional cell's vertices by
merging the start of each side with the end of its mate. The resulting
edge and angle requirements agreed with the checker on all 1,286 cells.
Every corner has two incidences in this vertex graph, so its connected
components give exactly the circular links, including repeated visits
to a face. If the requirements hold, opposite edge gluings produce
a compact oriented flat surface. The complete simply connected flat
cover of any component is the Euclidean plane. Its free cocompact
orientation-preserving deck group consists of translations and gives
a periodic tiling by the lifted polygons.

For all 996 open records I built square and triangular boards from
vertex coordinates. In a sixty-degree basis at each lattice point,
the two triangles have respective offsets

    (0,0), (1,−1), (1,0)     and     (1,−1), (0,0), (0,−1).

Reverse endpoint pairs give shared sides and equal coordinates give
coarse corners. A table of allowed rows for each constraint stores
a bit for every row supporting each value at each position. Repeated
intersection removes unsupported choices. Branching on every value
of the first undecided sector is exhaustive. In each record at least
one required role was impossible at the stated root. Any incident
face and corner of the infinite abstract regular map can be rotated
and translated to that root, including a downward triangle. Thus
an isolated or zero-frequency occurrence would still suffice to
contradict its obstruction. All six histograms in the lemma agree.

I also checked the Boolean implications. An actual assembly can set
a word variable when any represented word occurs, since merged words
have identical angle multisets and sets of directed transitions.
The joint predicates require exactly the same transition supports
at hubs and corners. Crucially, a blocked open record must be escaped
by some *used* star or edge comparison beyond its allowance. Additional
equalities unused by the assembly cannot invalidate that implication.
The cell clauses instead test the numerical metric directly, since
a periodic alternative can use equalities absent from the assembly.

## Replay

Run from the root with assertions enabled in pinned Python 3.12.16
and Z3 4.16.0, with solver defaults, no seed or explicit timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan-variable-check.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/fan-variable-audit.py

The second command loads checker functions for comparing signatures.
Its orbit expansion, link merging and coordinate-based board search
are independent. Neither command imports a producer.

Both replays completed. The checker returned UNSAT in all 80 cases.
The audited files and SHA-256 digests are

* [Initial](../certificates/fan-variable.json) `ed74515505e5fae995010eaf5fd69b5f49f4791442d399e9109d94f05b1cc09f`
* [Additional](../certificates/fan-variable-extra.json) `23c854997b44c15472ce984e6c3306ad5a6e3e734bf1c21b0a99eaee3cb12b2a`

## Defects, repairs, limits and verdict

No defect found. No repairs needed. The review relies on the cited
monohedral and fixed-role results and on Z3's exact decisions. I did
not replay the full monohedral classification or independently verify
Z3 proof traces. A conditional cell supplies no metric realization.
The argument leaves assemblies requiring five or more roles and
general pairs without this fan witness open.

**Verdict valid** for the stated implication with these dependencies.
