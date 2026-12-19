# Hostile audit of the isolated 01 corona and repeat

18 December 2026. **Verdict valid.** The claims reviewed in
[the search](../searches/three-angle-right-isolated-corona.md) are
the existence of the stated eight-face plane repeat and deterministic
continuation for persistent witnesses at its specified metric. These
are logically separate.

## Exact reconstruction

I replayed both linked scripts in the locked environment. The author's
verifier gave 105 equations and 66 separations. The corona producer
reproduced the drawing byte for byte. To attack shared errors in their
equations, orientations, decimal reconstruction and lattice bounds,
[the independent calculation](three-angle-right-cyclotomic.py) uses a
primitive 28th root z with argument π/14. Native directed sides have
exponents (0,2,9,15,21) and (0,2,8,15,21), giving the advertised
corner orders. The tangent computed from z⁶ satisfies the isolated
sextic and interval. The four closure rows have rank four. Appending
the alias rows raises this to six and the four active bank equations
together raise it to nine. In particular “rank two” counts the two
additional alias constraints on the closure space. The ten actual
lengths have rational rank four. The extra coincidence (3,6) has no
right endpoint on either side. The two species are distinguished by
the neighbors of their widest corner and have no internal symmetry
since each has five distinct lengths.

The verifier uses explicit poses and a spanning set of vertex matches
to build the polygons and both period vectors directly, bypassing the
rounded data. The computed coordinates agree with the drawing within
10⁻¹³ in the sum of absolute coordinate errors. The atlas entry
`right-pentagon-isolated-angle` in `atlas/build.py` reads this same
record and describes the two angle orders correctly.

I checked strict supporting half-planes, negative determinant and the
signed shoelace sum corrected for each hand. The total area equals
the absolute determinant. Both basis coordinates of every vertex lie
strictly between −1 and 2, so any potentially intersecting shift has
both components among −2 through 2. Each of the 1592 ordered cases
(8²·25−8, including nonzero self-images) admits a supporting line of
one tile with the other tile entirely on its exterior closed side.
Boundary coincidences are allowed. The lattice packing covers almost
everywhere by area on its torus. Its complement is open by local
finiteness, hence empty. No extension principle for finite patches is
needed. The direct check has no solver, seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-cyclotomic.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-isolated-motif.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-isolated-corona.py --geometry /tmp/iso-replay.json
    mise exec -- conda run --no-capture-output -n arisearch cmp /tmp/iso-replay.json research/certificates/three-angle-right-isolated-motif.json

## Necessity audit

In units π/14 the only half-fan is 7+7. Among full stars the only
possibilities are 8+8+12 and four rights, the latter excluded by
persistence. Neither word has adjacent rights. Thus at a nonsimultaneous
break the two transverse sides both end in nonrights, and must end
together. A bank has at most two sides and a right-ended one-side bank
must meet the other right end of its transverse pair. This validates
both bank generation rules, including the exclusion of two alpha ends.
The endpoint directions and selected half-plane account for both
hands. Reversing the entire block fixes the central side forward
without losing any case. In particular a partial contact need not
match a whole side.

I checked the possibility of missing a point-only neighbor or imposing
a spurious reciprocal relation on a remote tile of a block. Three
sectors at each root vertex force both other sectors to abut the
root along rays. Every tile added from a bank reconstructs that same
maximal block when taken as root, even a tile not touching the first
root. Thus the imposed mutual containment is necessary. Sorting sets
of indexed polygons does not identify inequivalent poses by the
asymmetry check above. The second-ring code separately checks that
the unique union determines one choice at each neighbor.

I reproduced (180,102) disjoint assignments, (50,9) complete sets,
then (5,1) and (3,1) with a single simultaneous successor assignment
per survivor. No first-species survivor uses exclusively the first
species. The forced patch sizes were 7,20,40 and the second species
recurs with identical frame at both signs of the first period vector.
Transporting the same state through the connected positive-contact
graph proves the stated conditional symmetry. No classification of
unpurified tilings or other metrics follows. This part uses code
inspection and full replay, without a second corona implementation.

No defect requiring repair found. The exact construction alone
excludes this particular pair from aperiodicity.
