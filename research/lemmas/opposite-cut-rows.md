# Two rectangles with arbitrary opposite cuts

18 December 2026. **Internal proof with exhaustive finite calculation.** Independent review requested.

Let each of two hexagons have, in its own coordinates, vertices

    (u,0), (W,0), (W,H−t), (W−s,H), (0,H), (0,v),

with 0 < u,s < W and 0 < v,t < H. If the two shapes admit any plane tiling under the original unrestricted rules, they admit a doubly periodic one with at most **twelve tiles per period cell**. No separation between any lengths or angles is needed. This concerns the full opposite-cut family only. The computation overestimates the metric possibilities, so it does not assert tightness or exhibit a new concrete tiling.

Use the reviewed [symbolic reduction](opposite-cut-symbolic-hexagonal-reduction.md) to obtain the indexed regular honeycomb, with exactly one right corner per vertex. That result allows arbitrary initial contacts, hands and species omission. Number edges counterclockwise, edge e joining corners e and e+1 and meeting the neighbor at

    D0,…,D5 = (1,0),(0,1),(−1,1),(−1,0),(0,−1),(1,−1).

## Rows of opposite right corners

The indicator argument in [closed triples](closed-side-hexagon-stripes.md) needs only two opposite marked corners per face and one per vertex. Here are the details. Let a,b,c be indicators of right corners 1,3,5, hence also 4,0,2. With X,Y the forward shifts along D0,D1, the face condition and the two vertex conditions give

    a+b+c=1,   a+Xb+Yc=1,   c+Ya+(Y/X)b=1.

Consequently d=(X−1)b=−(Y−1)c satisfies d=(Y/X)d, depending only on i+j at (i,j). Take an integer antiderivative f with this forward difference. Then

    b=f(i+j)+g(j),    c=−f(i+j)+h(i),    a=1−g(j)−h(i).

Each pair of function arguments varies independently. Two nonconstant integer functions would give a sum or difference of range at least two, impossible for an indicator. Hence at least one indicator is constant, and some indicator is zero. Rotate coordinates to make c=0. The first vertex equation forces b constant along each row j. Conversely arbitrary rows of types a or b satisfy the right-corner rule.

## Exact edge conditions

Use eight labels k for type a as in [axis exchange](opposite-cut-axis-swap.md), with bits 4 for species, 2 for diagonal reflection, 1 for half-turn. The shape after these operations still has cut data in the displayed convention. Use its data to write

    X[k]=W−u,   Y[k]=H−v=X[k XOR 2],
    L[k]=√(u²+v²),    A[k]=u/v,    k*=k XOR 1.

X,Y now denote arrays. A type a pose has side lengths and exterior-angle tangents in order

    X[k], Y[k*], L[k*], X[k*], Y[k], L[k]
    1/A[k], right, A[k*], 1/A[k*], right, A[k].

A type b pose k+8 reads the same data at edge 3−e and corner 4−e modulo six, a reflected indexing. These sixteen poses exhaust both allowed opposite pairs including both hands. The star operation on either pose toggles bit 1 and represents a half-turn.

Along D0 require the same row type and equal incident lengths. Along D1 or D2 require equal incident lengths and, **unless both sides are axial**, require A[k*]=A[l] for lower label k and upper label l (ignoring the row bit). Indeed upper neighbors present edges 4,5 respectively. At any slant-slant contact the two endpoint comparisons are reciprocal tangent tests of this one equality. For an a row below b, the D1 comparison uses corners 2 and 4 and D2 uses 3 and 5, respectively. Their tangents are A[k*],1/A[l] and 1/A[k*],A[l]. The other endpoints each have a right corner among the two tiles. A half-turn covers b below a. These tests enforce every vertex, since among the two obtuse corners at a vertex at least one presents a slant on their shared edge (the other two edges there meet the right corner). Thus an accepted array develops exactly as in the symbolic reduction, and a torus gives a lattice repeat of its indexed area.

## Enumeration

Use the [axis exchange theorem](opposite-cut-axis-swap.md) whenever the whole array has only axial-axial and slant-slant contacts. Its proof after obtaining those contacts does not use any length separation. Also, for each partition X test its function kill with eight distinct ordered leg labels. If that test survives, its reviewed finite enumeration yields a torus using only identical labels at the slants, hence valid for any actual leg coincidences. The interchange of X and Y from the cited convention is a relabeling by XOR 2 on every pose, preserving distinctness.

