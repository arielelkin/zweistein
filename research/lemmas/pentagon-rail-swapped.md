# Rows with no mixed roof contact at the common length

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-distinct.md). Analytic.

Use the [mixed row setting](pentagon-rail-exchange.md) with bases
a,b and roofs bc,ac respectively, where a,b,c are distinct.
For species i the X edge at the c end of the roof has length x_i
and the other has length y_i. Assume neither species tiles alone.
In one whole-edge plane witness X meets X and Y meets Y. Either
hand is permitted.

**Claim.** If the [row limit](pentagon-two-rail.md) can be taken
with each c edge matched within a species, the pair admits a doubly
periodic tiling. The condition on c is required only in that limit.
The X lengths are arbitrary, including x_A = y_B ≠ x_B = y_A.

## Proof

Use the row limit with the stated property. At a roof tip of species
i the neighbor across c supplies its outer c corner. The two tips
cannot coincide by the star list. The edge on the other side of
the tip cannot meet another roof. Such a roof would have the same
species i by length and supply its outer non-c corner. The three
roof angles of i would therefore sum to 2π, making the two base
angles supplementary, a [periodic singleton](pentagrid-pentagon-angular-reduction.md).
So each non-c roof edge meets a base of the other species.

There is one such roof edge and one base per tile. The number of
base-base contacts in a square of side R is therefore O(R), by
counting both with the boundary error from bounded diameters and
area packing. Take a further limit avoiding them as in the row
proof. All c contacts still preserve species. Both species persist
by [uniform density](two-type-uniform-density.md).

Now each seam breaks into three-edge blocks. In a block with roofs
of species i, the middle c is flanked on each side by a non-c roof
edge against a base of the other species j. The opposite tips give
one roof and one base per bank, in opposite orders on the two banks.
At each of the two ends of the block both banks have a tile boundary.
These blocks exhaust the seam since every edge other than c belongs
to exactly one roof.

Index rows and positions in each row by integers, aligning the two
positions in every block across the seam. This is possible recursively
up and down. Across a block, each position keeps its roof direction
(up or down) and changes species. Thus these data repeat after two
rows. Within a block in one row the two positions differ both in
species and in roof direction.

Each seam pairs consecutive positions with one of two parities. The
pairing on the seam facing a tile's roof fixes the c end of that roof
at the inside of its pair. The species, roof direction and c end
determine the whole labeled tile up to a direct isometry, even when
the X lengths agree. If only one pairing parity occurs in the stack,
the whole gluing thus repeats after two rows.

If both parities occur, every two consecutive positions are paired
on some seam. They differ in both species and roof direction there,
hence in every row, since both positions change species together
and preserve their roof directions across every seam. Consequently
each row repeats these data after two positions. This horizontal
shift preserves the pairing on every seam, so it too preserves the
whole gluing.

In either case the shift is a direct isometry by propagation across
whole edges. Its powers give infinitely many distinct images of each
tile, so local finiteness excludes a rotation. Apply
[one period to two](unrestricted-one-to-two-periods.md).

This argument alone does not address mixed c contacts or supply
the required whole-edge witness.
