# Independent audit of the 29 further palettes and examples 197 and 267

18 December 2026. **Verdict invalid** for the original 114 justification. **Verdict valid** for the unaffected scope, with the replacement at 217 [reviewed separately](obtuse_three_final_audit.md), for the [29-palette continuation](../lemmas/obtuse-three-completion.md), the 197 local family and the minimum of twelve faces at the designated 267 metric. The comparison with prior atlas drawings is an editorial aid. I make no finding about catalog equivalence from numerical signatures. This review concerns the stated 29 rows alone and the reported reductions on the partial prefix of 272.

## Attacks on the pruning rules

I checked the new tests against the positive-frequency convention in the [previous audit](obtuse-three-balance-independent.md). Assign arbitrary native frames consistently per tile before taking limits. Each native index has frequency one in the common normalization. A relation with coefficients on A and B therefore can be tested using their *separate* open polytopes. At an extremum on A the coefficients must all agree since all five entries are positive. On B a small transfer between any two coordinates is legal in both directions. An attained extremum therefore also requires constant coefficients. This justifies both the strict endpoints and the constant-row exception. Zero rows represent tautologies. In the elimination of another variable between two different pivot equations, the pivot columns preclude a zero result.

The star counts obey the two equations in the lemma. If every star used at most one A its incidence count could not reach five with four stars per normalized copy. At a mixed vertex precisely two seams are mixed and at an AAB vertex B sees two neighboring common-length sides. Counting their endpoints with multiplicity gives both inequalities, also when a native corner occurs twice at one vertex. For AAA with triple iij and j distinct from i the repeated excess equals the sum of the three excesses outside that pair. For iii, twice that excess equals the remaining four summed. The latter observation by itself would not show the repeated excess exceeds each of the four.

## Defect and repair at 217

Take a unit-sided A with excesses in degrees

    s, 30, (30−s)/2, (30−s)/2, 30,

where 2√3 cos(75°−s/2)=1. There is a unique solution with 0<s<6° by the values at 75° and 72° and strict monotonicity. The headings are ±(45°−s/2), ±(105°−s/2) and 180°. They close by the displayed equation and define a strictly obtuse convex pentagon by positive turns. Triple 111 sums correctly and x₄=x₁. So even assuming actual polygon closure, the stated strict comparison for iii fails. This is a local example. It does not assert that a full tiling omits 114.

Only index 217 used the disputed requirement. The [replacement](../searches/obtuse_three_217.py) checks this scope and removes the mask before the descent. Its full replay finished with 13,460 visits, zero pending paths and no positive codes. The [terminal audit](obtuse_three_final_audit.md) confirms the repair. The other rank restrictions survive. In particular transverse cancellation requires the two signed differences to have matching signs and the more distant mismatch to be strictly larger in absolute value when nonzero. The five cyclic comparisons give the stated 21 ranks, and substituting the four sorted gaps into the polygon sum gives weights 5,6,3,2,4. A nonregular realization has a positive first weight and a positive pair of gap weights as required.

## Metric and link attacks

The [independent audit](obtuse_three_closure_audit.py) recomputes affine spaces via kernels, link cycles for both realized metrics and the transverse or charge obstructions. All 167 paths at 197 give exactly the claimed family after the chain rule and the transverse equation. At 36° the two p resultants are −2 and −√3, cancelled by the other sides as prescribed. At 267 the six p headings split into the four directions centered at 130° and the pair centered at 310°. Their difference in magnitude is √3−2 sin 40°. The link cycles all have angle sum 360°. Any lattice tiling has equal species counts by trivalence. The lone A corner between q sides must occur in triples, because every q endpoint belongs to A with excess at most 30° and only that corner attains equality. The unique r side pairs the B orbits without fixed points since translation preserves its boundary traversal. Thus the species counts are multiples of six, establishing the claimed minimum.

For 140 and 144 I checked the reflection tests and link implications. At 141 the transverse projection is proportional to cos u−cos(30°−v) with |30°−v|<30°<u. For 198 the first and third listed sequences have respective nonzero transverse sums √3 sin d and cos d−1. The middle sequence has strictly negative east component even before adding the last westward edge. The 266 spaces reduce from 19 to 13. At 267 the 271 transverse failures were verified directly by measuring each heading relative to the final one, and the 14 charge failures have total charge −1 with every possible triple nonnegative. The 24-face exclusions are supported by the actual link rows, with 268 handled as in the preceding audit.

## Replay boundary

I ran the two earlier arithmetic checkers, the 197 and 267 geometry generator in replay mode, the simplex and order batches and the replacement at 217 successfully in the locked environment. The rings replay matched 191, 212 and 263 at handoff. Its 270 prefix and the later extended and twelve producer replays were pending. The arithmetic checker independently validated the stored rows and links. Exhaustion inside a search branch still depends on the audited producer. My extra deterministic verification command is

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_closure_audit.py

The later [clean replay supplement](obtuse-three-replay-supplement.md) records successful fresh runs of the rings, extended and supplemental producers, including all previously unconfirmed prefixes.
