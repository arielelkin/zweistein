# Independent audit of AXBCD and YCABD

18 December 2026. **Verdict valid** for the [finite transfer test](../lemmas/pentagon-complement-cycle.md)
with the stated distinct labels, no adjacent supplementary angles, and
short permutation hypothesis. The numerical cutoff remains unevaluated.
I checked the new use of the previously developed sign, rooted-graph
and periodic strip lemmas, taking their general statements as inputs.

## Tests against omitted stars and reflected states

I tried additional T fans, full valence four and reversed labels.
The zero-excess equation requires exactly 2+n−k unchanged gaps for k
corners of total nπ. Thus only k=2,3 at half and k=3,4 at full need
consideration by strict convexity. Equal starting labels match whole
by the simultaneous endpoint. At unequal starts of an ordinary block
neither bank can have just one side by permutation. Equal starting
signs already spend a change across banks and every bank contains
the same sign multiset. If either bank changed internally both would,
exceeding two. Thus equal starting signs force both banks constant.
At a free join the transverse signs agree. A tile agreement at a
mismatched far end doubles the forced unchanged gap and is forbidden.

I wrote a [second encoding](pentagon-complement-cycle.py) using directed
pairs of consecutive edge indices and expanding nested tests directly.
Each fan counts unchanged gaps along its entire signed string, closing
the string differently for a half-fan and a full star. For a whole
match I tried both orders of the given sectors at a three-corner
half-fan. The additional sector can be placed at either free ray and
the two free rays have the same sign when this case applies.
A full link is cut at the known returning ray. For a mismatch I
enumerated both fan sizes independently at both far ends, including
the other outer bank constraint. Every remaining paired ray recurses.
The same second angle vector is used at every chosen equality. In
particular different occurrences of a repeated port type can choose
different continuations. The author's Boolean implications also allow
this because any union of passing types at each depth satisfies them.

I generated states from all directed sides whose two endpoint gaps
change. The only agreeing corners are P3 and Q2 with zero-based
indices after the preceding edge. This gives six states of each
sign. The no-supplement assumption eliminates loops even with
reflections because returning to the same directed state pairs
opposite ends of a single indexed side. The displayed letter map
takes P to CYDBA and Q to XBCDA, reversing the sign and interchanging
species. I regenerated the exceptional orbit by independent dihedral
actions on the ten side indices and optional species interchange,
retaining just maps preserving the entire equality partition, and
tracing each corner as the gap between its transported pair of sides.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-complement-cycle.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-complement-cycle.py

Both completed in the locked environment with no imposed seed or
timeout. Each gave 59 candidate simple cycles per sign, four orbit
vectors, and UNSAT on 1,565 incompatible positive pairs, the joint
opposite-sign query off the orbit, and 637 candidate vanishing
supports. Both rely on Z3 exact linear arithmetic. There is no
standalone UNSAT trace.

## Metric and global checks

At the orbit representative, summing exterior turns gives P headings
0,2,6,7,9 and Q headings 0,6,12,13,15 in eighths of π. In the lemma's
notation P vertical closure gives t(X+B)=r(D−C). Thus P horizontal
closure yields A=s(C+D)+t(B−X)>(s+r)C+(s−r)D>C. The Q vertical
sum requires A=tC−sB−rD<C. This contradiction transports along
each of the checked maps.

In testing collapse I allowed arbitrary zero labels away from the
cycle, either polygon disappearing, repeated limiting directions,
and limit angles at 0 and π. Positive surviving lengths cannot span
an open semicircle and close. A gap of exactly π forces the entire
support onto one diameter by projection onto its normal. A singleton
has gap 2π and fails. This justifies the weak test even when several
successive exterior turns vanish. Pass to a constant finite choice
of witnesses before taking limits. The selected equalities then
hold for an original and limiting vector at once. Compactness
excludes unbounded ratios. Testing each integer bound by the
semialgebraic angular tests on genuine vectors is therefore a
terminating algorithm. Dividing cycle counts by their gcd loses at
most a factor of six, justifying H.

I checked failure charging for long nonordinary blocks. The two
endpoints suffice because the ray always starts between adjacent
native corners. Reverse walks follow single sides. A bad k-star has
excess at least max(1,k−4), so ten times the excess pays both ends
per corner. A good predecessor has at most eight choices. Every
marked free join is identified by its starting T, hence the factor
585 counts even coalescing paths. With d+x+2p≤2b+O(R), marks cost
at most 12870b+O(R), and cutting also at paid nonfree gaps leaves
at most 12874b+O(R) paths. Each path has constant sign, with at
most two end slots removed before cycle erasure and at most six
remaining afterward. Thus the residual coefficient is 102992.
The physical length identity bounds the signed primitive multiplier
by mH on a block with m residual slots. Its nonzero difference would
give a forbidden short relation if m≤103000, so b=O(R).

This controls counts of defective blocks only. The rooted transfer
needs a fixed-depth enlargement, since only bounded-size blocks can
fail its finite tests and each such failure affects boundedly many
roots. Periodic replication excludes any single defective finite
block in the doubly periodic source, with line laps covered by strip
transfer. No uniform bound on all bank sizes, decision of the finite
list, or claim for X=Y follows. No repairs required.
