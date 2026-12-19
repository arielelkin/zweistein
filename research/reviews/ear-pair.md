# Seven-child audit

18 December 2026. **Valid** subject to Z3 exact linear arithmetic.
[Claim](../lemmas/ear-pair.md) reviewed for arbitrary partial contacts,
either hand, and λ>13/5 with adjacent supplements absent.

I attacked isolated boundary contacts and a repeated adjacency in the
boundary walk. An active node with k seam rays contributes k steps even
at a parent corner, because the neighboring sectors share positive
segments there. All boundary children appear and adjacent terms differ.
If some term repeats, h≥s+1 already suffices with the spanning tree.
If only two children cover the parent boundary, a weak separating line
cuts the two boundary arcs at its endpoints, and each arc's convex hull
fills the corresponding half. A tangent line would force one child alone
to contain the boundary. The same convexity excludes one boundary child.
With m strict interior children the degree sum bound is
E minus boundary graph edges plus interior graph edges, which yields
the claimed contradictions. The seam identity follows also from
I+b+D=12 and 21+H=2I+b−J. Equality s=h=6 forces all regular incidences.

The boundary graph cycle lies on the outer face of the embedded graph
because every boundary child may be reached from outside on its arc.
More explicitly, join each boundary child center to an interior point
of its arc by a segment within the child, avoiding the graph except
at that center. The six boundary edges route through the six boundary
seams. Their contacts can be chosen arbitrarily close to their respective
boundary nodes so that the resulting Jordan cycle encloses the strict
interior center, by deforming the boundary through each convex child.
No additional boundary chord lies outside the cycle because the outside
portions inside the parent consist of six sectors inside the individual
boundary children, with only the already-used adjacencies. Thus the
triangulation and ear follow. With H=0 and trivalence, each shared segment
is a whole edge, as a third ray terminating inside one would force H>0.

I reconstructed the boundary edge groups of sizes 1,3,2,2,3, and checked
the twelve reverse pairs and the six internal stars on the listed
oriented disks. Parent labels are fixed by the ear. B indices stay
completely free until first B occurrence, including reflected choices.
All inequalities and perimeter conditions are necessary, and the unknown
check is effective with assertions enabled. Replay with the locked
environment on a disposable output directory, no timeout or seed,

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/ear_pair.py

reproduced 9,45,242,1212,3068,4,0 for the stated normalized prefix
domain. This checks the actual producer and uses the same solver.
No independent UNSAT proof trace. No defect or repair.

With both rules nontrivial, the reviewed minimum-six and wheel results
give at least seven children in both images absent an escape. The least
area tile gives λ²≥7>169/25, so the ear theorem applies to each parent,
and a second least-area comparison gives λ²≥8. The argument does not
apply to arbitrary tilings lacking similarity substitutions.
