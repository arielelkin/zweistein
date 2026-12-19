# A finite displacement test for mixed-species strips

18 December 2026. Internal analytic proof awaiting independent review. Depends on [the row shifts argument](heading-species-row-shifts.md) with its two-active-species and triangular development hypotheses, omitting the nonresonance condition on headings. Both hands and arbitrary species choices are allowed. No computation, particular tiling or priority claim.

## Equal directed headings

Assume one rotation makes all three directed selected native headings coincide between A and B. For each possible remaining slot k let i,j be the other two. Let e_k be the common directed unit tangent, and m_r^X the native midpoint on species X. Put

    v_r = e_k · [(m_r^B−m_k^B) − (m_r^A−m_k^A)]      for r=i,j.

Suppose for each k the relation a v_i = b v_j with integers |a|,|b|≤2 forces a=b=0. Then the pair admits a tiling with a nonzero translation. It suffices to check k that can arise as the remaining slot in the triangular development.

To prove this, keep the same notation as the row argument. In physical space the directed counterclockwise k tangents on the first triangles x and y of the two banks are opposite. Within either bank this tangent reverses at each step since the hand is fixed and the two native models have coincident directed headings. The physical vector from a tile's k midpoint to its r midpoint, projected along its own directed counterclockwise k tangent, is

    ε (c_r + x v_r),     c_r = e_k · (m_r^A−m_k^A),

where x is the species bit. Thus on a step across r from x to z the displacement of k midpoints, projected along the initial tile's counterclockwise k tangent, is ε (2c_r + (x+z)v_r), since the common r midpoint can be used as intermediate point.

Name the first upper step i. On the lower bank with the same hand the steps appear in reverse order, cancelling the sign from reversing the initial tangent. With opposite hand they appear in the same order, and the hand cancels the tangent reversal instead. Project the entire two-step displacement in each bank onto the upper initial k tangent. These projections agree by coincidence of the two pairs of k midpoints. After cancelling constants and the upper hand one gets

    (S_i^+ − S_i^−) v_i = (S_j^+ − S_j^−) v_j,

where S_r is the sum of the two species bits on that step. Therefore the sums agree individually across banks.

Now record S_i−1 at i and 1−S_j at j. In each row these are successive differences of bits after complementing the species at precisely the triangles immediately preceding j steps. Consequently the nonzero entries alternate in sign and one initial bit determines the row. The sequence transport, recurrence, interlacing and repeated-row cut of the cited argument apply verbatim, proving the assertion.

## A finite sufficient condition without equal headings

One can test the actual metrics directly. For each k fix a horizontal seam of the formal development, trying both hands independently for the upper and lower rows. List all 64 choices of species for the two triples x,z,x' and y,w,y'. The formal cyclic order fixes the order i,j or j,i on each bank (one may try both upper orders, reversing below exactly for equal hands). In physical coordinates place x once with its chosen hand. Propagate the required species and hands across the two steps to x', across k from x to y and from x' to y', and independently along the lower two steps from y to y'. Reject unequal lengths at a match or different resulting indexed placements of y'. This propagation is uniquely determined by the common whole side and the required hand. No nonoverlap or unselected arc test is needed.

For each k suppose one of the following two tests holds uniformly on the surviving lists, including both hand options.

1. For each r=i,j the signed differences ε (species before − species after) agree across the banks.
2. For each r=i,j the sums of species bits agree across the banks.

Then there is a periodic alternative. Indeed the actual lists pass all necessary physical checks, and either the first row argument or the complemented-bit argument applies throughout the chosen array. The choice of test may depend on k. This gives a finite geometric sufficient condition. Failure does not imply tileability or exclude a period.
