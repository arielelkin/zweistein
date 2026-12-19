# Independent audit of the weakened heading conditions

18 December 2026. **Verdict valid.** The [claim](../lemmas/heading-contact-connectivity.md)
drops the common-neighbor test, weakens the remaining separation test
as displayed there and proves connectivity with only nonparallelism and
same-index matching of all positive contacts involving the selected sides.

I checked the danger that signed coefficients invalidate the
[closed-side argument](../lemmas/closed-side-groups.md). Its theorem as
stated need not apply directly. Its proof uses the following sufficient
properties, all preserved here. Three pairwise nonparallel vectors have
rank two and their unique dependence up to scale has no zero coefficient.
The weighted increments form a nondegenerate triangle with fixed signed
area, unchanged by simultaneous physical reflection and orientation
reversal. Postcomposition by one fixed reflection corrects negative area
on all tiles. Matching even across overhangs uses equality of the rates
per physical unit length. The absolute boundary length for a ball of
radius n in the selected-contact graph is at most the sum of absolute
coefficients times its outer layer size, because every selected positive
contact stays inside the same component. Thus the squared boundary length
controls a fixed positive multiple of ball size and gives quadratic
growth in the plane.

Two disjoint components consequently have simultaneous limits each with
positive integrated active density on a bounded disk, derivative bounded
by a constant times density and determinant equal to a positive constant
times density. The logarithmic test in the cited proof depends only on
these estimates, giving no positive-area constant fiber. Every open disk
therefore meets the essential support of each density. Reapplying ball
growth in smaller disks and differentiating gives positive density almost
everywhere. Mixed scalar minors between the maps vanish before rescaling
and hence in distribution in the limit. This contradicts almost everywhere
invertibility. No syndetic component hypothesis or constant sign of
individual coefficients entered the calculation.

For the periodic consequence, the [overhang reduction](private-triple-heading-overhang.md)
uses no heading tests up to the whole-match stage. In the
[heading proof](private-triple-heading-period.md), ordered-difference
uniqueness alone gives the positive anchor and row-space claims, with
no finiteness of the set of occupied states needed during extraction.
Connectivity applies to the resulting exact indexed tiling, so states
realized far apart cannot form disconnected graphs. At any vertex with
two different reflection transitions the two new labels are distinct
and have coincident row lines. One coincides as a line with the omitted
label from its own triangle by the weakened separation test. This omitted
label is present in the other triangle and must be independent of that
new label there, a contradiction. Each flip edge is reversible with
the same index, so the connected graph after deleting loops is a singleton
or a single edge. The two unused indices prescribe uniform half-turns
and give the periodic alternative as previously reviewed.

No repairs or outstanding defects. Only the exact matching case gets
connectivity directly. Sparse failures suffice for periodic existence
via the separate limiting argument.
