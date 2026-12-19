# Hostile review of the corrected binary contact flow

18 December 2026. **Valid under the formal-contact theorem and the stated
Z3 trust boundary** for rows 13, 14, 16 and 53. The separate hand arguments
for rows 22, 34 and 35 still apply. The conclusion is a conditional
lattice alternative on at most sixteen face orbits if there is any
plane tiling in the stated palette.

## Reflection and native indexing

Write side j for the segment joining native vertices j and j+1. If a
reflection sends vertex j to v−j, then it sends side j to v−j−1.
Its fixed vertex solves 2j=v modulo five, giving j=3v modulo five.
Equivalently compare side labels j+k and j−1−k outward from a proposed
vertex j. There is exactly one surviving axis for every nonconstant
binary pentagon, verified by independently scanning all 30 ordered
nonconstant words. For P=00001 it passes through vertex 2 and the
midpoint of side 4. In order beginning at 2 the sides read 0,0,1,0,0
and the excesses are x₂,x₃,x₄,x₀,x₁. The corrected model requires
either x₁=x₃ and x₄=x₀ or 0<x₁−x₃<x₄−x₀, exactly the reflection
inequality after choosing traversal. The reflection changes only the
native indexing of P. Since the model retains both hands, it imposes
no choice of physical hand per copy. The quotient codes also remain
valid under this choice since they specify concrete trial gluings in
the chosen indexing.

On row 53 the constant word skips this constraint. The regular branch
has its own lattice conclusion. In the nonregular equilateral branch
the three independent order clauses match the referenced ranking with
native order a,d,c,b,e.

The contact graph uses true symmetry edges. Matching angle and length
words under a stated dihedral action determines an actual prototype
symmetry by reconstructing all successive edge vectors. For a reversed
traversal the corner and side offsets differ by one in both the
symmetry-edge and quotient decoders. This is the same index distinction
that caused the original mistake. The reference verifier retrieves
all asserted axis clauses and reconstructs the fixed vertices
directly from word symmetry rather than using the affine reflection
parameter.

## Stars, incidences and quotient blocks

Independent enumeration with ordered native side pairs as sector records
finds 278, 278, 322 and 460 signed stars respectively. Combined reversal
and flip reverse the region traversal without altering any unordered
ray record. The opposite endpoint switches each ray bit and advances
or retreats the corner index within its own polygon. Repeated corners,
coincident native side slots on different tile copies, and ray records
equal to their opposite endpoint are all covered. A PPP star with
three distinct indices has excess less than the pentagon sum of one.

Counting tile excesses and corner incidences in growing squares gives
P+3Q=V+O(R) and 5P+7Q=3V+O(R), hence P=Q+O(R). Positive area and bounded
diameter give both species counts of quadratic order. Thus every corner
frequency per P equals one. At every counted ray the opposite end is
also counted up to the boundary error, which disappears on normalization.
This gives reciprocity. A same-label graph is connected precisely when
one can assign real values so that each nonroot has a neighbor of strictly
smaller value. Finite descent ends at the root and actual graph distances
give the converse.

The quotient cross-check verifies finite orientable involutions and
recomputes the precise corner triples by walking the *inverse*
vertex permutation. The counts by face number are three four-face
codes on row 13, two six-face codes on row 14, no codes on row 16, and
22 four-face plus two eight-face codes on row 53. Matching lengths
and all vertex angle equations yield genuine flat oriented quotients.
Their fixed-point-free orientation-preserving deck actions on the plane
are translations. Thus each blocked code would establish the small
lattice alternative. Exhaustiveness of the quotient list is unnecessary.

For rows 22, 34 and 35, the initial independent checker verifies
eight mixed corners and four homogeneous 00 corners in each palette.
At average four stars per pentagon, even parity forces every positive
star to have exactly two changes. Every positive 0 seam then pairs
endpoints with exactly two homogeneous incidences altogether. The
middle class of native sides with one such endpoint cannot be connected
to the outer classes with zero or two. This deduction does not use a
floating-point test or an SMT answer.

## Results and stale records

Uncapped locked-environment replays for rows 13, 14, 16 and 53 all
returned UNSAT. Z3 resource counts were 907916, 718366, 86861 and
924620 respectively. The verifier below additionally checks the
asserted angular indexing, discrete counts and decoded triples. No
independent LRA proof trace was available.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_binary_flow_fixed.py
~~~

The [first review](obtuse-binary-flow.md) incorrectly endorsed the
original row 16 indexing and quotes the superseded resource count
1031232. Its row 53 result and the hand arguments do not depend on
that branch. The unqualified filenames obtuse-binary-flow.jsonl and
obtuse-binary-flow-tail.txt refer to exploratory computations with the
incorrect axis. Consult the fixed files for corrected bounded outcomes.
The four uncapped contradictions above are the solved scope of this
review. A sampled cap result cannot settle an unfinished row.
