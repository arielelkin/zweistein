# Compulsory A2 contacts with continuous angles and variable incidence

18 December 2026. **Internal proof and finite computation, fresh audit
pending.** No plane solution. The [acute test](a2-acute.md) required
availability of three motifs. Here the intended shape rule is stronger.
At every PP chord the two receivers are Q, at QQ both P, and at PQ
one of each. This implements the complementary contact target locally.

## A sign obstruction independent of angles

Keep the junctions and movable cuts of [the A2 model](../lemmas/a2-seam-exchange.md).
A face of degree d sends its two chord ends into open arcs, receives r
ends and has no other marks. P has five sides and Q has n ≥ 6.
Each arc has at most one end from each bank. Indeed two from one
would enclose at most two of the other bank and hence at most three
intervals on a path which needs four. This uses the fixed neighbor on
each arc. A piece has 4 or n−1 intervals, so for k pieces Q in the pair

    d + 2 + r = 8 + k(n−5).

List the arcs in positive boundary order. An uppercase P or Q sends
a bend demanding that species on the other side. A lowercase p or q
receives a bend in that piece. To enumerate states, choose the two
sending arcs, choose any receiving subset of size r, and try both
orders at each doubled arc. Insert one junction before each arc. The
two paths from send to send must have the prescribed numbers of
intervals. This fixes the species at every receiving point. Distribute
k uppercase P and 2−k uppercase Q in either order. The opposite arc
must be the reverse with cases exchanged. This argument allows both
hands, arbitrary angles and lengths and both mixed send orders.

For n=6 and r=2 the order-nine A2 patch is impossible. The
[certificate](../certificates/a2-routing.json) gives a 20-face core
and 90 successive reductions. Each triple i,j,m retains at i only
words with at least one reverse partner at j, leaving m words. By
induction no global assignment can lose a word in use. The last
domain empties. This closes the continuous problem **under compulsory
complementarity**. The unrestricted test where the three motifs need
only be available is still open. A direct [real arithmetic attempt](a2_smt.py)
at order eight on the old closed bounds returned UNKNOWN at 180 seconds.

Now vary r independently on every face. This permits A2 neighborhoods
of the same source type to carry different compulsory pairs. The
source incidence still has a route to recognition if the chords and
the legal source neighborhoods can both be recovered. The order-eight
patch fails for n=8,9,10,11 by the same reductions on 9,8,4,5 faces.
For n=7 the certificate branches on one arc at a time after reductions,
recording face, arc, each possible word and its subtree. All 87 leaves
empty, with reduction counts recorded. For n≥12 no Q fits at all since
d≤6 and r≤d, so a Q receiver cannot be supplied either.

With n=6, variable r restores an order-eleven routing of 49 PP, 93 PQ
and 27 QQ. The 169 corresponding words are saved and checked directly.
Only common arcs of tracked interiors are constrained. No extension
is asserted. [State generator](a2_flexible.py), [checker](a2_routing.py).

## Angular test with variable r

The [angle pass](a2_flex_acute.py) takes the same states, tries both
hands per piece and records actual angles at junctions and bends.
Gap sign, magnitude and receiver species must agree across an arc
after reversal and sign change. Every received angle is at most twice
the half-turn minus twice the smallest chord angle. Before matching
arcs, each junction sector must admit completion from the seven outer
angles. After matching, try again with the two paired sectors at each
end, allowing independent completions as in the acute test. Among its
907 feasible angle pairs 186 fail individually, 720 fail arc matching,
one fails paired sectors. Ignoring receiver species gives respectively
186, 671, 45 and five survivors. Each survivor has an adjacent 75° and
105° in P, a type-1 pentagon. No plane claim depends on this observation.

For [finer words](a2_finer.py) use units of 180°/h. Require all angles
strictly between 60° and 180°, chord ends at least 120°, no two angles
including repetitions supplementary, and all three motifs available.
Enumerate up to independent reversals with each polygon having its
required angle sum. The pairs column excludes internal supplementary
pairs, then the motifs column additionally excludes cross supplements.
For the source test alone require each outer value to fit a trivalent
or quadrivalent junction or a chord gap. The next columns partition
those passing this preliminary filter on the order-nine board.

| h | pairs | motifs | local failure | arc failure | paired failure |
|---|---:|---:|---:|---:|---:|
|13|33460|1022|515|345|0|
|14|19359|432|240|192|0|
|15|144318|4404|1201|2671|4|
|16|84656|1008|630|378|0|
|18|289344|3632|1984|1042|0|

