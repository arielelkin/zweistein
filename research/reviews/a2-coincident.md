# Hostile review of the coincident-open-end model

18 December 2026. **Valid within the stated incidence and angle domain.**
The angular exclusion concerns pentagon–hexagon pairs in the stated two
integer grids on the order-nine A2 board. The six-face obstruction,
which concerns one oriented incidence projection on the order-seven
board, applies to real angles strictly between 60 and 180 degrees,
including adjacent supplements.

Each open arc has two banks. Two distinct same-bank ends leave at most
two opposing marks between them, hence at most three intervals on one
of their two outer paths. This violates the lower bound of four
intervals. A coincidence contributes a single mark in each face and
occupies each bank’s single send opportunity. It excludes a separate
receiver on that arc. Exhausting the remaining possibilities gives
the empty word, one ordinary mark on either bank, one ordinary mark
on each bank in either order, and a coincidence. The reversal and
send–receive exchange fix both doubled ordinary words. A coincident
token is dual to itself only when its angle is a straight angle.
More generally its mate carries the complement to 360 degrees.

I checked the preliminary motif filter by assigning the endpoint of
a local chord to an ordinary send, a coincidence, or a junction of
degree three or four. An ordinary send has one opposing corner. A
coincidence has two opposing chord ends. At a three-junction the
other two banks give either two uncut corners or one cut and an uncut
corner. At a four-junction all other banks are uncut because six
strict sectors exceed 360 degrees. These options give all terms of
the filter. Complement tests preserve closed angle sums, and the
motif enumeration covers both relative hands by reversing one piece
and both absolute hands by reversing both. Every genuine assignment
to the model has an ordinary receiver because a degree-four face
needs at least eight outer intervals and, without receivers, has at
most six marks. The chord path requirement and arc-word constraints
cover both ordering and incidence of ordinary marks.

The patch interval identity follows from counting receivers as
interior ordinary sends plus incoming ordinary sends, and counting
chord ends as hits, interior ordinary sends, outgoing ordinary sends,
and the two kinds of coincidence. The signs in the stated identity
agree with these two counts.

For the saved order-seven incidence, a [separate path walk](
a2_coincident_layout_check.py) starts at each of the two frozen cuts,
visits both directed paths, and obtains their piece species from
their interval counts. It assigns both hands of each shape independently.
This reproduces exactly four distinct symbolic rows at each of the
twelve faces, including the six projected faces. The projected solver
must keep the full local row even on arcs whose mates were removed.
Z3 reproduced the UNSAT result restricted to faces 1, 2, 4, 13, 14,
18 and the stated junction. Sage/PPL independently reproduced all
4096 infeasible terminal branches. The strict feasibility margin
is valid because the finitely many angle inequalities have a positive
common margin exactly when they are all strict. Boundedness makes
vertex optimization sufficient. The two solvers use the same path
enumeration, and the separate walk checks that shared input.

Grid rejection trees replay deterministic domain deletions. A split
covers all values of the selected projection, and a deleted row
fails a necessary arc or junction condition. Leaves require an empty
support test. The supplied tree file requires reconstruction of the
initial domains and intermediate supports.

No repair was needed. The real-angle obstruction rules out the
specified six rows in their relative positions and leaves other
incidences open. The angular model omits polygon closure, lengths,
and global recognizability.

The unmodified grid replay reproduced both rows and all 60 rejection
trees byte-for-byte. The full frozen-incidence Z3 replay also returned
UNSAT. Commands, run from the repository root in the arisearch environment:

~~~sh
python research/searches/a2_coincident.py
python research/searches/a2_coincident_rational.py
python research/searches/a2_coincident_rational.py --core
python research/reviews/a2_coincident_core_check.py
python research/reviews/a2_coincident_layout_check.py
~~~
