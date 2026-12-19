# Independent review of the golden-seam trimer obstruction

**Verdict: valid within the stated scope.** The tree lower bound holds
for both infinite flows and every valid box-cut flow. The trimer
exclusion applies only to the tested window of the two explicit flows.

The source is a whole-edge honeycomb with three incident cells at
each vertex, every pair sharing a side. Thus a tree has no triple
contact, and no point contact between cells that are not neighbors.
Leaf gluing gives a disk. Every shared-edge endpoint leaves precisely
two source sectors at the boundary, their sum strictly greater than
180 degrees since at most one is right. Two shared edges of the tree
cannot have a common endpoint. This gives exactly 2(n−1) reflex
corners without a collinear cancellation.

I checked Euler’s argument against loops and partial contacts. Adjoining the outer boundary makes the seam graph connected:
the boundary of each convex tile is connected, and the intersection
graph of the closed tiles covering the disk is connected. A degree-two
interior bend would leave a local sector greater than 180 degrees
on one side. Partial contacts have interior degree at least three
when they create a junction. Equality forces exactly one straight
chord endpoint at each reflex corner. An alternating pairing of four
endpoints cannot be disjoint in a disk. Every legal alternative must
have three positively oriented convex boundary rings.

I traced both cyclic branches in the implementation. The central-cell
and first-leaf intersection identifies a whole source seam. When that
pair is {0,1} or {2,3} in the reflex ordering, rerooting at reflex
corner 1 makes the alternative use the two consecutive arcs.
Otherwise the alternative uses those arcs in the original ordering.
The third ring uses the complementary arcs closed by the two chords.
Excluding adjacent leaves removes six of the 15 neighbor pairs.
Both loops include every index from −32 to 32. The necessary support
test may reject candidates without a separate chord visibility test.

Replay:

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_seam_trimers.py
```

The replay returned 38,025 rejected alternatives in each phase.
There were no proof defects or repairs. Cyclic groups, trimers
outside the finite domain, and partitions using more pieces than
the source group remain outside this exclusion.
