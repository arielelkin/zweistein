# Mixed and unmixed columns with one moving midpoint

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [fixed-slot test](heading-one-fixed-slot.md), [transverse cut](heading-transverse-columns.md), [mixed-pair arc proof](heading-mixed-j-columns.md) and [six-tile realization](heading-array-realization.md). No computation or particular plane tiling.

Use identical native directed selected headings after alignment, the same i,k midpoints M,0 in both models, and distinct j midpoints N_0,N_1. Let i,j be same-hand slots and k the base. Suppose the sums J_t of species bits across the j pairs agree on corresponding steps at each seam, and at least one seam changes hand. Then the pair admits a periodic alternative. In particular this applies when the j midpoint change has nonzero projection on the native k tangent, by the midpoint identity.

## Preparing the columns

Assume no periodic alternative. Index the j pairs across the array as in the transverse cut. A column t is mixed if J_t=1 and anchored otherwise, with each of its two species bits fixed to J_t/2 in all rows. Recenter horizontally into a minimal orbit closure of the entire array, preserving row hands. Both kinds must occur, since all mixed is excluded by the mixed-pair argument and all anchored by fixed-slot preservation with distinct j midpoints. Each occurring value of J then has bounded gaps in both directions.

On each seam traverse in the direction making the upper order i then j. Use bits x,z,x' above and y,w,y' below. In the native frame of the upper first tile the vector between successive k origins is

    D_J = 2M − N_z − N_x'.

It depends only on the j sum. The two bank frames at corresponding bases differ by −Id for equal hands, by reflection in the k tangent otherwise. In particular every D_J is parallel to k at any hand change, by the same step order and coincident j sums. Thus all D_J are parallel to k, as is N_1−N_0. The frames with origins at k are fixed for the entire comparison once J and the hands are fixed.

If the i,k caps away from j coincide, copy any one j column throughout the array as in the identical-cap section of mixed pairs. Each face has the two copied pairs, while the two other sectors are identical regardless of species. Use the chord midpoint as the common interior point of the two models for spokes. All selected lengths agree between species, since a mixed j pair occurs, i preservation is excluded by the fixed-slot result, and k preservation would enable the transverse cut through two equal anchors: the extra y' across an equal-hand seam then equals x', which is fixed there. Thus the copying argument gives a period.

## Anchor equation

Take the nonzero oriented-chain coefficient A of the initial x arc from the i,k cap in the upper frame, now using species bits. For equal hands put H_J equal to half-turn about D_J/2 acting on chains. An anchored comparison has the cancellation equation

    A x + H_J(A) y' = constant

since the other four species are fixed. The same relation holds on every equal-hand seam at this anchor type, in the coordinates chosen above, regardless of traversal direction or physical hand. A change of global orientation reverses all chains together.

Since D_J is parallel to k, H_J takes the closed interior half-plane at the upper k line to the opposite one. The restriction of A to the open interior half-plane is nonzero. Indeed A is a chain difference with common endpoints, hence has zero boundary. A compact polygonal chain supported on a single line with zero boundary vanishes by ordering its subdivision points. Thus A and H_J(A) are independent, and y' is fixed by the anchor type. The transverse cut through two widely separated anchors of the same type now gives the period. If there are no equal-hand seams that cut works directly.

The proof uses the same J across every seam. It does not impose that equality for a normal j shift, nor treat an array without hand changes. In fact one hand change suffices for the stated argument.
