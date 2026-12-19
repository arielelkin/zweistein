# Equal-tip dimers at angular distance three

18 December 2026. **Proof with exact finite closure check, awaiting independent review.**

Let P be a convex equiangular pentagon and Q a convex heptagon with interior angles 2,3,4⁵ in units of 36°, where 2 and 3 have cyclic distance three. If the pair admits a whole-edge plane tiling, it admits a plane tiling with a nonzero translation. Both hands are allowed.

Use the [distance-three run reduction](golden-filler-three-run-q-chains.md#whole-edge-reduction-when-the-angular-distance-is-three). Infinitely many three-side Q chains give the result directly. Otherwise a limit gives all six-side runs, hence half-turn dimers. The dimer tip metric test covers every case except equal tip lengths x with an adjacent pair x,x on P. Regular P is already covered by [the regular-pentagon result](golden-filler-chains.md). Scale x to one during the calculation.

By reflecting heading indices in the equal pair and projecting closure perpendicular to the fixed heading, P has cyclic lengths [x,x,b,c,b]. Its closure gives c=1+(1−b)/φ with φ=(1+√5)/2 after scaling. The three lengths are distinct for a nonregular P. At a 2233 star P has its cost at the tip of a Q, so its double PQ run is x,x. It has single PQ length c and two PP lengths b. Call this P type A. The other P cost is at a 334 star involving Q3 and Q4. Call this P type B. Its double PQ pair is the pair of end lengths on the six-side Q arc for the corresponding dimer: the dimer half-turn exchanges the Q3 and Q4 ends of the QQ seam. The double of B is one of xx, xb, bc. Reading the P cycle gives, respectively, single PQ lengths c,b,x and unordered PP pairs {b,b}, {x,c}, {x,b}. For double xb the PP edge on the x flank has length x. For double bc the PP edge on the b flank has length x. These slot assignments are invariant under reversing the placement.

The seven Q side headings in positive cyclic order starting just after Q2 are powers 0 through 7 of w=exp(iπ/5) with exponent 3 or 4 omitted. Reversal exchanges the omissions, so use omission 3. Number the resulting seven slots 0 through 6. The Q2 slots are 0 and 6, and the sole QQ slot is 2 or 3. With QQ slot k, the Q arc ends are slots k−1,k+1. The 2233 star at Q2 splits the PQ arc into two subarcs. Each subarc goes from a B cost to an A cost. Between its successive sides the same Q passes across a PP seam from one P to the next: there is no internal cost on the subarc and its internal vertex is a 334 with two Ps. A length-two subarc therefore requires one PP seam between A and B, joining their flanks on the two subarc sides.

## Both registrations occur

If both slots 2 and 3 are used as QQ slots somewhere, every native Q slot occurs in a PQ contact somewhere, so all seven lengths are in {x,b,c}. The exact closure check below enumerates the 3⁵ possible interior words. For positive lengths and b≠1 its surviving words are

    xxbbxbx   xxccxcx   xxxbbcx

For k=2 the length-two subarc is slots 1,0, with its B end side at slot 1 of length x in all three words. The B double comes from slots 1,3. In the middle word this yields xc, which P has no adjacent pair of that form. In the other two words it yields xb, with flank at x requiring PP length x against the A flank length b. Hence k=2 cannot occur and the two registrations cannot coexist.

## A single registration occurs

There is one B per Q up to a boundary-order error, by counting Q3 corners and their distinct P costs. There is also one A per Q up to this error, by counting two Q2 corners and two A costs per tip star. All B copies have the same unordered double and single lengths by the single registration. For each distinct length, equate whole PQ seam counts from the two species over squares of increasing size. Subtract the occurrences of the two x tip sides and the two end sides on the Q run, against those same double-run lengths on A and B. The two remaining Q arc lengths must form the multiset {c,single of B}. Any integer discrepancy per Q would be quadratic instead of boundary order. The entire closure domain is consequently two choices of QQ slot, three choices of B double, and both permutations of each of the two unconstrained pairs.

The exact check gives these rows, which are a necessary list. In each word h denotes the QQ length.

| B double | QQ slot | Q word |
|---|---:|---|
| xb | 2 | xxhbbcx |
| bc | 2 | xbhccxx |
| xx | 3 | xcxhxcx |

In the first row A and B have disjoint PP inventories, so the two-side subarc at slots 1,0 cannot connect them. In the second row, that same subarc uses B on length b and A on x. Its PP seam requires x on the B flank and b on the A flank, again impossible.

The final row has two subarcs of three sides. Every P now has its double at its unique native xx pair and two equal PP lengths b. On each bank of a PP chain, successive double midpoints are separated by exactly three PQ sides. Indeed the three-side Q subarcs are precisely the runs between successive cost corners, and Q continues at each intervening PP endpoint. Thus the doubles alternate banks at each PP seam. The PP slots are reflection mates on P, so one may register both copies at the common seam using the same native slot. Reflection across that seam preserves the endpoint on whose bank the double lies, whereas alternation requires switching endpoints. Hence the seam uses a half-turn about its midpoint. The chord joining the two PP midpoints of each P continues in a straight line. The [strip repetition argument](golden-filler-shared-length-gate.md#periodic-escape-when-both-counts-are-three) applies to these chorded P chains. Its chain, cut and matching steps use only the half-turn seam relation and the existence of a P neighbor at bounded distance from each Q. This gives the periodic alternative for the same metric.

## Exact replay

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_filler_equal_tip_dimers.py

The script represents headings in the plane basis (1,w) over the real quadratic field Q(√5), with recurrence w²=φw−1. For a single registration it solves the two exact closure equations in b,h. Singular consistent rows are retained without a positivity requirement, which can only enlarge the necessary list. For mixed registrations it solves for b and checks both equations, positivity and nonregularity. The three words for each case are asserted. The argument is conditional on plane tilability. No individual metric is certified to tile here.

The original family still has whole-edge branches at distances one and two with six or seven shared Q slots, and unrestricted branches that retain partial contacts. In particular P-hosted flats can terminate dimer chains and the present whole-edge argument uses native slot matching at every step.
