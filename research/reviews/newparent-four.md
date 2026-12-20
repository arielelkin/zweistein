# Independent review of the four-piece Hat obstruction

19 December 2026. **Verdict valid** for the [corrected proof](../lemmas/newparent-four.md), including the higher-side-count extension. The collinearity correction below also needs a fresh review under §8.

## Scope, hypotheses and small inventories

The positive hand must use exactly two P on intact A,B and two Q. Both classes have at least five genuine sides. With P pentagonal and d ≠ 30, the opposite parent cannot use any inventory of these classes. At d = 30 three consecutive 120° angles give Type 1. The extension to arbitrary side count on P requires 0 < d < 30. I allowed either hand of each piece, cuts ending inside sides and complete freedom to change the inventory and cuts on the opposite parent. Parent simplicity and positive lengths matter.

For a pentagonal P, one shared position of the triples leaves a turn deficit 2d and three shared positions identify different middle angles. A two-position overlap forces the α match, with a reversed B possible only when b = 1. Two flat sectors cannot fit at h₄. In the reversed case the B arm has length 2, forcing x = 1. Otherwise x = 1 or y = b. For x = 1 the last two vectors must cancel the eastward displacement 3. For y = b they sum to −√3 b e(d) so the second component gives x = 1 + 2bv and the first fixes b. The [symbolic check](newparent.py) confirms closure in both cases and independently recovers both rows of the area table by summing determinants of successive vertices.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/newparent.py

I tested whether a three-piece cut could cover four reflex vertices by sharing endpoints or using a T junction. Each reflex vertex requires a seam ending there. Three pieces at one interior point have at most three pairwise contact segments, none continuing through that point since this would leave no sector for the third piece. Without a junction the disjoint interior chords count one fewer than the pieces. Two chords need four distinct reflex endpoints. The only two noncrossing pairings cut off the h₈ to h₁₁ or h₁₁ to h₀ arc as a leaf. Neither leaf has five sides. This justifies the lower bound even for a dissection using only one class.

In row II the area deficit for four Q is 12t(1−t) and P exceeds Q by 3t(1−t). In row I, P exceeds Q by 9t(1−t). At b ≥ 1 the bound t < 1/7 makes both 30t² + 9t − 2 and 9t(5t−1) strictly negative while 36t² is positive. Thus even a monochromatic inventory cannot fit in these ranges.

## Residual walk, attempted cancellations and correction

In I with b < 1 the common portion of the two y sides runs from h₄ to h₀ + b e(−30+d). Reversing the remaining exposed edges gives the first two steps of R and the one-unit overshoot gives the third. The same subtraction works when the two hexagons in the extension share a full middle side. No assumption of a simple residual is permissible at this stage.

Two Q with no segment contact have ten genuine corner occurrences. At a lone contact at most one can disappear from the count of distinct required vertices, since two positive turns below 180 cannot cancel. Away from that contact every genuine turn must come from R. Thus the eight vertices cannot suffice. Two convex pieces sharing a segment have simple union boundary, obtained by concatenating their complementary boundary arcs. I checked for backtracking before identifying R with it. At d < 30 the only parallel pairs are opposite, and the line separations for 0,4 and 3,7 are strictly positive. For 2,6 horizontal collinearity forces X < 0 so the segments are separated.

**Defect and repair.** The original collinearity equation for 1,5 dropped the term rbv, and the resulting displacement was too short by a factor of two. Direct subtraction of the four steps from V₂ to V₆ gives

    Y − rX = 3bu + rbv − r,        Y + rX = −2rbv.

The checker verifies both identities algebraically. In the corrected text collinearity gives b(ru+v) = 1 and (X,Y) = −2bv e(60). Since v < ru, the shift 2bv is strictly between zero and one. The overlap cancels in opposite directions. In the first surviving loop V₆ is rightmost because V₆−V₁ = (1−2bv)e(60) and x(V₆) = 1−bv > 0. In the second V₂ is leftmost since x(V₄)−x(V₂) = 1−bv and V₅−V₂ = (1−2bv)e(60). The strict separation x(V₂)−x(V₆) = bv contradicts connectedness. This check also applies to b ≥ 1 in the extension.

With no cancellation the walk runs once around the simple boundary, so both reflexes must be seam endpoints. The two five-vertex arcs require genuine turns at both ends to meet the side-count bound. The chord from V₂ has positive height and Y+rX < 0, so 120 < β < 180. All five angles exceed 60 and only the angle flanked by b,b is 120. For row I, Y > 0 implies 2−12t+6t² > 0, hence t < 1/5 in the stated interval. This forces b > 2/3 using b(ru−v) > 1. The area bound excludes P. At h₂,h₃ even a reflected Q needs length b on the double edge. Every intervening side must be whole since an interior point of a flat parent edge cannot accommodate both a flat piece and another positive sector. The short gap cannot use the chord side because its β end could not be completed to 180.

## Higher side counts

With n ≥ 6 a single shared position is necessarily the last A position. Forward B requires 1 ≤ b ≤ 2 and overfills h₄, including at the endpoints. Reversed B needs the entire residual turn 2d at its unshared endpoint, hence n = 6. The displayed vertical closure ratio is below one because tan d < 1/√3. For two common positions a reversed B exhausts the remaining turns at only one extra corner. Forward B needs both additional positions at h₄. This forces six sides, a half turn between copies, and the stated open bounds on b from the determinants of the middle edge with its two bounding rays.

I verified the residual Q area by closing steps 2 through 5 by their chord. The two area differences follow using P = H(d)/2 − Q. In the bound proving H(−d) < P + 3Q, the first strict comparison reduces to 6t(1−5t) > 0 and the second uses 4v > 2u/√3 for t ≥ 1/5. Thus only Q could occur. The b < 1 gap and b > 1 arm overshoot are strict. At b = 1 the two area differences bracket the parent strictly between four and five Q, since the second is decreasing and already negative at the row I endpoint.

No remaining defect was found within these hypotheses. This does not exclude other positive-hand inventories, split arcs, or the larger-angle extension for nonpentagonal P.
