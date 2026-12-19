# Exact continuous closure for rank-two right profiles

18 December 2026. **Necessary-condition search, independent review
requested.** The domain is the 124 SAT rank-two signatures with
both species positive in the [independent incidence replay](../certificates/three-angle-right-flow-review.txt).
The two profile words are 01022 and 01202. Start each native side
0 at heading zero. Write b for the exterior turn at a beta, so
the exterior turn at the single alpha is π−2b. Put c=cos b,
s=sin b, a=1−2c² and d=2cs. Genuine convexity gives c,s>0 and
c²+s²=1. The five unit complex directions, in indexed order,
are

    01022   1, a+id, −d+ia, −s−ic, −i
    01202   1, a+id, −c+is, −s−ic, −i.

Multiplying in order by i for a right turn (exterior turn at
the right interior angle), a+id for alpha and c+is for beta
gives these expressions. Vanishing real and imaginary weighted
sums impose exact closure, with positive native lengths. This
parameter chart permits all convex values of b, including angular
crossings. The test only makes claims about witnesses using the
persistent inventory.

Use the [independent incidence builder](../reviews/three-angle-right-oriented-flow.py)
with the fixed signature. Start a second solver with the polynomial
closure constraints, positive lengths and the exact fixed aliases.
For each satisfying linear incidence model, retain every block
with positive weight. Test the metric constraints of those blocks
in the second solver. If that polynomial system is unsatisfiable,
no witness uses all those blocks at once. Add a clause forbidding
their simultaneous positive weights, and repeat. If the linear
solver returns UNSAT, the signature cannot realize a persistent
witness with both species positive. A SAT return means feasible
incidence and closure have common metric lengths. It does not
test area or embed tiles. Unknown and iteration limit leave the
whole signature open. No untested support is eliminated after an
unknown. Optionally the nonlinear solver uses assumption literals
and derives a core of insufficient bank equations. In that case
a clause forbids simultaneous use of every equation in the core,
regardless of which indexed block supplies the equation.

The length variables of the linear system are independent of all
weights except for the implications from positive block weights.
Thus a nonlinear model on those same active equations and the
length-only base constraints can replace the linear lengths without
changing the incidence vector. Distinct two-side breakpoint prefixes
are already enforced by the alias signature and the builder. Both
solvers are exact; results are solver replays without independent
proof certificates. No metric is asserted to tile the plane.

The default is a 3000 ms timeout per check and ten support
checks per signature. Step counts are zero based, so a first
support's metric decision is marked 0. Outputs are retained for
[00](../certificates/three-angle-right-continuous-flow-00.txt),
[01](../certificates/three-angle-right-continuous-flow-01.txt),
and [11](../certificates/three-angle-right-continuous-flow-11.txt).
Timeout outcomes may vary.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-continuous-flow.py 00
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-continuous-flow.py 01
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-continuous-flow.py 11 --cores

## Results and exact witness

All 124 signatures have retained attempts. The first runs in
shared solver processes encountered a native segmentation fault and
canceled exceptions around the time limits. They were resumed from
the last printed signature using separate processes for each case.
Two canceled child invocations in 01 are retained as solver errors.
Some 11 signatures have duplicate rerun attempts and agree on
their status. Original unknown records did not print the solver's
reason. The `--inspect` option now exposes the linear or nonlinear
reason in the plain, non-core mode. One inspected nonlinear unknown
reported `canceled`.

| Profile | UNSAT | SAT | Unknown | Iteration limit | Solver error |
| --- | ---: | ---: | ---: | ---: | ---: |
| 00 | 5 | 6 | 26 | 1 | 0 |
| 01 | 10 | 10 | 38 | 2 | 2 |
| 11 | 0 | 4 | 20 | 0 | 0 |

An optional `--mixed` switch requires a positive total block
frequency containing both species' indexed side slots. When neither
singleton tiles, every sufficiently large disk must contain tiles
of both species in its interior, by the singleton compactness
argument of the [incidence model](three-angle-right-oriented-flow.md).
A generic path between those interior tiles, staying in the disk,
crosses interfaces without encountering vertices. On the first
species change, the containing ordinary block is mixed. If the
contact is transverse, it instead supplies a mixed internal fan
of a nearby ordinary block. Packing disjoint
such disks establishes quadratic abundance of mixed blocks, up to
enlarging the disk radius by the fixed maximal block diameter.
Thus the switch preserves the necessary condition without assuming
that every relaxed SAT result already has mixed support.

At profile 00 with aliases ((0,2),(5,7)), the first continuous
SAT support consisted of monochromatic blocks. Requiring mixed
support and fixing (sin b,cos b) = (4/5,3/5) gave exact rational
lengths (39,23,39,10,27)/64 and (151,7,151,10,43)/64.
The following command fixes the angle and always requires mixed
support. The index is zero based in the independently replayed
rank-two SAT list for profile 00.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-continuous-flow.py 00 --single 6 --fixed 4/5 3/5

The metric gives the [exact mixed glide-strip tiling](../lemmas/three-angle-right-glide-strips.md).
The same construction proves a periodic singleton escape for
any 01022 polygon with the equal outgoing or equal incoming
right flanks, and likewise for 01202. This analytically removes
37 of the 124 signatures, including 6 of the closure UNSAT
signatures. Combining tests leaves 78 signatures, of which 9
are closure SAT and 69 have an inconclusive solver status.
The mixed witness and singleton result do not decide those
remaining signatures.
