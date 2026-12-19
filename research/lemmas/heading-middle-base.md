# The arithmetic progression with middle base heading difference

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [exact seam turn](heading-exact-seam-turn.md) and [recurrence, interlacing and cut](heading-species-row-shifts.md) in the two-active-species triangular array. No computation or particular plane tiling.

For remaining slot k and same-hand slots i,j, suppose the lifted physical heading differences satisfy

    d_i + d_j = 2d_k,     d_i ≠ d_j.

Then the array gives a periodic alternative, with arbitrary species choices and arbitrary row hands.

## Two seam types

Use the seam notation of the cited row proof, with upper triple x,z,x' and lower triple y,w,y' from left to right. The exact turn equation becomes

    x+x'+y+y' = 2(z+w).

Indeed the upper contribution is a nonzero signed multiple of x−2z+x'. The lower contribution has the same multiplier since bank subtraction is canceled by either reversed order of i,j for equal hands or reversed hand for opposite hands.

Modulo two this shows that x+y has constant parity along the entire seam. In odd parity y=1−x, y'=1−x' and w=1−z. Thus the two successive **unsigned by hand** differences x−z, z−x' become their negatives downstairs in the same order. In even parity y=x, y'=x' and w=x+x'−z. Thus the two differences are swapped downstairs, without changing signs. Both rules apply uniformly along their seam.

## Copying the difference sequences

Index each row by the consecutive pairs of steps made in passing from one lower base to the next lower base of that row. Let F_l(m), G_l(m) be the successive species differences on these two steps, recording the bit before minus the bit after and omitting hand. In indexing the same row at its upper bases one sees instead G_l(m), F_l(m+1), up to a common shift. Choose the integer origins recursively so that the comparison of row l above row l−1 gives

    (G_{l−1}(m), F_{l−1}(m+1)) =
      (−F_l(m), −G_l(m))  in odd parity,
      ( G_l(m),  F_l(m))  in even parity.

These are reversible identities. Consequently each row has the two row-zero sequences I,J in some order, translated independently and multiplied by a common sign. The shift of J minus the shift of I changes by ±1 per seam, since exactly one of the sequences shifts by one and the other stays in place. If this relative shift takes only finitely many values, the array has finitely many row words up to common shift, including hands, phase and the one bit needed to reconstruct a row. A repeated row gives a period.

Otherwise put the row-zero joint word into a minimal horizontal orbit closure as in the cited proof. The parity of each fixed seam is preserved in the resulting array since it is constant along the seam, so all relative shifts and orders remain unchanged. Normalize the interleaving to start with I(m). When J was first in a pair, the next entry after I(m) is J at the next index, so the resulting offset s in I(m), J(m+s) is the relative shift plus one. When I was first the offset is the relative shift. The common sign is immaterial for alternating nonzero entries.

For precision, crossing a seam in the downward direction when I is first increases the relative shift by one in the even case and decreases it by one in the odd case. When J is first it decreases by one in the even case and increases by one in the odd case. The order changes exactly in the odd case. Thus the corrected offset s changes by zero or one in absolute value. It is still unbounded, hence contains an entire half-line of integers. The interlacing argument of the row theorem now gives finitely many row words up to shift. Explicitly, by recurrence of J the nonzero entries alternate for every offset. If both sequences are nonzero then each has a fixed nonzero sign opposite to the other, and between consecutive occupied I indices at distance h every h-window of J contains exactly one occupied index. Thus J has period h. If one sequence vanishes identically all offsets are equivalent up to common shift. Either way a repeated row supplies the periodic alternative by the cited cut.

This leaves the case of all equal heading differences and progressions with either of the same-hand slots in the middle outside this argument.