The [script](../searches/opposite-cut-rows.py) enumerates all 268 representatives of the eight X slots, using exactly the 32 native relabelings of the axis exchange proof. For each remaining X, extend its equality partition by the four L entries for labels 0,1,4,5 (bit 2 does not affect length). A new slot takes any existing class or the next unused number. Discard disjoint pools by the same-role result. First test with all A equal, then refine surviving mixed systems by each of the 164 partitions A invariant under simultaneous XOR 2. Reciprocity makes this necessary, including possible self-reciprocal classes. No unrealizable pattern needs to be removed.

For direction d store at index i the bit set of j such that the neighbor in that direction may be j*. This relation is symmetric by a half-turn, and the opposite direction toggles both indices. For d=0,1,2 retain the pair only when

    R[d+1][i] intersects R[d+2][j*],
    R[d+1][j] intersects R[d+2][i*].

The first condition requires a third pose in the triangle at 0,Dd,D(d+1), since D(d+1)−Dd=D(d+2). The second requires its counterpart on the other side by half-turn. Iterate to stability. Every plane assignment survives each deletion. Hence absence of mixed pairs suffices to invoke the same-role result even before angles are refined. Symmetry allows checking only first indices below eight and second indices at least eight for this test. Angular refinement is intersection with the relations obtained using a single length class. Identical six-direction relation tables after intersection need only one further test.

The remaining tables are searched in increasing areas up to twelve, with periods (m,0),(−r,n), mn equal to area and 0 ≤ r < m. In row-major order try all sixteen states checking the three forward edges once both ends are assigned, including loops and wraps. If no torus appears, exhaust the open 5 by 5 array with the same checks, omitting boundary-crossing edges. Failure of this last search excludes every plane model. No absence of a bounded repeat is used to infer nonexistence.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-rows.py

Deterministic standard Python in the locked environment, no timeout or randomness. There were 150,574 length extensions, 148,924 with overlapping pools, 54,178 with nonempty pruned tables and 2,176 retaining mixed pairs. After angular refinement, duplicate removal and pruning, 1,532 distinct inputs to the latter pruning retained mixed pairs. Complete outcomes were

| First torus area or exclusion | Count |
| --- | ---: |
| 2 | 305 |
| 4 | 1,092 |
| 6 | 86 |
| 8 | 40 |
| 12 | 1 |
| Empty open 5 by 5 | 8 |

This exhausts the remaining cases. The preliminary exploration used a separate triangular torus search up to area eight, superseded by this single edge-based replay. No exploratory calculation is needed.

## Parallelogram extension

The same bound holds when both rectangles are replaced by parallelograms with a common exterior angle α at the two uncut vertices, provided **no trivalent vertex can contain two uncut corners**. This last condition holds automatically for α ≥ π/2 because all exterior angles are strictly positive. More generally one may simply exclude any third exterior angle π−2α from the twelve slots. A cut still joins interior points of the two sides incident to the removed vertex.

Indeed the general [hexagon reduction](two-hexagon-global-sft-encoding.md) gives a trivalent whole-edge model. Every hexagon contributes two marked corners (the uncut pair) and each vertex contains at most one. A disk with F complete tiles has 2F+O(R) vertices by trivalence and bounded boundary packing. Hence only O(R) vertices in radius R lack a marked corner. Taking increasingly large windows avoiding such vertices and passing to a limit as in the original reduction gives one mark everywhere. The indicator calculation is unchanged.

Measure W,H and the four cut offsets along the two unit side directions from the southwest corner, which now enclose angle α. Swapping them is reflection in their angle bisector. Keep the actual slant length for L, and let A[k] be the exterior angle at corner 5. The two exterior angles at each cut sum to π−α by the turn between the original sides. Thus the array of exterior angles replaces right by α, A by the new angle and 1/A by π−α−A. The pairing tests are identical since two nonmarked exterior angles must sum to π−α. Under XOR 2 the angular classes still transform by an involution. No other step of the mixed table test uses orthogonality.

For clarity, the same-role shortcut also transfers. With only same-role contacts the row type cannot change, since different types exchange the axial and slant edges on both transverse directions. By reflection one can use only type a. In the regular grid choose the two successive axial steps **−D0 and D1**, whose sum is D2. Then the two equations use exactly X and Y respectively, and the diagonal one uses Z=(L,A). This last choice directly realizes the abstract triangle conventions of the axis exchange enumeration. The involution on Z is again induced by swapping directions. Thus its table and period bound apply as stated, with development by the general hexagon reduction.
