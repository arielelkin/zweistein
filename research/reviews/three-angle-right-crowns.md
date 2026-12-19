# Geometric crowns and the corrected right-angle gate

18 December 2026. **Verdict valid** for the [finite method](../lemmas/three-angle-right-crown-strata.md)
and [necessary-condition calculation](../searches/three-angle-right-crown-gate.md).
No signature is newly excluded. No periodicity or existence result for
an actual survivor follows.

## Geometry

I checked the persistent inventory assumption against the
[bank bounds](../lemmas/three-angle-pentagon-bounded-banks.md) and
[transverse argument](../lemmas/three-angle-right-bank-transverse-equations.md).
At a right corner there is exactly one half-plane sector and one
other right corner. One root ray is the common transverse side and
the other is along the flat. Both transverse far endpoints are
obtuse, so neither can end first. A remaining block has obtuse ends
and at most one join per bank. Two internal prefixes of equal length
would give a simultaneous endpoint and split that block. A full star
has just three sectors. Thus all tiles touching a root point are
accounted for by the sides, even if a point is a T junction inside
a root side.

An edge case is a two-against-two block where one opposite atom
misses the root side entirely. Retain the whole block while generating
placements. For the connected propagation argument use actual
positive-length neighbors. Even if the extra atom is also treated as
a successor, its own full block must include the root in an actual
witness, because the two atoms determine the same maximal block.
An inconsistent patch can always be rejected. Local passing says
nothing about indefinite extension.

I checked the homogeneous placement assertion by fixing the root
origin and native frame, transporting the signed unit tangent and
normal to each new edge, then translating by its endpoint offset.
Rotation or reflection matrices are independent of lengths. At each
step the new origin is a previous vertex plus a linear combination
of unit directions times native lengths. Dotting vertex differences
against transported normals preserves this form, with coefficients
rational in the angle parameter. Use weak separation for disjoint
interiors and cyclic or reversed equality for repeated convex poses.
This includes tangency and multiple equal labels. The region must
use effectively semialgebraic restrictions, as for the bank and
closure tests in the claim. These finite sign tests partition it
even on strata of lower dimension.

Choose a consistent indexed frame per occurrence and retain all
such possibilities. In a true witness the corresponding states pass
successive pruning by induction on the number of rounds. In the
deterministic case equality of an indexed state matches the frame,
including hand, so a placement isometry propagates to all neighbors
and recursively across the plane. Generic polygonal paths connect
the positive-contact graph by local finiteness. Some state repeats
infinitely, yielding infinitely many distinct symmetries. If there
were no translations, direct symmetries would inject into SO(2).
Commuting rotations have a common center if any is nonidentity.
Only finitely many copies of one compact tile can occur within that
bounded orbit and its stabilizer is finite. Passing to the possible
second coset preserves finiteness, a contradiction. This argument
requires uniqueness in each neighbor frame. A single compatible
successor somewhere at each state does not suffice.

## Linear gate

I attacked the missing-third-ray defect by enumerating every directed
singleton and every directed pair of native sides before filtering
by admissible endpoint types. This permits whole transverse contacts
directly among singleton banks. The [independent table check](three-angle-right-crowns.py)
compares all per-side descriptor alternatives with all their ordered
equation rows and the entire outgoing-ray dictionary before constructing
the solver formula. For the 43 earlier relaxed SAT rows and the isolated
01 row this gave identical tables, with 5,584 ray rows and 4,155 side
options. Both exact fixture regressions passed.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-crowns.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-crown-gate.py --fixture

The checker uses Python in the locked environment, no timeout or
random choices. The two regression checks retain the gate's timeout.
I separately inspected compatibility. For an obtuse corner the
unused edge at each neighboring vertex is exactly the sum of its
two incident indices minus the used one, including wraparound.
Ordering both banks outward realizes either hand. A right corner
compares the same indexed partner on both adjacent side choices.
The root may be read in its native orientation by reflecting the
entire configuration. A true metric satisfies every selected row,
and row implications and blocking are in the same form as in the
[reduced sweep](three-angle-right-reduced.md). The inherited flow
uses positive species frequencies and a mixed block, as justified
in the no-singleton setting. Both species merely occurring in an
arbitrary tiling would not alone imply those frequencies.

The retained records report 32 relaxed SAT and 12 timeout, zero
UNSAT. I counted those records and checked their inputs, without
repeating the timed sweep or independently certifying its solver
models. Neither the two roots nor the flow need fit into a common
geometric patch. The earlier defective computation has no evidential
role. I found no further defect requiring repair.
