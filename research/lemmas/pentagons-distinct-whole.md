# Two pentagons with five different side lengths each

19 December 2026. [Independently reviewed](../reviews/pentagons-distinct-whole.md). Analytic.
No priority claim.

**Theorem.** Suppose each of two convex pentagons has five genuine
corners and five pairwise different side lengths. There can be any
number of shared lengths. If the two unmarked shapes admit even one
edge-to-edge tiling of the plane, they admit a doubly periodic tiling.
The periodic alternative need not use the same contacts. All isometries
are allowed and a species may be omitted.

Give the first pentagon side names 0,1,2,3,4 in cyclic order.
Use the same names at the shared lengths on the other pentagon,
then assign its remaining sides the unused names in any order.
Every contact in the witness joins equal names. The converse is
unnecessary.

If two names are nonconsecutive on both pentagons, select those
two as X on each. All contacts respect the X and Y groups. The
remaining three lengths are distinct on each, so apply the
[distinct bank theorem](pentagon-rail-distinct.md).

Otherwise the five unordered nonconsecutive pairs of names on the
first are exactly the five consecutive pairs on the second. Its
cyclic word must be 0,2,4,1,3 up to rotation and reversal. Apply
[complementary cycles](pentagon-complementary-whole.md).

The sole external classification used in these arguments concerns
a pentagon tiling alone, as in the
[monohedral source audit](pentagrid-pentagon-monohedral-filter.md).
No such dependency is needed if neither species tiles alone.
In particular, under the stated length assumptions an aperiodic pair
would require partial contacts in every tiling. This proves no
alternative for a pair admitting only such tilings. The general
two-convex-tile problem includes other numbers of sides and repeated
lengths as well.
