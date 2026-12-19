# Unequal uncut angles with constant row type

18 December 2026. **Valid** for [uniform rows](../lemmas/opposite-cut-unequal-uniform.md) under the stated cleaning and development assumptions. No repair.

In coordinates a lower tile at (0,0) shares its D2 slant with (−1,1). The tips are (−1,0) and (0,1). Adding the two star equations counts each slant pair's two angles once, forcing the stated horizontal difference equality because the marked angles differ. If either row varies, a constant difference with values in {−1,0,1} must be zero. This propagates the identical varying word in both directions. If none varies, species is already constant along D0. Reflection sending edge e to 4−e fixes the unordered marked pair and exchanges D1 with −D0, so the reindexing is legal even when the species are asymmetric.

The slant endpoints in the up triangle at 0,D0,D1 occur on D0 and D1. At D0 the angle is β_lower−A[lower*], at D1 it is A[upper]. The tip has the lower species, giving equality. The down tip has the upper species and yields the same equality. Thus no equality between the two β values was used. I checked the producer's species comparison, arbitrary Z partition, relabelings and endpoint reversals. In particular swapping the two species acts on their full data and preserves the same-species condition.

[Independent replay](opposite-cut-unequal-uniform.py) uses the complete 4,140² domain without symmetry reduction, handling all Z simultaneously by bit masks. It prunes ordered triples against the three reversed pairs to stability, then checks the actual three edge constraints on every torus assignment needed to cover the surviving Z choices. The two basis steps are −D0 and D1, so their sum is D2. Deterministic locked Python, no time limit or seed.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-unequal-uniform.py

Counts without quotienting by relabeling were 2,577,605 empty, and 620,421 / 13,773,530 / 165,364 / 2,560 / 120 at areas 1 / 2 / 4 / 6 / 8. This independently covers the full input set. Mixed rows are not addressed.

## Angular normalization for mixed rows

The separate [angular grid](../lemmas/opposite-cut-unequal-angular-grid.md) is **valid** for angles alone. Expanding 2(A[c]−A[b*])/δ introduces the term u(b)−u(c), giving the claimed right hand side after rearranging. A connected component fixed by negation has a path of length at most seven from each value to its negative, hence |h|≤7 with 2h integral. Disjoint sign partners have at most four vertices each, and a span of at most six. Placing successive positive minima at 10,20,30,40 therefore leaves gaps of at least three even from the fixed components, so every small-difference test survives exactly. For a finite h assignment one may choose the angular separation strictly positive and sufficiently small for all cuts, then independently shorten the four cut segments without changing their directions. This checks only angular realizability.
