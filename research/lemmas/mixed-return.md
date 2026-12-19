# A pentagon and a higher polygon in small substitution images

18 December 2026. Draft for independent review. This argument uses a
finite real-linear computation. All claims concern ordinary whole-copy
dissections. No plane tiling is assumed to obey any rule.

Let P be a genuine convex pentagon and Q a genuine convex n-gon with
n≥6. Suppose for some λ>1 both λP and λQ admit partitions into
isometric copies of P and Q, each image using both species. Arbitrary
partial contacts and reflections are allowed. Then either a species
admits a periodic singleton tiling or **each image has at least eight
children and λ²≥8**. In particular this covers irrational positive
conjugate area inflation because a two by two nonnegative integer matrix
with irrational eigenvalue and positive determinant has all entries
positive. No claim concerns zero entries or general tilings.

Assume P has no adjacent supplementary angles, since otherwise
[half-turn doubling](two-angle-pentagon-pair-cairo-reduction.md) suffices.
We use two finite image sizes only.

## Topology with six or seven children

Both images have at least six children by the
[forest and minimum size bounds](six-child-topology-substitution-consequences.md),
since each contains its own species. For F=6 or 7, let d count Q
children, and put t=d in a P image or d−1 in a Q image.
Use b,J,D,H and the boundary walk of the [ear proof](ear-pair.md),
whose counting applies unchanged since all children have at least
five sides. The boundary-defect identity gives

    b+J+2D+H=F−1−(n−5)t.

Thus s boundary children, including isolated contacts, satisfy
s≤h≤b+D≤F−1 with h the boundary walk length. There are at most
3F−3−h adjacency edges by Euler (E=3F−3−b−D). Write m=F−s≥1.
The boundary induced edge count plus h is at least 2s as in the
ear proof. If m≥3 then the interior degrees give

    5m ≤ 3F−3−2s+3m−6 = 5m+F−9,

impossible. For m=2 the upper bound is F+2<10. Hence m=1.
This forces t=0 and J=D=H=0, b=F−1, ruling out P images here.
A Q image has exactly one Q. All seams are complete sides,
with a simple outer cycle and trivalent internal junctions.

For F=6 the center is P with all five neighbors around it. For
F=7 a central P gives the unique ear graph as before. If instead
Q is central it must have n=6 and be surrounded by all six P.
Every boundary child of degree r with k genuine sides contains
k−r−1 consecutive parent corners, by counting its exposed sides.

## Cancellation when Q is on the boundary

On Q take the multiset of its angles. Remove every angle of its
outer arc occupying an original parent corner. Remove precisely
those same occurrences from the parent multiset, by equality at
each unsplit corner. The r+1 remaining Q child angles, including
the two endpoints of its arc, must therefore be a permutation of
the exposed parent corner angles supplied by the P children.
This remains true for repeated angles and arbitrary n. One need
never assign the other angles of Q in a necessary test.

For F=6 number the central P sides 0 to 4, side i running from
corner i to i+1 mod 5. Q meets side zero. Index its four remaining
angles by 5,6,7,8 in positive boundary traversal (outgoing flat
split, center corner 1, center corner 0, incoming flat split).
Ring P number i meets side i. Its cyclic word starts at the
exposed parent corner, followed by outgoing split, center corners
i+1 and i, and incoming split. The [first test](../searches/mixed_return.py)
enumerates ten phases and hands independently on each of four P
copies with center labels fixed by choice of native indexing.
Require angles strictly between zero and one in π units, native P
sum three without adjacent supplementary angles, split sums one,
interior sums two and the multiset permutation above. Counts of
feasible prefixes are 10,44,51,0.

For F=7 use the face words of the [ear](ear-pair.md). Index the
central P by its word uvwxz. Place Q at positions 0,1,3,5 of
the listed boundary faces, counting from zero. Reflection fixes
the ear and its opposite while exchanging 1 with 2 and 3 with
4, so these exhaust the roles. Replace the digit run of Q by
its own consecutive arc of original corners, longer by n−5
positions (insert at its exposed side if there are no digits).
Keep all its lowercase slots as arbitrary angles. The
[second test](../searches/mixed_ear.py) uses the same conditions,
now with five independent P boundary copies. It chooses the next
face closing most stars, ties by list order. Feasible prefixes
for these four positions respectively are

    10 / 70 / 164 / 48 / 0
    10 / 44 /  51 / 16 / 0
    10 /100 / 400 / 37 / 0
    10 / 44 / 400 / 38 / 0.

Hence neither case is possible. No approximation to angles or
common metric is needed. The preceding exclusions leave both
images with at least seven children, so λ²≥7 by applying area
to the smaller parent.

## Central Q

Number the six parent corners from 0 to 5 in positive order.
The six ring words have the same roles as above, one per parent
corner. Fix the first P word to 01234 by native indexing.
The [third test](../searches/mixed_hex.py) tries all ten choices
on each remaining P and all twelve orientations of central Q.
Use the same native constraints on P and flat and interior star
conditions. The exposed angles supply Q in order and must sum
to four. Positive P lengths are each below half the perimeter.
Match successive radial seam lengths. Center word C gives at
slot i the native Q corner on the preceding radial seam of
ring child i. Its edge i therefore takes the center-facing
length of child i. For every parent side, its two exposed
lengths together exceed 13/5 times the corresponding Q length
because λ²≥7. These are necessary tests only.

For ring lengths 2 through 6 there are 6,32,76,168,64 feasible
prefixes before testing center choices. There are
[444 final assignments](../certificates/mixed-hex.json).
Each uses F=01234 and at most one other ring word among 04321,
21043,32104. If all exposed indices are zero, Q is equiangular by
its outer corners and equilateral by its inner edges. The regular
hexagon admits a periodic singleton tiling.

Otherwise reverse traversal and relabel P if necessary to take
the two words F and 21043. Splits make angles 3 and 4 equal and
supplementary to angle 1. Radial seams equate lengths 0,1,3,
which we normalize to one. Write u,v for lengths 2 and 4.
Both occur among the central Q lengths and every parent length
is 1+u or 1+v. Thus λ|u−v|≤|u−v| and u=v. As in the
[wheel argument](wheel-pair.md) diagonal 02 cuts off an isosceles
triangle and leaves a symmetric quadrilateral (equal angles at 3
and 4, equal legs). Thus P angles 0 and 2 are equal, both 120°
as they supply Q. Summing P angles forces angle 1 to be 60°,
an adjacent supplementary escape.

## Replay and trust

Locked Python and Z3, no explicit seed, timeout or cap. All three
runs completed. They prune only infeasible prefixes and abort on
UNKNOWN. The exclusions rely on exact solver decisions without
proof traces. Preliminary n-specific probes were discarded.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/mixed_return.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/mixed_ear.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/mixed_hex.py
    mise exec -- conda run --no-capture-output -n arisearch python -c 'import json; r=json.load(open("research/certificates/mixed-hex.json")); assert len(r)==444 and all(any({"".join(map(str,w)) for w in row[1:]}<={"01234",x} for x in ("04321","21043","32104")) for row in r)'
