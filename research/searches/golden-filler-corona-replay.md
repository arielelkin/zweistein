# First-corona exclusions on golden filler metric lines

18 December 2026. **Exact finite certificate by replay.**
The [implementation](golden_filler_corona.py) screens the real metric
lines defined below. Its surviving local configurations may fail to
extend. No new plane tiling is claimed.

## Exact domain

Take four base metrics, the two regular pentagon metrics in
[the partial-contact result](../lemmas/golden-filler-partial.md)
and the two nonregular pairs from the exact_parameters field of
[the periodic deformation certificate](../certificates/golden-filler-deformed.json).
Keep the base pentagon fixed in each case. For each four-subset of Q
slots with a base length occurring on P, fix the four lengths and impose
the two Q closure equations. Keep the one-dimensional systems and
restrict to positive lengths. There are five lines per base, counted
with their registrations. Every point on the resulting lines passes
the joint shared-slot gate for these pentagons. Each line contains its
base metric. The domain covers real values of the line parameter,
including points outside Q(√5).

## Exact curve partition and necessary tests

For each line, form affine prefixes consisting of zero, every single
length, and every sum of one P and one Q length. The pairwise
equalities of these forms partition the line into cuts and open
intervals. Each positivity, carrier length and prefix-order predicate
is constant on a region. Use the cut itself or one exact sample in
each interval. Coefficients and samples lie in the positive embedding
of Q(√5). The test requires no rationality assumption on actual tile
lengths in an open interval.

The inexpensive filter traverses the Q sides cyclically and retains
feasible pairs of adjacent contact species and endpoint angles.
Any tile touching more than one root side in positive length would
contain a triangle in the root interior by convexity. Thus at a
root vertex the neighbors on the two incident sides are distinct,
and their sectors plus the central sector must be included in a
clean star. A neighbor sector has its native corner angle when the
relevant endpoints coincide, and angle 5 when the root endpoint is
interior to the opposite side. These comparisons are covered by
the prefix partition. The Q3 corner must change species across it.
The filter is a necessary test and relaxes remaining cyclic star
orders and the consistency of the placements across different sides.

The geometric first-corona filter enumerates all carrier poses for
each root side and adds the tiles in cyclic order. It drops candidates
as soon as placed tile interiors overlap, a fully encountered root
corner cannot complete to any clean star, or a root P would pay more
than its one cost. This checks necessary constraints while allowing
unfilled sectors at root vertices. The exact separating axes use
all side normals in the two convex polygons. Reports of survival
are therefore survival of the stated filters, rather than a full
corona completion certificate. An empty Q-root search rules out a
plane tiling by the reviewed clean-limit lemma and the positive
abundance of Q in the parity argument.

## Replay and outcomes

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_filler_corona.py
```

The replay uses the locked Sage and Python versions, no seed and no
solver timeout. Both root types pass for all four periodic controls.
As a geometry and pruning check, the script tests four small exact
perturbations per line, all 80 having positive lengths, and the Q
corona filter rejects all 80. The line result comes from exhausting
the exact prefix partitions, independently of those samples.

| Base | Positive open intervals rejected | Cut appearances rejected | Distinct metrics passing both filters |
|---|---:|---:|---:|
| j=2 regular | 32 | 19 | 4 |
| j=2 nonregular | 234 | 212 | 13 |
| j=3 regular | 25 | 9 | 7 |
| j=3 nonregular | 220 | 196 | 15 |

Point counts are deduplicated within each base. The last column
includes the known control and the replay prints the remaining
exact metrics. For each nonregular base, respectively 12 and 14
non-control points remain after geometry. They have only local
support and could be ruled out by additional neighbors or admit
periodic extensions. The test does establish that all 511 positive
open intervals on the twenty lines are impossible. The lines here
are a small portion of the unrestricted shared-slot family. Extending
the metric partition to higher dimension and efficiently testing
consistency between coronas are the outstanding steps.
