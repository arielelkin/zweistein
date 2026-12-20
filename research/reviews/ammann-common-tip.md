# Independent review of the common-tip obstruction

19 December 2026. **Verdict valid** for the [conditional lemma](../lemmas/ammann-common-tip.md) with the corrected E,G description.

## Claim, assumptions and attempted counterexamples

A single indexed pentagon corner at slot zero in all 15 pentagons of the table, one congruence class for both hexagons, the shared lengths and the eleven angle sums imply a periodic pentagon omission. Reflections and the two hexagon starts are independent. I tested reversing either member of a fivefold pair, switching the bridge, arbitrary registration of the second hexagon, and accidental coincidences among its unknown lengths. I use the [reviewed family convention](pentagons-six-lengths.md) only for the Type 1 and Type 2 sufficient conditions, with outgoing sides in the chosen hand.

Around vertex 40 the cyclic list 15,17,19,20,21 has consecutive bridges 12,38,53,68,16, respectively. In each pair the first uses side 4 and the second uses side 0. A same-hand pair exists. Its far ends use slots 4 and 1, giving U and Z in either order. Choosing the bridge direct is a global choice of labeling. Its slot 3 gives W, hence V = 540 − 72 − 360 = 108. The remaining matched lengths give the multiset equality {l₁,l₃} = {l₂,l₃}, even if some values coincide. Type 2 now excludes B = A. Reversing an anchored face replaces side i by side 4−i. Thus the two side-1 to side-0 matches on 37 and 13 force their reversal and l₃ = A. Each central face has side 1 equal to B and must be direct, so each bridge with side 3 equal to A is direct too. The 13–24 and 14–24 matches force 24 reversed and 14 direct, giving U = 126 at vertex 38.

On 39 the partners of sides 0 to 3 are respectively 53.4, 19.2, 38.1 and 37.0, using face.slot notation. At 47 and 85 the complementary angles are W,Z and Z,U. On 7 the partners of sides 1,2,4 are 14.2, 24.1, 79.4. At 25 the other angles are V,W. A start at either unknown side of 39 lands on a known B after three steps in either direction, contradicting the required A. From side 1 only the reverse reading can follow with A, and from side 2 only the forward reading can. These use the angles at slots 1 and 3. Equating either to 252 − W gives W = 126 and the consecutive supplementary angles Z,E.

## Source defect, correction and limits

In the original wording, E,G were called opposite c. The original sides LK and KL are opposite J′ and J₂. The corrected text identifies E,G as the 72° tips. This is a source-label correction only. The table and the equations stayed fixed.

The [independent checker](ammann-common-tip.py) uses the source substitution and decoration formulas at the certified J₀. It anchors the reference faces directly on their rhombs and checks the drawn edges and empty corner sectors using exact turns. It then finds an injective embedding of the table, allowing the six cyclic starts of either hexagon and only E,G for pentagons, and checks all neighbors at each full link. It avoids direction sorting and does not rely on the source face numbers. The replay found 17 faces on 44 distinct points and exactly the eleven listed full vertices.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/ammann-common-tip.py

No claim about arbitrary pentagon starts, required occurrence in an infinite tiling or extension of this patch follows. There is no remaining issue with the conditional implication.
