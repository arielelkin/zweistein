# A reflected seam is determined backwards when one same-hand midpoint moves

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [fixed-slot test](heading-one-fixed-slot.md), [mixed j pairs](heading-mixed-j-columns.md), [straight strips](heading-straight-midpoints.md), and [six-sector realization](heading-array-realization.md). No computation or particular plane tiling.

Assume identical directed selected headings between models after a rotation. In coordinates with the k midpoints at zero let the i midpoints coincide at M and the j midpoints N_0,N_1 differ. Here i,j are same-hand slots and k is the base. Then there is a periodic alternative, with no restriction on the direction of N_1−N_0 or on species choices. This subsumes the tangential-shift [anchor result](heading-anchored-j-columns.md).

## Common column data

If hand changes occur on only finitely many seams, recenter vertically into an all-one-hand array by the selected graph compactness argument of [row shifts](heading-species-row-shifts.md). All slots then have half-turn neighbors in the formal triangle plane, so choose the moving slot j as the base and apply straight strips. Hence suppose infinitely many seams change hand.

Use integer j-pair columns aligned at all seam comparisons as in [transverse columns](heading-transverse-columns.md). Traverse a seam in the direction making the upper order i then j. For the upper bits x,z,x' the j pair is z,x', and write J=z+x'. With the first upper tile's native frame taken as identity and its k midpoint at zero, the next k midpoint is at

    D_J = 2M − N_z − N_x'.

The lower j sum J' gives displacement D_{J'} for equal hands (opposite frame and reversed step order). For opposite hands the displacement is R D_{J'} with R reflection along the native k direction. Thus equal hands give J'=J, and opposite hands give J'=J if the projection of N_1−N_0 along k is nonzero. Otherwise the normal component gives J+J' equal to one common constant, independent of the seam. These comparisons do not involve an index shift in the aligned column numbering. Hence all rows of any given hand have exactly the same aligned sum sequence. In particular every switch of a given upper hand has a common pair of such sequences, using a common traversal direction.

## Nonidentical i,k caps

Assume the cap differences on the i,k chord away from j give a nonzero arc coefficient A as in the mixed-pair proof. Fix two j pairs on an opposite-hand comparison where the lower order is also i then j. All positions are fixed in the preceding coordinates: the upper three k origins are 0,2M,D_J with frames Id,−Id,Id, and the lower ones are the reflected counterparts using J'. Only the initial species bits x,y remain. The six oriented arc identity has the form

    A x + R_* A y = fixed chain,

where R_* includes the orientation reversal of boundary traversal. The nonzero restriction of A to the upper open half-plane at the k support and the disjoint reflected restriction make these coefficients independent. Indeed A is the difference of arcs with fixed endpoints lying on the interior side, and a compact chain of zero boundary supported just on the line would vanish. Thus the current two j pairs determine x,y uniquely. They are the right members in the preceding j pairs of the two banks, whose sums are already known. Hence the preceding pairs are determined.

For a fixed upper hand there are at most four entire row pairs along such switches. At every column the two j sums allow at most four pair states. Five distinct two-sided row pairs would differ pairwise somewhere within one sufficiently large finite interval. Two would agree at its rightmost column, hence throughout that interval by backward determination. This contradiction proves the bound. Infinitely many switches give repeated rows with identical hands and phase, hence a period by the row cut.

## Identical caps

If lengths differ at i, preservation there gives the periodic alternative by the fixed-slot test since the j midpoint moves. If lengths are equal at i,k, copy one chosen column throughout each row, keeping the same aligned column on all rows. All j matches are copied from the original, so they too preserve the required lengths even if the native j lengths differ. At each seam the two selected j pairs of the comparison have their original positions and species. The other two sectors have their identical i,k cap in the same position, using the chord midpoint as the interior point for spokes. Thus every new face is still realized by the original disk with these sectors. The six-sector gluing gives a horizontal period, just as in the mixed-pair proof.

Finally suppose k lengths differ, so all k partners preserve species. If the j sums are unchanged through every seam, either there are infinitely many nonmixed columns or a horizontal recentering limit has only mixed columns. The latter is settled by the mixed-pair theorem. In the former take two widely separated columns with a common nonmixed value. At every equal-hand comparison the extra species y' on the lower bank equals x' by k preservation, hence is the same at both columns. This gives the period by the transverse cut.

In the remaining case J+J' is constant at switches and the two sequences differ. If the constant is two, every nonmixed column would pair j sums zero and two across the switch, impossible since the right members x',y' of those pairs match at k. Thus only mixed columns would occur, already treated. For a constant zero or four both sequences are automatically identical. For a constant one or three exactly one j pair in each comparison is nonmixed, so its fixed right bit determines the other's right bit by k preservation. Both sums then determine both pairs. As before all switches with the same upper hand give identical row words and a period. This exhausts the possibilities.
