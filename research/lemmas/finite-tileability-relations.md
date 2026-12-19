# A finite relation theorem for convex protosets

18 December 2026. The [independent review](../reviews/finite-tileability-relations.md) confirmed the theorem and its conditional periodicity conclusions. No novelty claim.

**Theorem.** Fix any finite list of side counts. For convex genuine polygons with these side counts and indexed vertices, tileability under all isometries and unrestricted contacts is a finite disjunction of finite conjunctions of

* sums of indexed angles with nonnegative integer multiplicities equalling π or 2π,
* homogeneous integer linear equations on native lengths.

Consequently tileability is semialgebraic relative to the convex polygon domain, even in vertex coordinates. The number of tests and the largest coefficients are not effectively bounded here. No monohedral classification, periodicity conjecture or algebraic sampling is used for this conclusion.

**Proof.** Use the computable cutoff M in [finite angular signatures](finite-angular-signatures.md). For each subset S of the finite angle tests at this cutoff, impose the tests in S positively and leave the others unspecified. We wish to cover all tileable realizations with *exact* signature S by terms sufficient for tileability even on larger signatures. Start with the zero subspace K of rational length relations. At a node K impose a basis of K positively as length equations. Apply the rooted graph tests of [the finite failure argument](impossibility-semidecision.md), using S and K as the allowed relations. At this step K need not be the exact kernel of any metric.

If balls pass at every depth, take a compatible graph by finite branching. The bank reconstruction uses only angle tests in S and length equations in K. Therefore **all** metrics satisfying the imposed equations are tileable, even with other coincidences. Retain the term and stop this node. This implication also holds if the metric domain is empty.

Otherwise use a failed depth h and branch over finitely many relations outside K arising from two lists of up to h sides each, adjoining one and taking its rational span with K. Any tileable metric of exact signature S satisfying the imposed equations must satisfy one of the new ones. Indeed purification and root counting produce passing balls when queried with its true kernel. With no new relations of the indicated size the same balls would pass at this node. Empty branching means there is no such tileable metric. Dimension increases strictly on each branch and is bounded by the number of indexed lengths. The resulting tree is finite. Taking the disjunction of retained terms over all S proves the theorem. Semialgebraicity of individual tests follows by the argument-order and length tests in [finite angular signatures](finite-angular-signatures.md).

The noneffective step is choosing between failure at some finite h and success at every h. The proof does not give a procedure to recognize the latter, which is exactly where the absence of an infinite extension certificate matters. It does imply a uniform finite cutoff h for the rooted tests on all **realizable** signatures and kernels at these side counts. Take the maximum of the finite failure depths in all the trees, or zero if none. A true kernel passing to this depth always permits descent to a retained term with that signature.

## Uniformity in the number of species

For every fixed t there is a computable side bound B(t) for every **minimal tileable** family of at most t convex polygons, where minimal means no proper subfamily tiles. This assertion is independent of every singleton classification. In particular for t=2 it applies to any pair required to use both. For arbitrary pairs violating this minimality, existence of a nonperiodic-only singleton would suffice for the existential question by the unused heptagon construction in [the semidecision proof](impossibility-semidecision.md). The statement that both members of **every** aperiodic pair have bounded counts in [uniform partner bound](uniform-partner-bound.md) imports the pentagon classification.

Sort the side counts increasingly. The first is at most six by [side counting](side-count-and-monohedral-obstructions.md). Suppose the first j≥1 counts are known and j is less than the family size. Apply [one-sided rounding](uniform-partner-bound.md) on the product of those j angle slices, preserving a sum per polygon and the same three inequalities on arbitrary combined multiplicities y. The same proof gives a finite list with maximum denominator D. Charge every vertex with y·u+k+f−2 where k now counts **all** native corners of the remaining species and f counts flat sectors. This is at least k/(2D) by the same cases. Summing gives

    sum_{i>j} n_i q_i ≤ 4D sum_{i>j} q_i + O(R),

where q_i counts species i by centroids in a square of side R. The remaining species have combined quadratic lower density because the first j do not tile. Hence the next side count is at most 4D. Recursion has finite branching and depth bounded by t. For arbitrary tileable families one may pass to a minimal tileable subfamily. Thus any family of at most t has its existence question determined by a finite table applied to subfamilies with counts bounded by B(t).

## The role of periodicity

For fixed counts the set admitting a period is a **countable** disjunction of the same kinds of positive terms. Purify a periodic witness using the strip theorem and its torus, then retain used angle equalities and a finite basis of rational length equations. Every realization satisfying the term inherits a period by transfer. There are countably many terms. Here one cannot use arbitrary infinite graph reconstruction as a periodicity certificate.

On each retained tileable term one may take the connected analytic charts of [finite angular signatures](finite-angular-signatures.md), refined to constant exact angular signature. Each chart either admits periods throughout, or all parameters outside a countable union of proper analytic zero sets give aperiodic realizations. Indeed if the generic algebraic sample admits a period then it transfers everywhere. Otherwise every periodic point on the chart must satisfy at least one rational length equation failing at the sample. Each pulls back to a nonidentically zero analytic function on the chart domain. This describes parameters on the chart, with no assertion of positive measure in the original ambient polygon space. This consequence uses the sampling result, unlike the finite relation theorem.

In particular, under universal periodic escape for these counts, each chart sample of the finite tileability description has a torus witness which transfers to the whole chart. The equivariant reconstruction uses the original finite face list, giving a uniform bound on the number of quotient faces, without a numerical value here. Unconditionally, the missing assertion is the existence of a periodic witness or nonperiodicity proof for the retained tileable samples.
