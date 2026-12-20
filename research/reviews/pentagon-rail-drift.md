# Independent review of crossed X lengths in pentagon rows

19 December 2026. **Verdict — valid.**

## Claim and assumptions

I checked [the drift lemma](../lemmas/pentagon-rail-drift.md) for two
genuine convex pentagons, neither tiling alone. In one whole-edge plane
witness two nonadjacent sides X in each species match only X. The other
sides Y have distinct lengths a,b,c in each species, with bases a in A
and b in B. Write x for the X side at c and y for the other X side.
Given x_B = y_A and pairwise distinct x_A,y_A,y_B, the unrestricted
pair admits a tiling with a nonzero translation. Both hands are allowed.
Even coincidence of lengths between X and Y is harmless because the
partition is given in the witness. The coverage assertion for at least
three X lengths uses [the separate exchange lemma](../lemmas/pentagon-rail-exchange.md)
when neither crossed equality holds. Two crossed equalities leave at most
two lengths.

I used only the row construction of [two rails](../lemmas/pentagon-two-rail.md),
through the stack of strips. The defect count, local extraction and
formal turns in [its review](pentagon-two-rail.md) all precede any need
for monochrome rows. In particular two tips cannot coincide, and at
one tip the two opposite corners share an X edge. No assumption on
mixed-row frequencies enters here.

## Attempts to invalidate the short gluing

I checked both banks separately. With A below B and both rows using
roof up then roof down, the banks read (b c)(a) and (b)(c a).
The two internal vertices have angles T_A,C_B,D_B and T_B,C_A,D_A.
On reversing the row species the banks read (a c)(b) and (a)(c b),
interchanging those stars. The remaining four corners sum to
6π − 4π = 2π. Both interior X edges in a row pair are x and the
external ones are y of that row species. A topological rectangle
per pair with the separator joining opposite thirds of the top and
bottom realizes the specified links, including across the quotient
boundary. All edges consequently have equal lengths on their two
sides and the torus metric is nonsingular. Compactness gives
completeness, so the simply connected flat cover is the plane.
The deck action is free and oriented, hence translational.

## Attempts to evade the forced contacts

At an A tip on an A-A c contact the other corner C_A would need
x_A opposite it. The b alternatives offer only x_B, y_B or y_A.
At a B tip on a B-B a contact G_B would need y_B opposite it,
where c offers only x_A or x_B. Thus both proposed contacts fail.
At a mixed c contact the B tip has C_A and an A base corner,
necessarily D_A by x_A uniqueness. Such a contact occurs because
the plane limit cannot omit A. If the remaining angle equation
fails, a B base at the A tip is impossible because C_B forces
D_B. This leaves b roof against b roof and B base against B base.

For square counts let U count B-B c contacts and V count A-A base
contacts by midpoint. Then

    N_B − N_A = 2U + O(R),
    N_A − N_B = 2V + O(R).

The first identity counts c edges and the second counts a edges.
The boundary errors involve only a bounded collar by diameter and
area packing. Adding gives U+V = O(R), even if the exceptions cluster.
An increasing sequence of clean disks and the same labeled whole-edge
extraction remove both simultaneously. The resulting plane still
contains both species.

## Attempts to break the shift

On the five-edge block the two banks necessarily read

    (a) (c b) (c a)
    (a c) (b c) (a).

The b fixes the two A tips and each adjacent c forces its B continuation.
Each outer a belongs to only one B roof, so blocks cannot share an
edge. B base contacts supply the remaining singleton blocks. Aligning
indices is consistent along the stack since the two counts agree on
every block. In each bank the two A tiles meet on x_A. A tile has
only one such side and its neighbor there belongs to the same pair on
both seams. Thus pair trajectories can neither split nor merge. The
first bank below the second gives displacement +1 and preserves the
upward base,roof reading. Reversing the banks gives displacement −1
and preserves roof,base. Different velocities reverse order in one
time direction, impossible for the ordered block correspondence.

As an independent check, orient indices for positive displacement.
In every row each A pair has a B with roof up immediately to its
right by the upper seam, and a B with roof down immediately to its
left by the lower seam. Every B belongs to exactly one of these roles
by its roof. Thus there are no infinite tails of B and exactly two B
tiles in each gap. All rows contain pairs, since one pair propagates
through the entire stack. This gives a four-position repeat along
each row. The B roof orders are fixed by their blocks and the A
hands by the internal x_A. The seam gluings therefore also repeat
after four positions. As for the proposed diagonal shift, the oriented
face motions agree at ordered endpoints on each shared edge, hence
define a single direct isometry. Its tile orbit escapes every bounded
set by packing, excluding rotations and the identity.

## Defects, repairs and limits

No defect required repair. The horizontal repeat is a redundant check
on the drift branch. No proof-relevant computation was needed. This
review does not establish a whole-edge witness for unrestricted pairs,
or handle repeated Y lengths or smaller crossed X palettes.
