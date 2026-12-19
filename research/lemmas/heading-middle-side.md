# Arithmetic progression with a same-hand slot in the middle

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-species array](heading-two-species.md), [horizontal recentering and repeated-row cut](heading-species-row-shifts.md), [real seam turn](heading-exact-seam-turn.md), [one fixed slot](heading-one-fixed-slot.md) and [middle-base lemma](heading-middle-base.md). No computation or particular plane tiling.

For remaining slot k and same-hand slots i,j, assume

    d_j−d_k = 2(d_i−d_k) ≠ 0

using the actual lifts of the real turn lemma. Then a periodic alternative exists, with arbitrary species partnerships.

## A persistent sequence on i steps

On a seam take upper species x,z,x' and lower y,w,y' from one base to the next, traversing so that the upper steps are i then j. Its exact turn equation divided by d_i−d_k reads

    x+z−2x' = 2y−w−y'       for equal hands,
    x+z−2x' = 2y'−w−y       for opposite hands.

Modulo two the bit q indicating different species across i is therefore the same on the upper and lower i steps of each interval. Index each row's i steps consecutively from left to right, aligning the corresponding steps across each seam. Indices can be chosen consistently since the rows themselves form a line. Thus q is a common sequence in all rows. All horizontal shifts by whole pairs, and limits of such shifts, preserve this aligned graph as in the row shifts proof.

If q has arbitrarily long zero intervals, recenter there to obtain an array with species preserved across i everywhere. This contradicts the necessary exception of the fixed-slot result, since d_j−d_k is nonzero and is a difference of two native directed gaps each strictly between zero and one full turn. Hence one entries have bounded gaps on both sides.

## Reversibility at a seam

For opposite hands write P=x+y and P'=x'+y'. If q=0 then P=P', and if q=1 then P'=1. The bounded gaps imply P=1 throughout, so y=1−x and w=1−z. Thus at corresponding i indices the two row words in ordinary left-to-right order are complementary.

For equal hands put H=x−y, H'=x'−y'. If q=0 then H=H', and if q=1 then y=1−x'. Given the entire upper row, every y is therefore fixed by reading forward to the next one of q and back through the intervening zeros. The bit w is fixed from y' and q. Conversely reading from the lower bank and reversing traversal gives the same uniqueness in the other direction. Complementing every bit preserves both rules.

More formally encode each row by the ordered left and right species bits of each i pair, at the common column indices. Include its hand. With the hand fixed, the above equations define a partially defined injective map from an upper row to the next lower row of that same hand. For the other hand this map is its inverse on species words. Indeed the choice of whether the first rightward step on the upper bank is i or j depends only on the hand. Interchanging upper and lower in the equations and switching both hands therefore keeps the physical left-to-right slot order on the interchanged banks. The aligned indices stay fixed. The same identity follows directly by swapping the banks in the signed difference equation and negating both hands. The maps commute with bit complement. This argument uses only the turn constraints, so no geometric sufficiency of the transitions is needed.

## Runs of hands

If there are arbitrarily long runs of a single hand, take a limit recentered in such runs. Every finite selected neighborhood persists in the array by the cited compactness argument. The triangular graph and the resulting all-same-hand array allow i as the new remaining slot. Indeed now all three slots have same-hand matches, so the entire formal triangle plane consists of successive half-turn partners and has strips for every choice of base. The middle-base lemma applies.

Otherwise runs have bounded lengths. Choose a run of minimal length h with a preceding and a following run, both of length at least h. Call the preceding hand positive and its equal-hand downward map F. Within the middle run the map is its inverse. Each hand switch complements the entire species word. Starting at the first of the last h rows of the preceding run, the succession is therefore

    F^(h−1), complement, F^(−(h−1)), complement.

The first row of the following run is identical to the starting row, with the same hand and slot phase. Their index distance is 2h. If h≥2 the repeated-row cut applies immediately. For h=1 the same cut also works at distance two. The two rows have disjoint tile sets and one intermediate row connects their facing sides. The uniform arc neighborhoods within their own row tiles still give positive separation, the only metric requirement for the cut. This proves the claimed alternative.

Together with the middle-base lemma this settles the nonconstant arithmetic progressions of lifted heading differences under the stated development hypotheses.
