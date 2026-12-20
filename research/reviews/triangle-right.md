# Independent review of observed triangle stars

19 December 2026. **Verdict — valid.**

## Claim and hypotheses

I checked [the triangle lemma](../lemmas/triangle-right.md) for a
congruent nondegenerate indexed triangle with both hands available,
whole-edge matches of equal index and words modulo rotation and
reversal. Every plane witness supplies a set of vertex words sufficient
for a doubly periodic witness with the same matching convention.
Repeated lengths do not identify indices. Reversal is important for
the independent reflection of a central face in the original local
test. The degree-six branch uses the
[separately reviewed rainbow result](rainbow.md).

## Attempts to evade the density argument

The two sectors at each ray labeled i are distinct and cannot have
angle index i. Every other sector of index different from i is
counted this way exactly once, since a face has only one edge i.
This gives common parity of the three corner counts. Each angle
is strictly between zero and π, eliminating degrees one and two.
At degree three the sum would be π. Degree four forces a right angle
or a zero angle, and degree five adds twice one angle to π. Thus
without a right angle the degree excess over six is nonnegative.

For a right triangle with acute angles a and 1/2−a in units of π,
the excess of the second count y over the first x, when positive,
is an even integer r. Then (1−2a)r equals 4−h−x, either two or four,
where h counts right corners. Since 1/2 ≤ 1−2a < 1 the only pairs
of right side and r are (2,4), (4,6), (4,8). These give precisely
the two exceptional parameters. Off them x−y is nonnegative even
if the acute counts are highly nonuniform in space.

In a side-R square mark faces by centroids. Only faces in a collar
of fixed width can alter the counts between whole faces and corners
in the square. Disjoint interiors, fixed area and bounded diameter
bound their number by O(R). Each face contributes three corners,
angle π, and one corner of each index. Each interior vertex accounts
for angle 2π. Both relevant nonnegative integer sums, in their
respective cases, are therefore O(R). For any fixed radius r, the
excluded centers within distance r of defective vertices have area
O(r²R) in the inner square. Taking R sufficiently large for each r
permits disks with radii tending to infinity even for clustered defects.

Normalize a triangle meeting each disk center by a direct isometry
and pass to one hand. For each fixed graph radius in the edge
adjacency graph, only finitely many rooted patches exist. Each side
has two possible endpoint identifications and its neighbor lies on
the opposite side. These patches exhaust metric disks uniformly
over the sequence. A path from the root interior to any target
interior in a bounded disk can follow a generic straight segment
avoiding vertices, meeting at most a bounded number of triangles
by the same area estimate. Taking closures covers boundary points.
A diagonal subsequence thus preserves exact stars at every finite
distance, without requiring that a word of vanishing frequency recur.

## Attempts to break the geometric return

The degree-six surface maps facewise to the equilateral version with
consistent affine restrictions on shared sides. The metric distortion
and its inverse are uniformly bounded on faces and hence on paths by
subdivision, using local finiteness. The new surface is complete,
simply connected and flat, so Euclidean development is an isometry.
Edge propagation gives the triangular lattice. The periodic labeled
pattern on this lattice can use an enlarged period cell to avoid
small-cell identifications. Matching labels make every reglued side
isometric. The missing label at each transition determines the original
angle, even for equal angles.

For the right-triangle maps I also considered loops and multiple
incidences in a quotient. Pairing boundary edges with opposite
traversals gives a closed oriented surface because each vertex link
is a single cycle of corners by the endpoint equivalence relation.
A loop contributes two separate edge ends. Only components whose
every link has angle 2π are used. In either construction compactness
gives completeness and the universal cover develops isometrically
onto the plane. Every nonidentity direct deck isometry acts freely,
so it is a translation. Discreteness and cocompactness force rank two.
This checks global coverage and absence of overlap independently of
any assumed extension of finite open patches.

## Exact independent replay

Run with assertions in the pinned environment (Python 3.12.16).

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/triangle-right-check.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/triangle_right.py

The [independent check](triangle-right-check.py) reads the
[35 maps](../certificates/triangle-right.json) without the search code.
It checks each oriented face, opposing paired sides and indices,
then builds an undirected link graph on the two ends of each edge
and walks its components. All 35 supports differ and each lies in
at least one of the domains below.

I generated proper words by successive increments ±1 modulo three
and tested the closing transition. Starting at 0 or 1 includes every
minimum reading. Actual missing labels give counts and the exceptional
angles are tested in units of π/12. The equal-count case has degree
8−h between four and eight. The exceptional maximum degrees follow
from the smallest angle. All subsets of each domain were tested
individually, including the empty list.

| Domain | Words | Lists | Maps fitting domain | Lists without a map | Maximal such lists |
|---|---:|---:|---:|---:|---:|
| Equal acute counts | 10 | 1,024 | 12 | 19 | 2 |
| a = 1/6 | 15 | 32,768 | 16 | 579 | 5 |
| a = 1/4 | 18 | 262,144 | 31 | 3,252 | 8 |

In the original check, reading away from the face across a given
side at either endpoint gives the opposite sense to that of its
neighbor, independently of the face hand. The other sides of that
neighbor must differ. Sorting endpoints only weakens the necessary
condition. In the independent check I retained both hands and both
ordered endpoints, with all words read counterclockwise. For a face
traversed counterclockwise, a corner starts with the outgoing then
the incoming label. On each directed side, start both endpoint words
at the side by shifting the terminal word once. The adjacent face
must give exactly these words with endpoints exchanged. No advance
test on its other labels is needed. Simultaneous pruning preserves
every actual face by induction. It emptied the face set separately
for every list lacking a map. Both scripts completed with no solver,
seed or timeout.

## Defects, repairs and limits

No defect required repair. No uncertainty remains on the stated
implication. Allowing unindexed partial matches, restricting hands,
or prescribing additional correlations among stars could invalidate
steps of this argument. The reduction of any unmarked pair to these
hypotheses remains separate.
