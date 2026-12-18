# Independent audit of the staggered-seam pilot

**18 December 2026. Verdict valid for the retained finite geometry.**
I reviewed the [pilot](../discovery/staggered_seam_pilot.py), its
[record](../certificates/staggered-seam-pilot-2026-12-18.json) and
the explicit bounds. Its 24 accepted patches do not exhaust the angle
or metric domain.

The seven rational unit rays have argument strictly between zero and π.
The sign changes of the half-plane indicator on successive products
therefore count the half-turn crossings. Checking the final ray and the
total half-turn count selects the intended angle words. The generator
takes draws with replacement, filters distinct non-right host angles and
deduplicates the actual flank choices. It reached its patch cap after
113 draws and 26 distinct systems. The two interleaving anchors require
0 < d < p < d+q. The prescribed radial edges are equal at both ends.
Six-face attempts add pairwise separating-axis constraints and the
remote caps. Four-face fallback does not encode every disjointness
constraint in the solver. Acceptance requires a separate patch check.
No claim of a solver proof outside these attempted linear real systems
is justified. In particular a failed four- or six-face template need
not obstruct another assignment.

I ran a [separate rational checker](staggered_pilot_independent.py).
It uses pairwise distance matrices, exact separating axes and signed
incoming/outgoing rays at all prescribed junctions. All 24 patches
have strict convexity, correct species congruences, disjoint interiors
and both central joints. Eight also have the two closed trivalent
remote stars. Normalizing the concatenated distance matrices by the
largest squared distance yields 21 similarity classes, with 001/002/003
and 006/007 as the only repeated groups. The producer's period verifier
also accepted the saved two-hexagon repeat for 011.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/staggered_pilot_independent.py
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.verify_staggered_seam
```

I did not treat a solver's failure to find a strip, a small period or
a patch extension as a plane obstruction. The follow-up closure of
specific seeds is a separate claim outside this review.
