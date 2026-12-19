# Independent review of reduced closure and the crossed annulus

18 December 2026.

## Reduced closure

**Verdict: valid as a necessary-condition reduction and status tally.**
The conclusions depend on the previously reviewed persistent inventory
and incidence model. The tally is independently checked. The original
30 UNSAT outcomes remain solver results without proof certificates.

I traced length-only constraints and the implications in the incidence
builder. Its nonnegative weights make the active guards precisely the
positive block weights. A mixed block may contain both species on
opposite sides of the contact or in the same two-side bank. The latter
is still detected, since the two terminal items in that bank belong
to the respective tiles. The positives and exact alias disequalities
remain in the metric even though they are outside its homogeneous
equation kernel. RREF over rational scalars is therefore an exact
reparametrization. The reduced expressions depend only on free
variables, so simultaneous substitution neither captures nor omits
a dependent length. A row and its negative have identical suppliers
for blocking purposes once their guards are combined by disjunction.
Zero rows add no condition. A blocker with no nonzero active rows
rules out the entire incidence system only when the base metric is
already UNSAT. Unknown, solver errors, and iteration exhaustion yield
no blocking clause in the affected branch.

In the direction chart, the two nonright interior angles are
2b and π−b, so both obtuse and distinct means π/4 < b < π/2 and
b ≠ π/3. These bounds are equivalent to the implemented chart
restriction. The status checker independently reconstructs the
78-signature domain, including the intersections of the previous
exclusions and singleton escapes, then verifies each record exactly
once. It reproduces 30 UNSAT, 43 SAT, four unknown and one iteration
limit. SAT gives feasibility of the length and frequency relaxation.

## Crossed annulus

**Verdict: valid for the stated sufficient periodic construction and
its exact atlas example.** The short unglued path in each native
polygon is side 1, between the far endpoint of side 0 and the right
endpoint of side 2. The long path is sides 3 and 4, between the far
endpoint of side 2 and the right endpoint of side 0. Because the seam
map swaps the short and long starting flanks, each boundary combines
one short and one long path. Both seams identify right endpoints with
right endpoints. Assigning the native disks opposite orientations
makes the seam identifications orientation reversing on their
boundaries. The resulting orientable surface has Euler characteristic
zero and two boundary components. Glued right endpoints have boundary
angle π. Glued nonright endpoints have angle α+β and each remaining
boundary corner has angle β. These assertions also handle a reflex
boundary corner.

Subtracting closure under the two crossed equalities and the plain-side
equality gives the two displayed equations and the stated identity
Δy=Δv. The two boundary edge roles are consequently individually
isometric. The gluing maps β to α+β in both directions. The choice of
subdivision point along the straight edge may differ between boundaries
because it has local angle π on either bank. The compact quotient is
therefore everywhere Euclidean. Its orientable cover has translation
deck group and is cocompact. The lifts give a periodic tiling, and
its cell has the claimed species counts after taking an index-two
sublattice if necessary.

The independent checker consumes the saved decimal atlas geometry
as exact rationals. It checks all indexed distances to convex native
pentagons, the absolute basis determinant and the area sum, and 396
lattice-image intersection clips in a whole-motif bounding box.
Each clip has zero area. Local finiteness makes the periodic union
closed, so an uncovered point would give an open set of positive
area on the torus. The cell contains two copies of each species.
The existing atlas build registers the exact drawing record under
the ID `right-pentagon-mixed-crossed-annulus`.

No repairs to either reviewed claim were needed. The annulus length
condition is sufficient within one signature and does not settle
its entire continuous metric space.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-reduced.py

## Longer targeted solver replay

I reran the five inconclusive records at a 15,000 ms check timeout
and 60 supports using the existing reduced solver. The exact replay
command for each row uses the listed profile and index.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-reduced-closure.py PROFILE --single INDEX --timeout 15000 --iterations 60

| Profile | Index | Aliases | Outcome | Step |
| --- | ---: | --- | --- | ---: |
| 00 | 14 | ((0,7),(2,9)) | timeout | 0 |
| 00 | 29 | ((1,7),(4,9)) | UNSAT | 1 |
| 00 | 37 | ((2,9),(4,7)) | timeout | 1 |
| 01 | 1 | ((0,1),(0,9),(1,9)) | UNSAT | 11 |
| 01 | 38 | ((1,7),(4,9)) | timeout | 0 |

Together with the original results, this gives 32 solver exclusions
and 46 survivors, pending the separate exact one-parameter test.