## Metric pass independent of A2

Start at the motifs column with **no** junction filter. Take the chord
unit and outer lengths strictly between one and two. No T is possible
since no two sectors sum to 180° and three exceed it. Every contact is
therefore whole. Require availability of the three complementary motifs
with matching incident flank lengths. The [metric code](a2_finer_geo.py)
uses the partition and exact open-box closure algorithms of the acute
test. Adding 12−h to both chord ends only in the old gap routine converts
its constant 24 to 2h. For closure the original angles are used with
z = 2 cos(π/h) and the standard real cyclotomic embedding. Starting at
each feasible partition, merge all possible pairs of classes recursively,
discarding infeasible systems since adding equalities cannot repair
them. Count each angle pair and partition once. Even if a partition
implies additional equalities the actual equality pattern is covered.

| h | motifs | minimal systems | feasible | feasible incl. merges | every corner has a star | endpoint survivors |
|---|---:|---:|---:|---:|---:|---:|
|12|32|386|20|159|0|0|
|14|432|3296|44|496|0|0|
|16|1008|7580|103|902|2|0|
|18|3632|24198|629|4926|28|0|

A star is a cyclic walk of oriented corners, matching length labels
along the shared rays, with total 2h. The walk includes both hands
and **all** valences. For each adjacent pair record the ordered
outgoing and incoming edges, identifying an edge by species, hand and
native side index. At the opposite end the same two edges occur in
reverse order. Delete stars lacking even one such reversed pair in
the star inventory. If a native corner disappears no mixed plane tiling
exists, since reflecting a tiling supplies the other hand as well.
All 30 final records fail after one deletion pass. This excludes mixed
tilings in this bounded design family, including unintended chord
assignments. It does not exclude other angles or other length ranges.

## An exact near miss

Use h=18 and the above z. Put

    a = z²−2                  b = 2z⁵−12z³+17z
    c = −2z⁴+10z²−7           d = 2z⁴−11z²+14

| Piece | angles in degrees | outgoing lengths |
|---|---|---|
| P | 120,70,150,80,120 | a,b,c,d,1 |
| Q | 120,120,80,160,70,170 | a,d,a,c,b,1 |

Start at (1,0) after traversing the unit chord east. At each entry
turn left by the supplement then follow its side. The [exact replay](a2_finer_replay.py)
checks closure, strict convexity, distinct outer classes in (1,2)
and four-tile packings at each PP, PQ and QQ chord. The certificate
gives both cap poses and all vertices. Corner numbering starts at zero.

Every unit chord identifies its mate. The half-turn PP requires two
Q1 caps between a,d. QQ needs two P1 between a,b. PQ needs one each.
The reflected alignment requires a 120° sector between a,a at the
like heads, absent. There is only space for one cap at each end.
Neither singleton can tile. Moreover all eleven corners have admissible
full stars. Besides the chord stars one may use P2 Q4 Q4 Q4,
P3 Q1 Q3, and Q1 Q2 Q2 Q2. Convex pieces lie in their corner sectors,
so matching these cyclic rays gives actual packings.

Yet Q3 needs another 200°. Only 120° plus 80° works. Its c edge
must face P3 and its a edge Q1, meeting along d. Across that a
edge the distal corners are Q2 and Q0. They need 160° between d and
the unit chord. The only 160° corner has flanks a,c, and two 80°
corners cannot meet a unit edge. Thus Q cannot occur. This kills the
assemblies before legal source neighborhoods or a hierarchy can be
forced. A next design should change the local incidence, for example
moving one chord end to a source junction, which changes both the path
budget and the forced receiving stars.

## Replay

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_routing.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_flex_acute.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_finer_replay.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_smt.py
~~~

Python 3.12.16, SageMath 10.9, OR-Tools 9.15.6755, Z3 4.16.0.
The final command is optional and inconclusive. The other checks are
deterministic with no time cap. Omitting the check flags regenerates
the [routing](../certificates/a2-routing.json) and
[metric](../certificates/a2-finer.json) records. Witness generation
uses one CP-SAT worker, default seed and ten deterministic time units.
An exploratory assertion that every sampled metric already lacked a
corner failed on a surviving star system. The retained search instead
records all survivors and checks the opposite endpoints.
