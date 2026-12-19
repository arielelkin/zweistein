# Replacing Penrose vertices by trees

18 December 2026. **Bounded computational result**, independent review pending.

Use the 430 complete rhombi of the [five-step sun patch](penrose_spoke_geometry.py).
Each rhombus persists as one polygon, one congruence class per source
species (thin 0 or thick 1). Keep each original contact as one whole side
on both faces. At each complete old vertex allow any dissection of its
cyclic dual link by noncrossing interior diagonals. In primal terms the
old vertex expands to a plane tree, one new contact per diagonal,
one new vertex per region. Do not prescribe directions, lengths or
handedness. All corners must be genuine, and both species must have
at least five sides. No conclusion applies to non-tree replacements,
lost contacts, or extra sides arising from a different construction.

## Incidence test

A dual link has one vertex per incident face in circular order.
The new sides gained there by each face count its incident diagonals.
An n-gon link contributes at most n−3 per face. Summing this bound
over the four links around thin face 11 gives five, and around thick
face 7 gives three (zero-based). Hence the respective total gains k,l
are in 1…5 and 1…3. Assign a nonnegative integer to each face corner
summing to the appropriate gain per face. Restrict each complete link
to exactly the degree rows of all diagonal sets. The enumeration
orders diagonals lexicographically and, after each choice (a,b),
deletes every later (c,d) with a<c<b<d. This deletes exactly crossings,
and stopping at any step includes all partial dissections. Boundary
links with missing sectors are unconstrained. CP-SAT reports feasibility
for (1,1) and infeasibility for the other 14 entries. In particular
this stage does not require the new sides to have fixed native positions.

## Five sides each

Now require a designated new side on each species, up to reflection.
For each oriented prototile with this marked side contract its two
endpoint angles u,v to the single effective sector u+v−1, in straight
angle units. List this first, then the three uncontracted angles in
cyclic order. These four real numbers sum to 2. At an expanded
vertex with d new contacts there are d+1 new vertices, and the sum
of their sector sums is 2(d+1). The effective sectors subtract 1
at each of the 2d diagonal ends, giving exactly 2 at every original
complete link. Each face can use either sense of its word starting
at its unique gain.

With placements frozen this is a rational linear system. Real feasibility
implies a rational solution by elimination. Clear denominators and
divide by the gcd to give eight integer sectors and a positive integer
straight angle h, collectively primitive. Every required sum is 2h.
Modulo four either all sums are 2, or all are 0 and some sector is odd.
The two tests allow arbitrary residues, including negative sectors
represented modulo four. Reverse each native word if necessary to
order positions 1 and 3 by residue. Hand choices on every face restore
both traversal orders. CP-SAT reports **INFEASIBLE in both tests**.
This excludes the designated-side model on this patch even before
requiring lengths or strictly convex corners.

An independent metric relaxation ignores all angles. Color the four
retained sides of each species by arbitrary bits, requiring equal bits
across old contacts. Up to reversal require each word to be no larger
lexicographically than its reverse. Complement all bits if needed before
orienting so the first thin bit is zero. Only the all-zero assignment
survives. Thus all eight old slots would have equal length, since two
different lengths can be separated by a binary coloring. This is
unneeded for the angle obstruction.

## Replay and limits

Run from the root with the locked arisearch environment, default seed,
one worker. The incidence test has no time limit. The two modular
calls have 20 deterministic units each and the metric calls have 10
each. All terminate conclusively. These are solver results without an
independent UNSAT certificate.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_expand.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_lift.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_vertex_metrics.py
~~~

Changing which native side is new among copies of a pentagon changes
the effective word and escapes the second test. No plane existence,
forced hierarchy or general obstruction for such copies follows.
